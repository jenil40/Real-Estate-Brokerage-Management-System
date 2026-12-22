from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import EnquiryForm


def home(request):
    form = EnquiryForm()
    return render(request, "home.html", {"form": form, "fee": settings.LIONLINK_FEE_PERCENT})


def about(request):
    return render(request, "about.html")


def calculator(request):
    return render(request, "calculator.html", {
        "lionlink_fee": settings.LIONLINK_FEE_PERCENT,
        "traditional_fee": settings.TRADITIONAL_FEE_PERCENT,
    })


def enquiry(request):
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks. Our onboarding team will call you within one working day.")
            return redirect("core:enquiry")
    else:
        form = EnquiryForm()
    return render(request, "enquiry.html", {"form": form})


def not_found(request, exception=None):
    return render(request, "404.html", status=404)
