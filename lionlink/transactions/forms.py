from django import forms
from core.forms import StyledFormMixin
from .models import Transaction


class TransactionForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["property_title", "location", "client_name", "deal_type", "deal_value", "commission_rate", "closing_date"]
        widgets = {"closing_date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.style_fields()

    def clean_deal_value(self):
        v = self.cleaned_data["deal_value"]
        if v <= 0:
            raise forms.ValidationError("Deal value must be greater than zero.")
        return v

    def clean_commission_rate(self):
        r = self.cleaned_data["commission_rate"]
        if not 0 < r <= 10:
            raise forms.ValidationError("Enter a commission rate between 0 and 10 percent.")
        return r
