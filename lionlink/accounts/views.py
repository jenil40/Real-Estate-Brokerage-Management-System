from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.db.models import Sum
from django.shortcuts import redirect, render
from django.urls import reverse

from transactions.models import Transaction
from .forms import AgentRegisterForm, LoginForm


class AgentLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        url = self.get_redirect_url()
        if url:
            return url
        return reverse("console:index") if self.request.user.is_staff else reverse("accounts:dashboard")


def register(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    form = AgentRegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Welcome to LionLink. Your profile is awaiting verification.")
        return redirect("accounts:dashboard")
    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard(request):
    if request.user.is_staff:
        return redirect("console:index")
    txns = Transaction.objects.filter(agent=request.user)
    paid = [t for t in txns if t.status == "paid"]
    context = {
        "recent": txns[:5],
        "total_deals": txns.count(),
        "pending": txns.filter(status="pending").count(),
        "gross": sum((t.commission_amount for t in txns), Decimal("0")),
        "earned": sum((t.agent_payout for t in paid), Decimal("0")),
        "awaiting": sum((t.agent_payout for t in txns if t.status != "paid"), Decimal("0")),
    }
    return render(request, "accounts/dashboard.html", context)
