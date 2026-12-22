from django import forms
from .models import Enquiry


class StyledFormMixin:
    """Adds Bootstrap classes to every widget."""
    def style_fields(self):
        for f in self.fields.values():
            w = f.widget
            css = "form-select" if isinstance(w, forms.Select) else "form-control"
            w.attrs["class"] = f"{w.attrs.get('class', '')} {css}".strip()


class EnquiryForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "phone", "email", "city", "experience_years", "message"]
        labels = {"experience_years": "Years of experience", "message": "How can we help?"}
        widgets = {"message": forms.Textarea(attrs={"rows": 4, "placeholder": "Tell us about your current brokerage and what you want to change."})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.style_fields()

    def clean_phone(self):
        digits = "".join(c for c in self.cleaned_data["phone"] if c.isdigit())
        if len(digits) < 10:
            raise forms.ValidationError("Enter a phone number with at least 10 digits.")
        return self.cleaned_data["phone"]
