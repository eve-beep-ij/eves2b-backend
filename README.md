
# EVES2B Backend

Django REST API for the EVES2B catering and private dining website. It receives quote requests from the website, saves them, and emails the business and the customer.

The website itself lives in a separate repository: [eves2b](https://github.com/eve-beep-ij/eves2b).

## What it does

- Accepts quote requests from the website form
- Stores them in the database, where they can be read in the Django admin
- Emails the business a notification, with the customer's address as the reply-to
- Emails the customer a short confirmation
- Limits each visitor to 10 requests per hour to reduce spam

## Built with

- Python and Django 6.1
- Django REST Framework
- django-cors-headers
- python-dotenv
- SQLite (for development)

## API

**POST** `/api/quotes/`

| Field | Required | Notes |
| --- | --- | --- |
| `name` | Yes | |
| `company` | Yes | |
| `email` | Yes | |
| `phone` | No | |
| `event_type` | Yes | `catering` or `dining` |
| `event_date` | Yes | Format `YYYY-MM-DD` |
| `headcount` | Yes | Number of guests |
| `message` | No | |

A successful request returns `201 Created`. Quote requests can only be created through the API. They are read in the Django admin at `/admin/`.

## Run it locally

1. Clone the project and open the folder:

```bash
git clone https://github.com/eve-beep-ij/eves2b-backend.git
cd eves2b-backend
```

2. Create and activate a virtual environment, then install the packages:

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

3. Create a file called `.env` in the main folder (see the variables below).

4. Set up the database, create an admin login and start the server:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The API is now at `http://127.0.0.1:8000/api/quotes/` and the admin is at `http://127.0.0.1:8000/admin/`.

## Environment variables

Put these in a `.env` file. It is listed in `.gitignore`, so it is never uploaded.

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django's secret key |
| `GMAIL_ADDRESS` | Gmail account used to send email |
| `GMAIL_APP_PASSWORD` | App password for that Gmail account |
| `QUOTE_NOTIFY_EMAIL` | Where quote notifications are delivered |

If the Gmail variables are not set, emails are printed in the terminal instead of being sent.

## Before deploying

- Set `DEBUG = False` and fill in `ALLOWED_HOSTS` in `core/settings.py`
- Add the live website address to `CORS_ALLOWED_ORIGINS`
- Use a production database and keep every secret in environment variables