from django.conf import settings
from django.db import models


class AgentProfile(models.Model):
    PLANS = [("standard", "Standard"), ("premium", "Premium")]
    STATUS = [("pending", "Pending verification"), ("active", "Active"), ("suspended", "Suspended")]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="agent")
    phone = models.CharField(max_length=20)
    city = models.CharField(max_length=80)
    license_no = models.CharField("RERA registration no.", max_length=40)
    plan = models.CharField(max_length=10, choices=PLANS, default="standard")
    status = models.CharField(max_length=10, choices=STATUS, default="pending")
    joined_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username
