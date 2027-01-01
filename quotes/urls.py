from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("loans/", views.loan_list, name="loan_list"),
    path("new/", views.loan_create, name="loan_create"),
    path("api/loans/", views.LoanListCreate.as_view(), name="api_loan_list"),
    path(
        "api/loans/<int:pk>/transition/",
        views.loan_transition,
        name="api_loan_transition",
    ),
]
