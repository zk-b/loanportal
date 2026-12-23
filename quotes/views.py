from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Loan
from .forms import LoanForm


def index(request):
    return HttpResponse("Loan portal")


def loan_list(request):
    loans = Loan.objects.all()
    return render(request, "quotes/loan_list.html", {"loans": loans})

def loan_create(request):
    if request.method == "POST":
        form = LoanForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("loan_list")
    else:
        form = LoanForm()
    return render(request, "quotes/loan_form.html", {"form": form})