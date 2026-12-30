from decimal import Decimal

from django.db import models


class Broker(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name


class Loan(models.Model):
    broker = models.ForeignKey(Broker, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
        ],
        default="pending",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.broker} - {self.amount}"

    def annual_interest(self):
        return (self.amount * Decimal("0.065")).quantize(Decimal("0.01"))
