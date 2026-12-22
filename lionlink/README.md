# LionLink - Real Estate Brokerage Management System

Django + Django REST Framework + SQLite, with a responsive Bootstrap 5 front end.

## Run it (Windows, macOS or Linux)
```
python -m venv venv
venv\Scripts\activate            # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo       # optional demo data (Gujarat sample deals)
python manage.py runserver
```
Open http://127.0.0.1:8000/

Demo logins (created by `seed_demo`):
- Administrator: `admin` / `Admin@12345` (opens the admin dashboard at /manage/)
- Agent: `riya` / `Agent@12345`

## Folder structure
```
lionlink/            project settings, urls, wsgi/asgi
core/                public site: home, about, calculator, enquiry form, Enquiry model, seed command
accounts/            agent registration, login/logout, AgentProfile, agent dashboard
transactions/        Transaction, Disbursement, Receipt models; agent list/submit/receipt views
console/             administrator dashboard: enquiries, agents, authorise payouts, issue receipts
api/                 DRF API: /api/health, /api/public/pages, /api/enquiries/, /api/transactions/
templates/           all HTML (base, partials, home, about, calculator, dashboards, receipt)
static/              css/lionlink.css, js/main.js (calculator), img/logo.svg
```

## Workflow
Agent submits a deal -> admin authorises the disbursement -> admin marks it paid -> a numbered digital receipt is issued.

## Settings you can change (lionlink/settings.py)
`LIONLINK_FEE_PERCENT` (default 10) and `TRADITIONAL_FEE_PERCENT` (default 30, used by the calculator).
Set `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=0` for production.
