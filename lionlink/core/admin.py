from django.contrib import admin
from .models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "city", "status", "created_at")
    list_filter = ("status", "city")
    search_fields = ("name", "email", "phone")
    list_editable = ("status",)
