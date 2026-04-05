import logging
import os

from flask import Flask, render_template, send_file

# ── Logging básico ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)


# ── Security headers (OWASP A05) ───────────────────────────────────────────────
@app.after_request
def add_security_headers(response):
    # Evita que la página sea embebida en un iframe externo (clickjacking)
    response.headers["X-Frame-Options"] = "SAMEORIGIN"

    # Impide que el navegador adivine el tipo de contenido (MIME sniffing)
    response.headers["X-Content-Type-Options"] = "nosniff"

    # Controla qué información de referencia se envía al navegar hacia afuera
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

    # Deshabilita acceso a hardware sensible que este sitio no necesita
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"

    # Content Security Policy: define exactamente qué recursos puede cargar la página
    # - script-src 'self'          → solo JS propio (sin inline scripts)
    # - style-src 'self' 'unsafe-inline' → CSS propio + estilos dinámicos del JS
    # - img-src 'self' thum.io data: → imágenes propias + previews de proyectos
    # - connect-src 'none'         → sin peticiones XHR/fetch desde el cliente
    # - frame-src / object-src 'none' → sin iframes ni plugins
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self' 'unsafe-inline'; "
        "img-src 'self' https://image.thum.io data:; "
        "connect-src 'none'; "
        "frame-src 'none'; "
        "object-src 'none'"
    )
    return response


@app.route("/")
def index():
    logger.info("Visita a la página principal")
    return render_template("index.html")


@app.route("/descargar-cv")
def descargar_cv():
    ruta = os.path.join(app.root_path, "Luis_Escobedo_Analista_TI.pdf")
    logger.info("Descarga de CV solicitada")
    return send_file(ruta, as_attachment=True, download_name="Luis_Escobedo_CV.pdf")


if __name__ == "__main__":
    # OWASP A05: debug siempre apagado salvo que se active explícitamente
    # Para desarrollo: FLASK_DEBUG=true python3 app.py
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug_mode)
