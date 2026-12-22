from django.db import models


class Enquiry(models.Model):
    STATUS = [("new", "New"), ("contacted", "Contacted"), ("onboarded", "Onboarded"), ("closed", "Closed")]

    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    city = models.CharField(max_length=80, blank=True)
    experience_years = models.PositiveSmallIntegerField(default=0, help_text="Years in real estate")
    message = models.TextField()
    status = models.CharField(max_length=12, choices=STATUS, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "enquiries"

    def __str__(self):
        return f"{self.name} ({self.get_status_display()})"
