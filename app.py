"""Zyptol Home - pre-launch brand website (Flask)."""
import json
from pathlib import Path
from urllib.parse import quote

from flask import Flask, Response, render_template, request, url_for

import config
import content

BASE = Path(__file__).resolve().parent


def whatsapp_link(message: str) -> str:
    """Return a WhatsApp click-to-chat link with a safely encoded, pre-filled message."""
    return f"https://wa.me/{config.WHATSAPP_NUMBER}?text={quote(message, safe='')}"


def whatsapp_links() -> dict:
    """Build every WhatsApp link on the site from the one configured number."""
    links = {k: whatsapp_link(content.MESSAGES[k]) for k in ("prebook", "general", "business", "partnership")}
    links["range"] = whatsapp_link(
        content.MESSAGES["range"].format(names=", ".join(p["name"] for p in content.PRODUCTS))
    )
    links["products"] = {
        p["slug"]: whatsapp_link(content.MESSAGES["product"].format(name=p["name"])) for p in content.PRODUCTS
    }
    return links


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 30
    app.jinja_env.trim_blocks = app.jinja_env.lstrip_blocks = True
    images = json.loads((BASE / "static/images/manifest.json").read_text(encoding="utf-8"))

    def asset(path: str) -> str:
        """Static URL with a version stamp, so browsers fetch a file again after it changes."""
        return url_for("static", filename=path, v=int((BASE / "static" / path).stat().st_mtime))

    def site_url() -> str:
        return config.SITE_URL or request.url_root.rstrip("/")

    @app.context_processor
    def shared():
        return {"cfg": config, "content": content, "wa": whatsapp_links(), "images": images,
                "asset": asset, "site_url": site_url()}

    @app.get("/")
    def home():
        return render_template("index.html")

    @app.get("/robots.txt")
    def robots():
        return Response(f"User-agent: *\nAllow: /\nSitemap: {site_url()}/sitemap.xml\n", mimetype="text/plain")

    @app.get("/sitemap.xml")
    def sitemap():
        xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
               f"<url><loc>{site_url()}/</loc></url></urlset>\n")
        return Response(xml, mimetype="application/xml")

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("404.html"), 404

    @app.after_request
    def security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        return response

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=False, port=5000)
