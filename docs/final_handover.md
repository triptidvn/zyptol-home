# Handover guide for Zyptol Home

## What you are receiving

- The complete source code of the website, with its Git history.
- All website images, their full-size masters and the scripts that created them (`design/`).
- Setup and maintenance instructions (`README.md`), competitor research and a testing report (`docs/`).

The site has no database, customer accounts, payments, cookies or paid plugins. There is no admin panel. Text and settings are changed in two files, `content.py` and `config.py`.

## Please confirm before launch

| Item | Current state | Where to change it |
|---|---|---|
| WhatsApp number | +91 89790 60374, on every button. Send one test message to confirm it reaches you. | `config.py` |
| Brand name | The logo supplied reads "Zyptol **Homes**"; the brief says "Zyptol **Home**". Text follows the brief and the logo is unchanged. | `config.py`, `content.py`, `templates/` |
| Logo file | Cut out from a 1600 x 533 image. Please supply the original vector file (SVG, AI or PDF). | `static/images/logo/` |
| Product pictures | Computer-generated illustrations, labelled as such on the site. Replace them with real photographs when packaging is final. | See README, "Replace an image" |
| Product text | General purpose and use only. Add price, size, ingredients or certifications only when confirmed. | `content.py` |
| Mission, vision, values | Written from the brief. Please approve the wording. | `templates/partials/about.html`, `content.py` |
| Packaging advertising | Described as "in development". Placement types (carton panel, label space) are concepts. | `templates/partials/partnerships.html` |
| Social media, email, address | None supplied, so none shown. | `SOCIAL_LINKS` in `config.py` |

## On launch day

At 12:00 AM IST on 4 January 2027 the countdown changes to "We're Live!" by itself. Nothing needs to be pressed. Afterwards, update "Launching 4 January 2027" in the footer, page description and buttons to match how you are selling.

## Transferring ownership

The website must not stay on the intern's accounts.

1. **GitHub.** Zyptol creates a GitHub organisation. The intern opens the repository's *Settings > General > Danger Zone > Transfer ownership* and enters the organisation's name. An owner there accepts.
2. **Hosting.** Zyptol creates its own free Render account, connects it to the transferred repository and deploys it (README, "Put it online"). This is simpler than moving the old service.
3. **Domain.** Buy the domain in Zyptol's name. Add it in Render under *Settings > Custom Domains*, follow the DNS steps shown, then set `SITE_URL` to the new address and redeploy.
4. **Remove access.** Once the new site works, delete the intern's Render service and remove the intern from the GitHub organisation.

Sign-off:

- [ ] Repository belongs to Zyptol
- [ ] Hosting runs on Zyptol's account
- [ ] Domain, if bought, is registered to Zyptol
- [ ] A test WhatsApp message was received
- [ ] Intern access removed

## Adding online ordering later

Each product already has a permanent ID (`slug`) and one entry in `content.py`. To grow into a shop:

1. Move `PRODUCTS` into a database and add confirmed price, size and stock.
2. Add a page per product at `/products/<slug>`.
3. Replace the `wa_button` in `products.html` with "Add to cart", and keep WhatsApp for questions.
4. Add a payment provider with server-side checks. The site must then run as a Flask web service, not as static files.

## Image sources and licences

- Product, room and packaging images were generated for this project with Blender 5.3.1. `design/render-scripts/` holds the scripts.
- Plants, furniture, vases and surface textures inside the scenes come from Poly Haven (CC0, free for commercial use).
- The DM Sans typeface uses the SIL Open Font License (`static/fonts/DMSans-OFL.txt`).
- The WhatsApp symbol belongs to WhatsApp and is used only to mark WhatsApp links.
