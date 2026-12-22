from django.contrib import admin
from .models import AgentProfile


@admin.register(AgentProfile)
class AgentProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "city", "plan", "status", "license_no", "joined_on")
    list_filter = ("plan", "status", "city")
    search_fields = ("user__username", "user__first_name", "user__last_name", "license_no")
    list_editable = ("status",)
