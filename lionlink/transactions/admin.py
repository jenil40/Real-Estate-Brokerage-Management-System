from django.contrib import admin
from .models import Disbursement, Receipt, Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("property_title", "agent", "deal_value", "commission_rate", "status", "closing_date")
    list_filter = ("status", "deal_type")
    search_fields = ("property_title", "client_name", "agent__username")


admin.site.register(Disbursement)
admin.site.register(Receipt)
