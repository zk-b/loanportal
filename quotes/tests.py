from decimal import Decimal

from django.test import TestCase

from .models import Broker, Loan


class LoanModelTests(TestCase):
    def test_str_shows_broker_and_amount(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        self.assertEqual(str(loan), "Smith & Co - 1000.00")

    def test_correct_annual_interest(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        self.assertEqual(loan.annual_interest(), Decimal("65.00"))


class LoanViewTests(TestCase):
    def test_loan_list_page_loads(self):
        response = self.client.get("/quotes/loans/")
        self.assertEqual(response.status_code, 200)

    def test_create_via_form(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        data = {"broker": broker.id, "amount": "5000.00"}
        response = self.client.post("/quotes/new/", data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Loan.objects.count(), 1)

    def test_invalid_amount_does_not_create_loan(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        data = {"broker": broker.id, "amount": "abc"}
        response = self.client.post("/quotes/new/", data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Loan.objects.count(), 0)


class LoanApiTests(TestCase):
    def test_api_lists_loans(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        response = self.client.get("/quotes/api/loans/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_api_ignores_status_on_create(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        response = self.client.post(
            "/quotes/api/loans/",
            {"broker": broker.id, "amount": "500.00", "status": "approved"},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["status"], "pending")


class LoanWorkflowTests(TestCase):
    def test_pending_can_move_to_in_review(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        loan.transition_to("in_review")
        loan.refresh_from_db()
        self.assertEqual(loan.status, "in_review")

    def test_pending_to_approved_raises_error(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        with self.assertRaises(ValueError):
            loan.transition_to("approved")

    def test_failed_move_keeps_status(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        with self.assertRaises(ValueError):
            loan.transition_to("approved")
        self.assertEqual(loan.status, "pending")

class LoanTransitionApiTests(TestCase):
    def test_allowed_transition_returns_200(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        url = f"/quotes/api/loans/{loan.id}/transition/"
        response = self.client.post(
            url, {"status": "in_review"}, content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "in_review")

    def test_illegal_transition_returns_400(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        url = f"/quotes/api/loans/{loan.id}/transition/"
        response = self.client.post(
            url, {"status": "approved"}, content_type="application/json"
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_empty_body_returns_400(self):
        broker = Broker.objects.create(name="Smith & Co", email="smith@example.com")
        loan = Loan.objects.create(broker=broker, amount=Decimal("1000.00"))
        url = f"/quotes/api/loans/{loan.id}/transition/"
        response = self.client.post(url, {}, content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_missing_loan_returns_404(self):
        response = self.client.post(
            "/quotes/api/loans/999/transition/",
            {"status": "in_review"},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 404)