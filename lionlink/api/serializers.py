from rest_framework import serializers
from core.models import Enquiry
from transactions.models import Transaction


class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = ["id", "name", "phone", "email", "city", "experience_years", "message"]


class TransactionSerializer(serializers.ModelSerializer):
    commission_amount = serializers.DecimalField(max_digits=14, decimal_places=2, read_only=True)
    platform_fee = serializers.DecimalField(max_digits=14, decimal_places=2, read_only=True)
    agent_payout = serializers.DecimalField(max_digits=14, decimal_places=2, read_only=True)

    class Meta:
        model = Transaction
        fields = ["id", "property_title", "location", "client_name", "deal_type", "deal_value", "commission_rate",
                  "closing_date", "status", "commission_amount", "platform_fee", "agent_payout"]
        read_only_fields = ["status"]
