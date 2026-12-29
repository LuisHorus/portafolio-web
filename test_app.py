import json
import re
import unittest
from xml.etree import ElementTree

from app import app


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.addCleanup(app.config.update, SITE_URL=app.config["SITE_URL"])
        app.config["SITE_URL"] = "https://portfolio.example"

    def test_public_metadata(self):
        page = self.client.get("/?campaign=test", headers={"Host": "invalid.example"})
        html = page.get_data(as_text=True)
        self.assertIn('rel="canonical" href="https://portfolio.example/"', html)
        self.assertNotIn("invalid.example", html)
        self.assertIn('property="og:image" content="https://portfolio.example/static/img/horus-social.png"', html)
        schema = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)[1])
        self.assertEqual(schema["mainEntity"]["@type"], "Person")
        self.assertIn("script-src 'self'", page.headers["Content-Security-Policy"])
        for name in ["horus.svg", "horus-social.png", "luis-escobedo.jpg"]:
            with self.client.get("/static/img/" + name) as image:
                self.assertEqual(image.status_code, 200)

    def test_sitemap(self):
        self.assertIn(b"Sitemap: https://portfolio.example/sitemap.xml", self.client.get("/robots.txt").data)
        root = ElementTree.fromstring(self.client.get("/sitemap.xml").data)
        self.assertEqual([e.text for e in root.findall(".//{*}loc")], ["https://portfolio.example/"])

    def test_local(self):
        app.config["SITE_URL"] = ""
        self.assertNotIn(b'rel="canonical"', self.client.get("/").data)
        self.assertNotIn(b"Sitemap:", self.client.get("/robots.txt").data)
        self.assertEqual(self.client.get("/sitemap.xml").status_code, 404)

    def test_cv(self):
        with self.client.get("/descargar-cv") as cv:
            self.assertEqual(cv.headers["X-Robots-Tag"], "noindex")
            self.assertTrue(cv.data.startswith(b"%PDF"))

    def test_headers_across_responses(self):
        for path, status in [("/", 200), ("/static/css/style.css", 200),
                             ("/descargar-cv", 200), ("/robots.txt", 200),
                             ("/sitemap.xml", 200), ("/no-existe", 404)]:
            with self.subTest(path=path), self.client.get(path) as response:
                self.assertEqual(response.status_code, status)
                headers = response.headers
                self.assertEqual(headers["X-Frame-Options"], "DENY")
                self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
                self.assertEqual(headers["Referrer-Policy"], "no-referrer")
                self.assertIn("camera=()", headers["Permissions-Policy"])
                policy = headers["Content-Security-Policy"].split("; ")
                for name in ("default-src", "base-uri", "frame-ancestors",
                             "form-action", "object-src", "connect-src", "frame-src"):
                    self.assertIn(f"{name} 'none'", policy)
                self.assertIn("style-src 'self'", policy)
                self.assertIn("script-src 'self'", policy)
                self.assertIn("img-src 'self' https://image.thum.io", policy)

    def test_page_resources(self):
        html = self.client.get("/").get_data(as_text=True)
        self.assertNotRegex(html, r'(?i)\s(?:style|on\w+)\s*=')
        for tag in re.findall(r"<script\b[^>]*>", html):
            self.assertTrue('type="application/ld+json"' in tag or 'src="/static/js/main.js"' in tag)
        for src in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', html):
            self.assertTrue(src.startswith(("/static/img/", "https://image.thum.io/")))
        for link in re.findall(r'<a\b[^>]*target="_blank"[^>]*>', html):
            self.assertIn('rel="noopener"', link)

    def test_read_only(self):
        for path in ("/", "/descargar-cv", "/robots.txt", "/sitemap.xml"):
            with self.subTest(path=path):
                self.assertEqual(self.client.post(path).status_code, 405)
