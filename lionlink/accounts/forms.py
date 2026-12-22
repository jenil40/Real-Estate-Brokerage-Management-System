from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from core.forms import StyledFormMixin
from .models import AgentProfile


class AgentRegisterForm(StyledFormMixin, UserCreationForm):
    first_name = forms.CharField(max_length=60)
    last_name = forms.CharField(max_length=60)
    email = forms.EmailField()
    phone = forms.CharField(max_length=20)
    city = forms.CharField(max_length=80)
    license_no = forms.CharField(label="RERA registration no.", max_length=40)
    plan = forms.ChoiceField(choices=AgentProfile.PLANS)

    class Meta:
        model = User
        fields = ["first_name", "last_name", "username", "email"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.style_fields()

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=commit)
        AgentProfile.objects.create(
            user=user, phone=self.cleaned_data["phone"], city=self.cleaned_data["city"],
            license_no=self.cleaned_data["license_no"], plan=self.cleaned_data["plan"],
        )
        return user


class LoginForm(StyledFormMixin, AuthenticationForm):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.style_fields()
