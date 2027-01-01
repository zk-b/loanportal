from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .forms import LoanForm
from .models import Loan
from .serializers import LoanSerializer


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


class LoanListCreate(generics.ListCreateAPIView):
    queryset = Loan.objects.all()
    serializer_class = LoanSerializer


@api_view(["POST"])
def loan_transition(request, pk):
    loan = get_object_or_404(Loan, pk=pk)
    new_status = request.data.get("status")
    try:
        loan.transition_to(new_status)
    except ValueError as e:
        return Response({"error": str(e)}, status=400)
    return Response(LoanSerializer(loan).data)
