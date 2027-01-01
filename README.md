# Loan Portal

![CI](https://github.com/zk-b/loanportal/actions/workflows/ci.yml/badge.svg)

Small Django application for brokers to request loan quotes, view loans and move loans through an approval workflow. Learning project covering Django, REST APIs, automated testing and safe money handling in Python.

## Features
- Loan list page: broker, amount, status and annual interest per loan
- Quote request form: validates input, saves loan, redirects to list; invalid input redisplays form with errors
- Annual interest at fixed 6.5%, calculated with `Decimal` and rounded to nearest penny to avoid floating-point errors
- Approval workflow: each status can only move to certain next statuses; illegal moves refused
- REST API for listing, creating and transitioning loans (Django REST Framework)
- Django admin for managing brokers and loans
- Automated tests covering model, views and API, run on every push via GitHub Actions

## Approval workflow
```
pending ──► in_review ──► approved
   │            │
   │            └──────► rejected
   └──► withdrawn
```
`approved`, `rejected` and `withdrawn` are final. Rules defined in one place (`ALLOWED_TRANSITIONS` in `models.py`); all status changes go through `Loan.transition_to()`, which raises an error on illegal moves.

## API
| Method | URL | Purpose |
|---|---|---|
| GET | `/quotes/api/loans/` | List loans as JSON |
| POST | `/quotes/api/loans/` | Create loan (`broker`, `amount`). `status` is read-only; new loans always start `pending` |
| POST | `/quotes/api/loans/<id>/transition/` | Move loan to new status, e.g. `{"status": "in_review"}` |

Transition endpoint returns:
- `200` with updated loan if move allowed
- `400` with error message if move illegal or no status given
- `404` if loan doesn't exist

## Tech
- Python, Django, Django REST Framework
- SQLite
- GitHub Actions (CI)

## Running locally
```bash
git clone https://github.com/zk-b/loanportal.git
cd loanportal
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

Create `.env` in project root:
```
DJANGO_SECRET_KEY=any-long-random-string
```

Then:
```bash
python manage.py migrate
python manage.py runserver
```

- Loan list: http://127.0.0.1:8000/quotes/loans/
- Quote form: http://127.0.0.1:8000/quotes/new/
- API: http://127.0.0.1:8000/quotes/api/loans/

## Running tests
```bash
python manage.py test quotes
```
- Model: `__str__`, interest calculation, allowed and refused transitions
- Views: loan list page, valid and invalid form submissions
- API: listing, creation (including read-only status), transition responses (200, 400, 404)

## What's next
- Diagram of approval workflow
- Small Go service calling the API
- Buttons on web pages for moving loans between statuses