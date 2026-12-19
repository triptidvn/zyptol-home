"""Browser tests for the Zyptol Home website.

Run:  python tests/test_site.py            (starts the Flask app itself)
      python tests/test_site.py https://...  (checks a live deployment)
Uses the Microsoft Edge already installed on Windows. For other browsers, run
`python -m playwright install firefox webkit` once and add --firefox or --webkit.
"""
import sys
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import config  # noqa: E402
import content  # noqa: E402

BROWSER = next((b for b in ("firefox", "webkit") if f"--{b}" in sys.argv), "edge")
SHOTS = ROOT / "tests/screenshots" / BROWSER
SIZES = {"mobile-360": (360, 740), "mobile-390": (390, 844), "tablet-768": (768, 1024),
         "tablet-1024": (1024, 768), "laptop-1280": (1280, 720), "laptop-1440": (1440, 900), "desktop-1920": (1920, 1080)}
results = []


def check(name, ok, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}{'  -> ' + str(detail) if detail and not ok else ''}")


def read_timer(page):
    return page.evaluate("""() => [...document.querySelectorAll('.hero [data-unit]')].map(e => +e.textContent)""")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        url = args[0].rstrip("/") + "/"
    else:
        from werkzeug.serving import make_server
        import logging
        from app import app
        logging.getLogger("werkzeug").setLevel(logging.ERROR)
        server = make_server("127.0.0.1", 5055, app, threaded=True)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = "http://127.0.0.1:5055/"
    SHOTS.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge") if BROWSER == "edge" else getattr(p, BROWSER).launch()
        errors = []

        def open_page(size, **kw):
            page = browser.new_context(viewport={"width": size[0], "height": size[1]}, **kw).new_page()
            page.on("console", lambda m: errors.append(m.text) if m.type in ("error", "warning") else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("response", lambda r: errors.append(f"{r.status} {r.url}") if r.status >= 400 else None)
            return page

        # ---- content and links
        page = open_page((1440, 900))
        page.goto(url, wait_until="load")
        names = page.locator(".card-body h3").all_inner_texts()
        check("Exactly the five launch products, in order", names == [x["name"] for x in content.PRODUCTS], names)
        check("Every product has image, introduction, intended use and button", page.evaluate(
            "() => [...document.querySelectorAll('.card:not(.card-all)')].every(c => c.querySelector('img[alt]') && c.querySelector('.use') && c.querySelectorAll('p').length === 2 && c.querySelector('a.btn'))"))
        for item in content.PRODUCTS:
            href = page.locator(f"#{item['slug']} a.btn").get_attribute("href")
            u = urlparse(href)
            text = parse_qs(u.query)["text"][0]
            check(f"WhatsApp message: {item['name']}", u.netloc == "wa.me" and u.path == "/" + config.WHATSAPP_NUMBER
                  and text == content.MESSAGES["product"].format(name=item["name"]), href)
        wa = page.locator("a[href*='wa.me'], a[href*='whatsapp']")
        every = wa.evaluate_all("els => els.map(e => [e.href, e.target, e.rel])")
        check(f"All {len(every)} WhatsApp links use the official number and a new tab",
              all(h.startswith(f"https://wa.me/{config.WHATSAPP_NUMBER}?text=") and t == "_blank" and "noopener" in r for h, t, r in every))
        texts = {parse_qs(urlparse(h).query)["text"][0] for h, _, _ in every}
        check("General, pre-book, B2B and partnership messages present",
              all(content.MESSAGES[k] in texts for k in ("general", "prebook", "business", "partnership")))
        broken = page.evaluate("() => [...document.querySelectorAll('a[href*=\"#\"]')].filter(a => !document.getElementById(a.hash.slice(1))).map(a => a.href)")
        check("No broken internal links", not broken, broken)
        check("No placeholder '#' links", page.locator("a[href='#'], a:not([href])").count() == 0)

        # ---- navigation
        for link_id in ("about", "products", "approach", "business", "partnerships", "contact"):
            page.locator(f"#menu a[href$='#{link_id}']").click()
            page.wait_for_function(
                "id => { const t = document.getElementById(id).getBoundingClientRect().top; return Math.abs(t - 84) < 3 || innerHeight + scrollY >= document.documentElement.scrollHeight - 2 }",
                arg=link_id, timeout=6000)
        check("Navigation scrolls to every section", True)
        with page.context.expect_page() as popup:
            page.locator("#natural-hand-wash a.btn").click()
        target = popup.value
        target.wait_for_load_state("domcontentloaded")
        check("Clicking Pre-book opens WhatsApp in a new tab", "whatsapp.com" in target.url or "wa.me" in target.url, target.url)
        target.close()

        # ---- head / SEO / accessibility basics
        seo = page.evaluate("""() => ({title: document.title, desc: document.querySelector('meta[name=description]').content,
            h1: document.querySelectorAll('h1').length, og: document.querySelector('meta[property="og:image"]').content,
            alts: [...document.images].every(i => i.hasAttribute('alt')), lang: document.documentElement.lang,
            icon: !!document.querySelector('link[rel=icon]'),
            heads: [...document.querySelectorAll('h1,h2,h3')].map(h => +h.tagName[1])})""")
        check("Title 30-70 and description 70-160 characters", 30 <= len(seo["title"]) <= 70 and 70 <= len(seo["desc"]) <= 160, (len(seo["title"]), len(seo["desc"])))
        check("One h1, no skipped heading levels", seo["h1"] == 1 and all(b - a <= 1 for a, b in zip(seo["heads"], seo["heads"][1:])))
        check("Alt text on every image, language and favicon set", seo["alts"] and seo["lang"] and seo["icon"])
        check("Sharing image loads", page.request.get(url.rstrip("/") + urlparse(seo["og"]).path).ok, seo["og"])
        for path in ("robots.txt", "sitemap.xml"):
            check(f"/{path} available", page.request.get(url + path).ok)
        check("Unknown page returns 404", page.request.get(url + "no-such-page").status == 404)

        # ---- countdown
        launch = datetime.fromisoformat(config.LAUNCH_AT)
        left = launch - datetime.now(timezone.utc)
        if left > timedelta(seconds=5):
            d, h, m, s = read_timer(page)
            shown = timedelta(days=d, hours=h, minutes=m, seconds=s)
            check("Countdown equals real time left to 4 Jan 2027 00:00 IST", abs(shown - (launch - datetime.now(timezone.utc))) < timedelta(seconds=3), (shown, left))
            page.wait_for_timeout(2100)
            d, h, m, s = read_timer(page)
            check("Countdown ticks every second", 1 <= (shown - timedelta(days=d, hours=h, minutes=m, seconds=s)).total_seconds() <= 3)
        fixed = launch - timedelta(days=2, hours=3, minutes=4, seconds=5)
        zones = {}
        for zone in ("Asia/Kolkata", "America/Los_Angeles", "Pacific/Auckland"):
            z = open_page((1280, 800), timezone_id=zone)
            z.clock.install(time=fixed - timedelta(minutes=1))
            z.clock.pause_at(fixed)
            z.goto(url)
            zones[zone] = read_timer(z)
            z.context.close()
        check("Same countdown in India, Los Angeles and Auckland", all(v == [2, 3, 4, 5] for v in zones.values()), zones)
        z = open_page((1280, 800))
        z.clock.install(time=launch - timedelta(minutes=1))
        z.clock.pause_at(launch - timedelta(seconds=3))
        z.goto(url)
        seen = [read_timer(z)[3]]
        for _ in range(6):
            z.clock.run_for(1000)
            seen.append(read_timer(z)[3])
        check("Countdown reaches zero, never negative, then We're Live!", min(seen) >= 0 and seen[:3] == [3, 2, 1]
              and z.locator(".count-label").all_inner_texts() == ["We're Live!"] * 2 and not z.locator(".hero dl").is_visible(), seen)
        z.evaluate("scrollTo(0,0)")
        z.screenshot(path=SHOTS / "after-launch.png")
        z.context.close()

        # ---- every screen size
        for name, size in SIZES.items():
            s = open_page(size, has_touch=size[0] < 1100)
            s.goto(url, wait_until="load")
            s.evaluate("document.fonts.ready")
            s.screenshot(path=SHOTS / f"{name}-first.png")
            height = s.evaluate("document.documentElement.scrollHeight")
            for y in range(0, height, 600):
                s.evaluate("y => scrollTo({top: y, behavior: 'instant'})", y)
                s.wait_for_timeout(60)
            try:  # give a slow host time to deliver every picture; missing ones are reported below
                s.wait_for_function("() => [...document.images].every(i => i.complete && i.naturalWidth)", timeout=15000)
            except Exception:
                pass
            info = s.evaluate("""() => {
              const w = document.documentElement.clientWidth;
              return {over: document.documentElement.scrollWidth - w,
                imgs: [...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.src),
                small: [...document.querySelectorAll('a.btn, .topics a, .float, .burger')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 44).length,
                tiny: [...document.querySelectorAll('p,li,dd,dt,a,span')].filter(e => e.offsetParent && parseFloat(getComputedStyle(e).fontSize) < 13).length,
                clip: [...document.querySelectorAll('h1,h2,h3,p,dd,a.btn')].filter(e => e.offsetParent && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline').map(e => e.textContent.trim().slice(0, 30))}}""")
            check(f"{name}: no sideways scroll, missing images, small targets or clipped text",
                  info["over"] <= 0 and not info["imgs"] and not info["small"] and not info["tiny"] and not info["clip"], info)
            if size[0] <= 1180:
                s.evaluate("scrollTo({top: 0, behavior: 'instant'})")
                menu = s.locator("#menu")

                def reaches(state):
                    try:
                        menu.wait_for(state=state, timeout=5000)
                        return True
                    except Exception:
                        return False

                s.locator(".burger").click()
                opened = reaches("visible")
                s.wait_for_function("() => getComputedStyle(document.getElementById('menu')).opacity === '1'")
                s.screenshot(path=SHOTS / f"{name}-menu.png")
                s.keyboard.press("Escape")
                closed = reaches("hidden")
                s.locator(".burger").click()
                s.locator("#menu a[href$='#products']").click()
                closed = reaches("hidden") and closed
                try:  # wait for smooth scrolling to arrive
                    s.wait_for_function("() => Math.abs(document.getElementById('products').getBoundingClientRect().top - 72) < 4", timeout=8000)
                except Exception:
                    pass
                top = s.evaluate("document.getElementById('products').getBoundingClientRect().top")
                check(f"{name}: menu opens, closes with Escape and navigates", opened and closed and abs(top - 72) < 4, top)
            s.evaluate("scrollTo({top: 0, behavior: 'instant'})")
            s.add_style_tag(content=".rise img{animation:none!important}.nav,.values-side{position:static!important}.float{display:none!important}")
            s.screenshot(path=SHOTS / f"{name}-full.png", full_page=True)
            s.context.close()

        n = open_page((390, 844), java_script_enabled=False)
        n.goto(url)
        check("Without JavaScript: launch date and WhatsApp links still work",
              "4 January 2027" in n.locator(".hero .count-label").inner_text() and n.locator("a[href*='wa.me']").count() == len(every))
        # a deliberate 404 request is not a page error; everything else is
        check("No console errors, warnings or failed requests", not errors, errors[:5])
        browser.close()

    print(f"\n{sum(results)} of {len(results)} checks passed in {BROWSER}")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
