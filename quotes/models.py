from decimal import Decimal

from django.db import models

ALLOWED_TRANSITIONS = {
    "pending": ("in_review", "withdrawn"),
    "in_review": ("approved", "rejected"),
    "approved": (),
    "rejected": (),
    "withdrawn": (),
}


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
            ("in_review", "In Review"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
            ("withdrawn", "Withdrawn"),
        ],
        default="pending",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.broker} - {self.amount}"

    def annual_interest(self):
        return (self.amount * Decimal("0.065")).quantize(Decimal("0.01"))

    def can_move(self, new_status):
        return new_status in ALLOWED_TRANSITIONS[self.status]

    def transition_to(self, new_status):
        if not self.can_move(new_status):
            raise ValueError(f"Cannot move from {self.status} to {new_status}")
        self.status = new_status
        self.save()