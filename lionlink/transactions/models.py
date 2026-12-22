from decimal import Decimal

from django.conf import settings
from django.db import models
from django.utils import timezone

TWO = Decimal("0.01")


class Transaction(models.Model):
    STATUS = [("pending", "Pending review"), ("approved", "Disbursement authorised"), ("paid", "Paid")]
    TYPES = [("sale", "Sale"), ("rent", "Rental")]

    agent = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="transactions")
    property_title = models.CharField(max_length=160)
    location = models.CharField(max_length=120)
    client_name = models.CharField(max_length=120)
    deal_type = models.CharField(max_length=6, choices=TYPES, default="sale")
    deal_value = models.DecimalField("Deal value (₹)", max_digits=14, decimal_places=2)
    commission_rate = models.DecimalField("Commission rate (%)", max_digits=5, decimal_places=2, default=Decimal("2.00"))
    closing_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-closing_date", "-id"]

    def __str__(self):
        return f"{self.property_title} - {self.client_name}"

    @property
    def commission_amount(self):
        return (self.deal_value * self.commission_rate / 100).quantize(TWO)

    @property
    def platform_fee(self):
        return (self.commission_amount * Decimal(settings.LIONLINK_FEE_PERCENT) / 100).quantize(TWO)

    @property
    def agent_payout(self):
        return self.commission_amount - self.platform_fee

    # --- workflow ---
    def authorise(self, staff_user):
        if self.status != "pending":
            return False
        Disbursement.objects.create(transaction=self, amount=self.agent_payout, authorised_by=staff_user)
        self.status = "approved"
        self.save(update_fields=["status"])
        return True

    def mark_paid(self):
        if self.status != "approved":
            return False
        d = self.disbursement
        d.status, d.paid_at = "paid", timezone.now()
        d.save()
        Receipt.objects.get_or_create(transaction=self, defaults={"number": f"LL-{timezone.now():%Y}-{self.pk:05d}"})
        self.status = "paid"
        self.save(update_fields=["status"])
        return True


class Disbursement(models.Model):
    STATUS = [("authorised", "Authorised"), ("paid", "Paid")]
    transaction = models.OneToOneField(Transaction, on_delete=models.CASCADE, related_name="disbursement")
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    authorised_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    authorised_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS, default="authorised")

    def __str__(self):
        return f"Disbursement for {self.transaction}"


class Receipt(models.Model):
    transaction = models.OneToOneField(Transaction, on_delete=models.CASCADE, related_name="receipt")
    number = models.CharField(max_length=24, unique=True)
    issued_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.number
