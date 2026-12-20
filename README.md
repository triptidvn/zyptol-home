# Zyptol Home website

The pre-launch shop for Zyptol Home: five 500 ml home-cleaning products, a cart, a combo builder and pre-booking on WhatsApp. Launch: 4 January 2027.

Live: https://zyptol-home.onrender.com

## What it does

- Separate pages for the shop, each room, each product, combos, refills, about, business, advertising and contact
- Shop by room (Kitchen, Bathroom, Living space) or by what needs cleaning
- Cart with quantities, saved in the visitor's browser
- Combo builder: 2 to 12 bottles in a crate, or a ready set
- WhatsApp message written from the cart, combo or enquiry form
- Countdown to 12:00 AM IST on 4 January 2027, then "We're live!"
- Phone layout with a fixed bottom bar

**Built with** Python, Flask, Jinja2, HTML, CSS and plain JavaScript. There is no database: carts stay in the browser and enquiries go to WhatsApp.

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
content.py             Products, rooms, needs, combo sets, form questions, messages
app.py                 Page addresses, form checks, WhatsApp links
templates/             One file per page
  base.html            Shared page frame
  macros.html          Product card, quantity buttons, countdown, form
  partials/            Header, footer, phone bar
static/                CSS, JavaScript, fonts and optimised pictures
design/masters/        Full-size pictures
design/render-scripts/ Scripts that made the pictures
scripts/               Picture optimiser
tests/                 Browser tests
docs/                  Redesign plan, research, testing report, handover guide
```

## Common changes

**Add a price.** In `content.py`, change `"price": None` to a number, for example `"price": 199`. Cards, product pages, cart and combos then show ₹199. The cart shows each price but does not add up a total in rupees.

**Add directions, ingredients or a refill pack.** Fill in the `directions`, `ingredients` or `refill` line of the product in `content.py`. The "to be confirmed" text disappears.

**WhatsApp number.** Edit `WHATSAPP_NUMBER` (digits only, with country code) and `WHATSAPP_DISPLAY` in `config.py`. Every button updates.

**Social links.** Add them to `SOCIAL_LINKS` in `config.py`. They appear in the footer.

**Launch date.** Edit `LAUNCH_AT` and `LAUNCH_LABEL` in `config.py`. Keep `+05:30`, which is India's time zone.

**Replace a picture.** Save the new one in `design/masters/` under the same file name. Product pictures are 4:5, for example `floor-cleaner-studio.jpg` at 1080 x 1350. The `-cut.png` files need a transparent background. Then run:

```powershell
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python scripts\optimise_images.py
```

When you use real photographs, also remove "design mock-up" from the picture descriptions in `product_detail.html` and the note in `footer.html`.

## Test it

```powershell
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python tests\test_site.py
```

This uses Microsoft Edge, opens every page at six screen sizes and saves pictures in `tests/screenshots/`. Add a web address to test the live site. For Firefox or Safari's engine, run `.\.venv\Scripts\python -m playwright install firefox webkit` once, then add `--firefox` or `--webkit`.

## Put it online

The site runs on Render as a Flask web service with Gunicorn. `render.yaml` holds the settings, and every push to `main` on GitHub deploys by itself.

**New account:** put the code in a GitHub repository, sign in at https://dashboard.render.com, choose *New > Blueprint* and pick the repository. HTTPS is automatic. Render tells the app its own address; add `SITE_URL` under *Environment* only for a custom domain, for example `https://www.example.com`.

**Good to know.** Render's free plan sleeps after 15 minutes without visitors, and the next visit can take about a minute. Before sharing QR codes or Instagram links widely, move to a plan that stays awake.

## Links for QR codes and Instagram

Each product has a short address, for example `https://zyptol-home.onrender.com/product/hand-wash`. A combo set can be opened directly with `/combos?set=kitchen`, `/combos?set=bathroom` or `/combos?set=home`. Use the final domain before printing QR codes, because a printed address cannot be changed.
