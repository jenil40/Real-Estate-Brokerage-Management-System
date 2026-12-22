from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TransactionForm
from .models import Transaction


@login_required
def transaction_list(request):
    qs = Transaction.objects.filter(agent=request.user)
    status = request.GET.get("status")
    if status in dict(Transaction.STATUS):
        qs = qs.filter(status=status)
    return render(request, "transactions/list.html", {"transactions": qs, "status": status, "statuses": Transaction.STATUS})


@login_required
def transaction_create(request):
    form = TransactionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        txn = form.save(commit=False)
        txn.agent = request.user
        txn.save()
        messages.success(request, "Transaction submitted for review.")
        return redirect("transactions:detail", pk=txn.pk)
    return render(request, "transactions/form.html", {"form": form})


@login_required
def transaction_detail(request, pk):
    qs = Transaction.objects.all() if request.user.is_staff else Transaction.objects.filter(agent=request.user)
    return render(request, "transactions/detail.html", {"t": get_object_or_404(qs, pk=pk)})
