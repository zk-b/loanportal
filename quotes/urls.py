from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("loans/", views.loan_list, name="loan_list"),
    path("new/", views.loan_create, name="loan_create"),
]
