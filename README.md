# Loan Portal

A small Django application where brokers can request loan quotes and view existing loans. I built it as a learning project to practise Django, automated testing and handling money safely in Python.

## Features
- Loan list page showing each loan's broker, amount, status and annual interest
- Quote request form: validates input, saves the loan and redirects to the list; invalid input redisplays the form with errors
- Annual interest at a fixed 6.5%, calculated with `Decimal` and rounded to the penny to avoid floating-point errors
- Django admin for managing brokers and loans
- 5 tests: 2 unit tests on the model and 3 integration tests on the views

## Tech
- Python, Django
- SQLite
- Django's built-in test framework
- python-dotenv (secret key kept out of the code)
- Ruff (linting and formatting)

## Running it locally
```bash
git clone https://github.com/zk-b/loanportal.git
cd loanportal
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

Create a `.env` file in the project root containing:
```
DJANGO_SECRET_KEY=any-long-random-string
```

Then:
```bash
python manage.py migrate
python manage.py runserver
```

The loan list is at http://127.0.0.1:8000/quotes/loans/ and the quote form at http://127.0.0.1:8000/quotes/new/

## Running the tests
```bash
python manage.py test quotes
```

## What's next
- A REST API for loans
- A CI pipeline running the tests on every push
- A loan approval workflow (pending → approved/rejected)
- A small Go service