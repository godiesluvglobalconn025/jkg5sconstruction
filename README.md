# JKG5S Construction Company Ltd — Django Web Application

Official Django web application for **JKG5S Construction Company Ltd** (*General Construction, Real Estate & Suppliers*), serving Bauchi State, Plateau State (Jos), and across Nigeria.

## Features
- **Landing Page (`/`):** Hero showcase, company highlights, *Who We Are* overview, **7 DB-driven services** (including **Real Estate Development & Property Services**), dedicated **Real Estate Division** spotlight, *Why Choose JKG5S*, and CTAs.
- **About Us (`/about/`):** Company background, Vision, Mission, 5 Core Values, 4-step delivery process, and Commitment.
- **Contact Us (`/contact/`):** Minimalistic contact directory, service dropdown selector backed by SQLite/PostgreSQL, server-side validation, persisted inquiry reference numbers (`JKG-0001`), instant WhatsApp/Email summary forwarding, and Jos & Bauchi office maps.
- **Django Admin (`/admin/`):** Manage `Service` records, `RealEstateOffering` items, and incoming `ContactInquiry` submissions (status tracking and staff notes).

## Local Setup & Run

```powershell
# 1. Install dependencies
pip install -r requirements.txt

# 2. Apply migrations (automatically seeds the 7 services and 4 real estate offerings)
python manage.py migrate

# 3. Create an admin account for /admin/
python manage.py createsuperuser

# 4. Run the development server
python manage.py runserver
```

## Deploying to Vercel
Vercel CLI natively detects Django (`manage.py`, `requirements.txt`, and `pyproject.toml`), installs dependencies with `uv`, and automatically runs `collectstatic` using `STATIC_ROOT`.

1. Import the GitHub repository in **Vercel → Add New → Project** (Framework Preset: **Other** / **Django**, no custom build command needed).
2. Add these **Environment Variables** in Vercel Project Settings for persistent production storage:
   - `DJANGO_SECRET_KEY`: strong random secret string
   - `DJANGO_DEBUG`: `False`
   - `DATABASE_URL`: PostgreSQL connection string (e.g. Neon or Supabase, since Vercel's serverless filesystem is ephemeral)
3. Deploy, then run migrations once against your production `DATABASE_URL`:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
