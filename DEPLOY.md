# Deploying to PythonAnywhere

Target URL: **https://malavikakv.pythonanywhere.com**

You do the clicks; I've prepared the code. Follow these steps in order.

---

## 1. Sign up / log in

1. Go to https://www.pythonanywhere.com and create a **Beginner (free)** account.
2. Your username must be `malavikakv` — otherwise the URL won't match, and you'll need to update `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` (in `myproject/settings.py`), and the `PROJECT_ROOT` path in `pythonanywhere_wsgi.py`.

---

## 2. Upload your project

Two options — pick one.

### Option A: Push to GitHub, then clone (recommended)

On your Windows machine:
```bash
cd C:\Users\Aswin\MPortfolio
git init
git add .
git commit -m "Initial commit"
```
Create a new repo on GitHub, then:
```bash
git remote add origin https://github.com/<you>/MPortfolio.git
git push -u origin main
```

On PythonAnywhere → **Consoles** → start a **Bash** console:
```bash
cd ~
git clone https://github.com/<you>/MPortfolio.git
```

### Option B: Zip and upload

1. On your PC, zip the project **without** the `venv/` folder and **without** `db.sqlite3` if you want a fresh database.
2. On PythonAnywhere → **Files** → upload the zip to `/home/malavikakv/`.
3. In a Bash console: `cd ~ && unzip MPortfolio.zip`.

---

## 3. Create a virtualenv on PythonAnywhere

In a Bash console:
```bash
cd ~/MPortfolio
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

If `python3.10` isn't available, try `python3.11` — either works with Django 4.2.

---

## 4. Create the production `.env`

Still in the Bash console:
```bash
cd ~/MPortfolio
cp .env.production.example .env
nano .env
```

Fill in the real values:
- `DJANGO_SECRET_KEY` — generate a new one:
  ```bash
  python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
  ```
- `DEBUG=False`
- `ALLOWED_HOSTS=malavikakv.pythonanywhere.com`
- `ADMIN_EMAIL` / `ADMIN_PASSWORD` — the credentials you'll use to log into `/backend/`.

Save with `Ctrl+O`, `Enter`, then `Ctrl+X`.

---

## 5. Run migrations and collect static files

```bash
cd ~/MPortfolio
source venv/bin/activate
python manage.py migrate
python manage.py collectstatic --noinput
```

---

## 6. Configure the Web tab

1. Go to **Web** → **Add a new web app**.
2. Domain: accept the default (`malavikakv.pythonanywhere.com`).
3. Framework: choose **Manual configuration** (NOT the Django wizard).
4. Python version: pick the same one you used for the venv (e.g. Python 3.10).

Now scroll down the Web tab and fill in:

**Code section**
- **Source code:** `/home/malavikakv/MPortfolio`
- **Working directory:** `/home/malavikakv/MPortfolio`

**Virtualenv section**
- Path: `/home/malavikakv/MPortfolio/venv`

**WSGI configuration file**
- Click the link (something like `/var/www/malavikakv_pythonanywhere_com_wsgi.py`).
- Delete everything and paste the contents of `pythonanywhere_wsgi.py` from this repo.
- Save.

**Static files section** — add two entries:

| URL       | Directory                              |
|-----------|----------------------------------------|
| `/static/`| `/home/malavikakv/MPortfolio/staticfiles` |
| `/media/` | `/home/malavikakv/MPortfolio/media`       |

---

## 7. Reload and test

1. At the top of the Web tab, click the big green **Reload** button.
2. Visit https://malavikakv.pythonanywhere.com — the site should load.
3. Visit https://malavikakv.pythonanywhere.com/backend/ and log in with the `ADMIN_EMAIL` / `ADMIN_PASSWORD` from your `.env`.

---

## 8. Troubleshooting

- **"DisallowedHost" error** → `ALLOWED_HOSTS` in `.env` doesn't include `malavikakv.pythonanywhere.com`.
- **CSS/images missing** → you skipped `collectstatic`, or the static mapping in the Web tab is wrong.
- **500 error** → open the **Error log** link on the Web tab; the traceback tells you what's wrong. Common cause: forgot to `pip install -r requirements.txt` in the venv.
- **Login says "Invalid credentials"** → the `.env` isn't being loaded. Confirm `pythonanywhere_wsgi.py` points to the right project path and reload the web app.

---

## 9. Keep it alive

Free-tier web apps go into a "tarpit" (get slowed/blocked) after ~3 months without renewal. Log into PythonAnywhere every couple of months and click the **"Run until..."** button on the Web tab to reset the clock.

---

## When you update code later

```bash
cd ~/MPortfolio
git pull        # if you deployed from GitHub
source venv/bin/activate
pip install -r requirements.txt   # only if requirements changed
python manage.py migrate           # only if models changed
python manage.py collectstatic --noinput
```
Then hit **Reload** on the Web tab.
