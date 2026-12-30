# 🏨 HotelHub - Django Hotel Booking System

HotelHub is a premium, modern, responsive web application for managing room views, reservations, and customer feedback, built with Django.

## ✨ Features

- **User Authentication**: Secure guest registration, login, logout, and profile tracking.
- **Accommodation Discovery**: View rooms styled as grids with capacity tags, average rating badges, and features.
- **Dynamic Search & Filters**: Search rooms by check-in/out date ranges and guest capacity.
- **Live Booking Calculator**: Live date-range validation and total cost calculation (including taxes/fees) using an AJAX backend endpoint.
- **Reservations Dashboard**: Timeline view of upcoming, active, completed, and cancelled bookings.
- **Interactive Reviews**: Allows users who have completed stays to write reviews.
- **Dark/Light Mode**: Elegant theme toggler that persists guest preferences using LocalStorage.

## Tech Stack

- **Backend**: Django (Python)
- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **Database**: SQLite (default; easy to switch to PostgreSQL)
- **Auth**: Django built-in authentication

---

## 🛠️ Setup & Installation

**Recommended:** Python 3.10 or higher.

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Prem-Yelwande/hotel_booking_system.git
   cd hotel_booking_system
   ```

2. **Set up Virtual Environment** (Optional but recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
   > Always activate the virtual environment before installing packages or running the server.

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   > The `requirements.txt` pins Django to `>=4.2,<6` for compatibility. Additional packages can be added as needed.

4. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Seed Sample Data**:
   Populate the database with test users, rooms, room types, reviews, and bookings:
   ```bash
   python seed_data.py
   ```
   > After seeding, you can immediately run the test suite to verify everything works: `python manage.py test`.

6. **Start the Development Server**:
   ```bash
   python manage.py runserver
   ```
   > Tip: If port 8000 is busy, use `python manage.py runserver 8001` (or any free port).

> **Note:** `db.sqlite3` is listed in `.gitignore` and is not committed. After cloning you must always run `migrate` and `seed_data.py` to create a fresh local database.

---

## 👤 Test Accounts

After running `seed_data.py`, you can test the application using:

- **Django Admin Console (`/admin/`)**:
  - Username: `admin`
  - Password: `admin123`

- **Customer Alice** (Has completed stays, can write reviews):
  - Username: `alice`
  - Password: `alice123`

- **Customer Bob** (Has upcoming reservations, can cancel bookings):
  - Username: `bob`
  - Password: `bob123`

## Notes

- Static room images live under `bookings/static/bookings/images/`.
- The project uses the default SQLite database (`db.sqlite3`) which is created automatically on the first `migrate`.
- SQLite is perfect for local development and demos; switch to PostgreSQL for production.
- Always back up your database before making major model changes.
- This project is intended for educational and demonstration purposes only.
- Room availability is calculated in `bookings/models.py` via the `is_available` method on the `Room` model.

## Development Tips

- Always use a virtual environment and install from `requirements.txt` for consistent setups across machines.
- In production, change the default test account passwords and prefer environment variables for any sensitive configuration.
- Prefer setting `SECRET_KEY` and database credentials via environment variables even during local development to build good habits and avoid accidental commits of secrets.
- SQLite works well for local development; consider PostgreSQL when deploying.
- Use `python manage.py createsuperuser` to create additional admin accounts if needed beyond the seeded test users.
- Run `python manage.py check` before deploying to catch configuration issues early.
- **Production readiness:** Run `python manage.py check --deploy` to surface common production misconfigurations (e.g. DEBUG, SECRET_KEY, ALLOWED_HOSTS).
- **Production reminder:** Set `DEBUG = False`, configure `ALLOWED_HOSTS`, and use a proper secret key from environment variables before deploying.
- For production, use a WSGI server such as Gunicorn (`gunicorn hotel_booking_project.wsgi`) behind a reverse proxy (Nginx/Caddy) instead of the development server.
- After making changes to models, run `python manage.py makemigrations` followed by `migrate`.
- **Tip:** Preview migration changes without applying them using `python manage.py makemigrations --dry-run`.
- Use `python manage.py shell` to interactively explore models and data after seeding.
- For frontend changes, hard-refresh the browser (Ctrl+Shift+R) to clear cached CSS/JS.
- **Tip:** Bind the development server to all interfaces with `python manage.py runserver 0.0.0.0:8000` when testing from another device on the same network.
- **Tip:** Run the test suite (`python manage.py test`) after any code or model changes to catch regressions early.
- **Tip:** Consider using `django-environ` or similar to load settings from a `.env` file for cleaner configuration management.
- **Tip:** After seeding, visit `/admin/` with the admin credentials to inspect models and relationships.
- **Tip:** Use `python manage.py test --verbosity=2` for detailed test output during development.
- **Tip:** Check for outdated packages periodically with `pip list --outdated` and test after any upgrades.
- **Tip:** Regularly back up `db.sqlite3` (e.g., copy the file) before running migrations or seeding to avoid data loss during development.
- **Tip:** When testing the dark/light mode toggler, use an incognito/private window or hard-refresh to avoid localStorage cache interference.
- **Tip:** Review Django's official security checklist and release notes before any production deployment.
- **Tip:** Install `django-debug-toolbar` for richer local debugging of SQL queries and request context.
- **Tip:** Use the Django admin interface (`/admin/`) after seeding to quickly inspect and edit rooms, bookings, and users without writing custom queries.
- **Tip:** Before deploying, generate a new SECRET_KEY with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` and store it securely in environment variables.
- **Tip:** Keep a dated copy of `db.sqlite3` (e.g. `db.sqlite3.bak-YYYYMMDD`) before running seed scripts or large migrations so you can easily restore if needed.
- **Tip:** Use `python manage.py showmigrations` to inspect applied migrations before deploying or debugging schema issues.
- **Tip:** Periodically copy `db.sqlite3` to a timestamped backup before experimenting with new features.
- **Tip:** Preview static file collection without writing files using `python manage.py collectstatic --dry-run`.
- **Tip:** Run `python manage.py check` after any settings or configuration change to catch issues early.
- **Tip:** Create a dated backup of `db.sqlite3` before any experimental model changes: `cp db.sqlite3 db.sqlite3.bak-$(date +%Y%m%d)`.
- **Tip:** The Django development server is single-threaded and intended only for local demos; do not use it for concurrent load testing or any production traffic.
- **Tip:** Run `python manage.py showmigrations --plan` to see the exact order migrations will be applied before running them on a production-like database.

## Project Structure

- `bookings/` — Django app containing models, views, templates, static files, and tests.
- `hotel_booking_project/` — Project-level settings, URLs, and WSGI/ASGI configuration.
- `seed_data.py` — Script that populates the database with realistic sample data for testing.
- `manage.py` — Django's command-line utility for administrative tasks.

## Running Tests

```bash
python manage.py test
# For more verbose output:
python manage.py test --verbosity=2
```

This runs the unit tests located in `bookings/tests.py`. Use `python manage.py test bookings` to run only the bookings app tests.

## Troubleshooting

- If you see `ModuleNotFoundError: No module named 'django'`, activate your virtual environment and reinstall from `requirements.txt`.
- For a clean database reset: delete `db.sqlite3`, then re-run `python manage.py migrate` and `python seed_data.py`.
- Ensure Python 3.10+ is used for best compatibility with Django 4.2+/5.x.
- If static files are missing in the browser, run `python manage.py collectstatic` (useful when deploying).
- If migrations fail due to conflicts, try `python manage.py migrate --fake-initial` as a last resort after reviewing the migration files.
- If forms fail with CSRF errors, ensure templates include `{% csrf_token %}`.
- If the server fails to start with "address already in use", another process is bound to port 8000. Stop it or use `python manage.py runserver 8001`.

## Security Note

The test accounts above use simple passwords for local development only. Never use these credentials in production. Always change default passwords and use strong, unique credentials, preferably managed via environment variables or a secrets manager.

## Contributing

Contributions are welcome! Small improvements, bug fixes, and documentation updates are appreciated. Please open a pull request with a clear description of the change. Run the test suite before submitting.

---
*Last updated: 2026-12-30*
