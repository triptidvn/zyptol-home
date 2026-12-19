# Zyptol Home website

The pre-launch brand website for Zyptol Home. It introduces the brand, shows the five launch products, counts down to 4 January 2027 and lets visitors pre-book or enquire on WhatsApp.

## What it does

- Five launch products, each with its own ready-written WhatsApp message
- Separate messages for general, pre-booking, business and advertising enquiries
- Live countdown to 12:00 AM IST on 4 January 2027, then "We're Live!"
- Sections for the brand, approach, sustainability, business customers and packaging partnerships
- Layouts for phones, tablets and desktops
- Page title, description, sharing preview, sitemap, favicon and image descriptions

**Built with** Python, Flask, Jinja2, HTML, CSS and plain JavaScript. There is no database or CSS framework because the site does not need one.

## Run it on Windows

You need Python 3.12 or newer. In PowerShell, inside the `zyptol-home` folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python app.py
```

Open http://127.0.0.1:5000. Press `Ctrl + C` to stop. After editing a file, stop and start it again.

## Where things are

```
config.py              WhatsApp number, launch time, site address, social links
content.py             Products, values, business types and WhatsApp messages
app.py                 Flask app: builds the page and the WhatsApp links
freeze.py              Exports the site to dist/ as plain files for hosting
templates/             Page layout, with one file per section in partials/
static/                CSS, JavaScript, font and optimised images
design/masters/        Full-size images
design/render-scripts/ Scripts that generated the images
scripts/               Image optimiser
tests/                 Browser tests
docs/                  Research, testing report and handover guide
```

## Common changes

**WhatsApp number.** Edit `WHATSAPP_NUMBER` (digits only, with country code) and `WHATSAPP_DISPLAY` in `config.py`. Every button updates.

**Product or message text.** Edit `content.py`. Section text is in `templates/partials/`.

**Launch date.** Edit `LAUNCH_AT` and `LAUNCH_LABEL` in `config.py`. Keep `+05:30`, which is India's time zone.

**Replace an image.** Save the new picture in `design/masters/` under the same file name (for example `p_floor.jpg`, shape 4:5, at least 1080 x 1350). Then run:

```powershell
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python scripts\optimise_images.py
```

When you use real photographs, also remove the word "Illustrative" from the image descriptions and the notes under the products, partnerships and footer.

## Test it

```powershell
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python tests\test_site.py
```

This uses Microsoft Edge, opens the site at seven screen sizes and saves pictures in `tests/screenshots/`. To check the live site, add its address to the end of the command. For Firefox or Safari's engine, run `.\.venv\Scripts\python -m playwright install firefox webkit` once, then add `--firefox` or `--webkit`.

## Put it online

The site runs on Render as a Flask web service. `render.yaml` holds all the settings.

**1. GitHub.** Create an empty repository named `zyptol-home` at https://github.com/new (no README). Then:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/zyptol-home.git
git push -u origin main
```

A browser window opens for you to sign in.

**2. Render.** Sign in at https://dashboard.render.com with GitHub. Choose *New > Blueprint*, pick the repository and confirm. Render installs `requirements.txt` and starts the app with Gunicorn. HTTPS is automatic.

**3. Site address.** Nothing to set: Render tells the app its own address. Add `SITE_URL` under *Environment* only when you connect a custom domain, for example `https://www.example.com`.

**4. Test the live site.**

```powershell
.\.venv\Scripts\python tests\test_site.py https://zyptol-home.onrender.com
```

**Good to know.** Render's free web service sleeps after 15 minutes without visitors, and the next visit can take about a minute to load. Before launch, Zyptol can move to a paid plan, or host the site as plain files, which never sleep: `freeze.py` exports them to `dist/` (set `SITE_URL` first).
