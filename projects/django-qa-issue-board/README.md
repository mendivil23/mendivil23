# Django QA Issue Board

A small, read-only Django application for reviewing a fictional bug backlog. It includes a web page, a JSON endpoint, a SQLite model and migration, sample data, and a reproducible test suite.

**Scope:** This AI-assisted practice demo was prepared for this portfolio. It is not employer work, a production deployment, or evidence of prior professional Django experience. No real tickets, customer records, or credentials are included.

[Application code](workboard/views.py) · [Django model](workboard/models.py) · [QA test plan](QA.md) · [Automated tests](workboard/tests.py) · [Sample data](workboard/fixtures/demo_issues.json)

## What to look at first

1. The homepage shows four sample issues. Choose **Open** and **High** to isolate one issue.
2. Open `/api/issues/?status=open&severity=high` to see the same selection as JSON:

```json
{
  "count": 1,
  "issues": [
    {"id": 1, "title": "CSV totals omit the last row", "status": "open", "severity": "high"}
  ]
}
```

3. Compare the [test plan](QA.md) with the [automated tests](workboard/tests.py). They show how expected behavior is checked for bad input, empty results, and unsupported writes.

## Run locally

Requires Python 3.12 and Django 5.2 LTS. From this folder:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata demo_issues
python manage.py runserver
```

On Windows, activate with `.venv\Scripts\Activate.ps1` instead. Open `http://127.0.0.1:8000/`. The sample is configured for local use only. It does not include login, ticket editing, or production settings.

## Run the tests

```sh
python manage.py check
python manage.py test -v 2
```

The suite uses a separate test database and four fictional issues. All 9 tests passed on Python 3.12 with Django 5.2.20 on December 14, 2026.
