import logging
import os
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

from flask import Flask, Response, abort, render_template, send_file

# ── Logging básico ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Solo se anuncian direcciones configuradas, nunca el Host de la solicitud.
origin = (os.getenv("SITE_URL") or os.getenv("RENDER_EXTERNAL_URL") or "").strip().rstrip("/")
parsed = urlsplit(origin)
if origin and (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
               or parsed.path or parsed.query or parsed.fragment or any(c.isspace() for c in origin)):
    raise ValueError("SITE_URL debe ser un origen HTTPS sin ruta, consulta ni credenciales")
app.config["SITE_URL"] = origin


# ── Cabeceras de seguridad (OWASP A02:2025) ───────────────────────────────────────────────
@app.after_request
def add_security_headers(response):
    # Evita que la página sea embebida en un iframe (clickjacking)
    response.headers["X-Frame-Options"] = "DENY"

    # Impide que el navegador adivine el tipo de contenido (MIME sniffing)
    response.headers["X-Content-Type-Options"] = "nosniff"

    # Controla qué información de referencia se envía al navegar hacia afuera
    response.headers["Referrer-Policy"] = "no-referrer"

    # Deshabilita acceso a hardware sensible que este sitio no necesita
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"

    # El sitio no necesita formularios, marcos ni recursos ejecutables externos.
    response.headers["Content-Security-Policy"] = (
        "default-src 'none'; "
        "script-src 'self'; "
        "style-src 'self'; "
        "img-src 'self' https://image.thum.io; "
        "font-src 'self'; "
        "connect-src 'none'; "
        "frame-src 'none'; "
        "frame-ancestors 'none'; "
        "base-uri 'none'; "
        "form-action 'none'; "
        "object-src 'none'"
    )
    return response


@app.route("/")
def index():
    logger.info("Visita a la página principal")
    return render_template("index.html", site_url=app.config["SITE_URL"])


@app.route("/robots.txt")
def robots():
    site = app.config["SITE_URL"]
    rules = "User-agent: *\nAllow: /\n"
    if site:
        rules += f"Sitemap: {site}/sitemap.xml\n"
    return Response(rules, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    site = app.config["SITE_URL"]
    if not site:
        abort(404)
    return Response(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f'<url><loc>{escape(site)}/</loc></url></urlset>',
        mimetype="application/xml",
    )


@app.route("/descargar-cv")
def descargar_cv():
    ruta = os.path.join(app.root_path, "Luis_Escobedo_Analista_TI.pdf")
    logger.info("Descarga de CV solicitada")
    response = send_file(ruta, as_attachment=True, download_name="Luis_Escobedo_CV.pdf")
    response.headers["X-Robots-Tag"] = "noindex"
    return response


if __name__ == "__main__":
    # OWASP A05: debug siempre apagado salvo que se active explícitamente
    # Para desarrollo: FLASK_DEBUG=true python3 app.py
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug_mode)
