# Executive Portfolio — Django

A polished, fully dynamic portfolio website designed for corporate professionals. Every piece of content — hero text, about section, skills, education, experience, projects, contact details, social links — is managed from a secure admin panel at `/backend/`.

## Highlights

- **Elegant light theme** — cream/warm-white palette, refined rose-gold accents, Playfair Display + Inter typography.
- **Premium animations** — scroll-triggered fade-ins, subtle parallax, floating mesh gradients, smooth hover states.
- **Blended image handling** — uploaded headshots and project images use CSS masks and soft gradients so they dissolve into the page instead of sitting as harsh rectangles.
- **Fully dynamic content** — no hardcoded personal data. Everything editable from `/backend/`.
- **Secure admin-only auth** — one admin account, credentials loaded from `.env`. No public registration.

---

## Setup Guide (VS Code)

### 1. Open the project

Open `MPortfolio/` in VS Code (`File → Open Folder`).

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

- **Windows (bash):** `source venv/Scripts/activate`
- **Windows (PowerShell):** `.\venv\Scripts\Activate.ps1`
- **macOS / Linux:** `source venv/bin/activate`

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure admin credentials

Edit the `.env` file at the project root:

```
DJANGO_SECRET_KEY=change-this-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
ADMIN_EMAIL=admin@portfolio.com
ADMIN_PASSWORD=Admin@2024
```

Change `ADMIN_EMAIL` and `ADMIN_PASSWORD` to whatever you want to use for the single admin login. These are the **only** credentials that grant access to `/backend/`.

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Create the admin account

```bash
python manage.py setup_admin
```

This reads `ADMIN_EMAIL` / `ADMIN_PASSWORD` from `.env` and creates (or updates) the single admin user. Rerun any time you change the `.env` values.

### 7. Start the development server

```bash
python manage.py runserver
```

Open:

- **Public site:** http://127.0.0.1:8000/
- **Admin panel:** http://127.0.0.1:8000/backend/

Log in with the email and password from `.env`.

---

## Managing Content

Once logged in at `/backend/`, use the sidebar to edit:

| Section | What it controls |
|---|---|
| **Site Settings** | Site name, tagline, footer text, social links (LinkedIn, X, Instagram, GitHub, etc.), contact address. Appears everywhere. |
| **Home & About** | Hero name/role, hero image, about paragraphs, personal details (location, email, phone, availability), skills. |
| **Resume** | Resume PDF upload, education entries, experience entries. |
| **Portfolio** | Project cards — title, description, tech stack, image. |
| **Messages** | Incoming contact form submissions. |

All uploaded images automatically get the soft-blend treatment on the public site.

---

## Project Structure

```
MPortfolio/
├── manage.py
├── requirements.txt
├── .env                      # admin credentials + secret key
├── myproject/                # Django project config
│   ├── settings.py
│   └── urls.py
├── backend/                  # Admin CMS app
│   ├── models.py             # SiteSettings, HomeContent, Skill, Education, Experience, Project, ContactMessage
│   ├── views.py              # Secure admin views (@login_required)
│   ├── auth_backend.py       # Restricts login to configured ADMIN_EMAIL only
│   ├── management/commands/setup_admin.py
│   └── templates/backend/
├── frontend/                 # Public portfolio site
│   ├── views.py
│   ├── templates/frontend/
│   └── static/assets/
│       ├── css/main.css
│       └── js/main.js
├── media/                    # User uploads (created at runtime)
└── staticfiles/              # collectstatic output (production)
```

---

## Security Notes

- Passwords are hashed by Django's built-in auth (PBKDF2). No plaintext.
- Login is restricted to the single email in `ADMIN_EMAIL` — even if another user exists in the DB, the custom `AdminOnlyBackend` will reject them.
- All `/backend/` views require login via `@login_required`.
- CSRF protection is enabled on every form.
- Set `DEBUG=False` and rotate `DJANGO_SECRET_KEY` before deploying.

---

## Common Commands

```bash
python manage.py runserver              # start dev server
python manage.py setup_admin            # (re)create the admin user from .env
python manage.py makemigrations         # after editing models.py
python manage.py migrate                # apply migrations
python manage.py collectstatic          # bundle static files for production
```
