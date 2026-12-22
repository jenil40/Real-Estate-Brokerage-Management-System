from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.models import AgentProfile
from core.models import Enquiry
from transactions.models import Transaction

staff_only = lambda view: login_required(user_passes_test(lambda u: u.is_staff, login_url="accounts:login")(view))


@staff_only
def index(request):
    txns = Transaction.objects.select_related("agent")
    paid = [t for t in txns if t.status == "paid"]
    context = {
        "agent_count": AgentProfile.objects.count(),
        "new_enquiries": Enquiry.objects.filter(status="new").count(),
        "awaiting": txns.filter(status="pending").count(),
        "to_pay": txns.filter(status="approved").count(),
        "volume": sum((t.deal_value for t in txns), Decimal("0")),
        "fees": sum((t.platform_fee for t in paid), Decimal("0")),
        "latest_enquiries": Enquiry.objects.all()[:5],
        "latest_txns": txns[:6],
    }
    return render(request, "console/index.html", context)


@staff_only
def enquiries(request):
    qs = Enquiry.objects.all()
    status = request.GET.get("status")
    if status in dict(Enquiry.STATUS):
        qs = qs.filter(status=status)
    return render(request, "console/enquiries.html", {"enquiries": qs, "status": status, "statuses": Enquiry.STATUS})


@staff_only
@require_POST
def enquiry_status(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    new = request.POST.get("status")
    if new in dict(Enquiry.STATUS):
        enquiry.status = new
        enquiry.save(update_fields=["status"])
        messages.success(request, f"{enquiry.name} marked as {enquiry.get_status_display().lower()}.")
    return redirect("console:enquiries")


@staff_only
def agents(request):
    return render(request, "console/agents.html", {"agents": AgentProfile.objects.select_related("user")})


@staff_only
@require_POST
def agent_status(request, pk):
    agent = get_object_or_404(AgentProfile, pk=pk)
    new = request.POST.get("status")
    if new in dict(AgentProfile.STATUS):
        agent.status = new
        agent.save(update_fields=["status"])
        messages.success(request, f"{agent} is now {agent.get_status_display().lower()}.")
    return redirect("console:agents")


@staff_only
def transactions(request):
    qs = Transaction.objects.select_related("agent")
    status = request.GET.get("status")
    if status in dict(Transaction.STATUS):
        qs = qs.filter(status=status)
    return render(request, "console/transactions.html", {"transactions": qs, "status": status, "statuses": Transaction.STATUS})


@staff_only
@require_POST
def transaction_action(request, pk, action):
    t = get_object_or_404(Transaction, pk=pk)
    if action == "authorise" and t.authorise(request.user):
        messages.success(request, f"Disbursement of ₹{t.agent_payout:,.2f} authorised for {t.agent.get_full_name() or t.agent.username}.")
    elif action == "pay" and t.mark_paid():
        messages.success(request, f"Marked as paid. Receipt {t.receipt.number} issued.")
    else:
        messages.error(request, "That action isn't available for this transaction's current status.")
    return redirect(request.POST.get("next") or "console:transactions")
