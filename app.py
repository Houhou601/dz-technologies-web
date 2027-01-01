
from flask import Flask, render_template, request, Response

app = Flask(__name__)

SITE_URL = "https://dz-technologies-web.onrender.com"


@app.route("/")
def home():
    language = request.args.get("lang", "fr")

    if language not in ("fr", "ar"):
        language = "fr"

    return render_template("index.html", language=language)


@app.route("/sitemap.xml")
def sitemap():
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>{SITE_URL}/</loc>
    </url>
</urlset>"""

    return Response(xml, mimetype="application/xml")


@app.route("/robots.txt")
def robots():
    content = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""
    return Response(content, mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
