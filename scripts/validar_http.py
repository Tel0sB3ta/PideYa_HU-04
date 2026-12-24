"""Verifica HU-04 contra una aplicación ASP.NET Core en ejecución.
No requiere paquetes Python adicionales.
"""
import os
import re
from html import unescape
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.parse import urlencode, urljoin
from urllib.request import build_opener, Request, HTTPCookieProcessor, HTTPRedirectHandler
from urllib.error import HTTPError

BASE = os.getenv("BASE_URL", "http://localhost:5080").rstrip("/")

class SinRedireccion(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = build_opener(HTTPCookieProcessor(CookieJar()), SinRedireccion())

def request(path, data=None):
    url = urljoin(BASE + "/", path)
    payload = urlencode(data).encode() if data is not None else None
    req = Request(url, data=payload, method="POST" if payload is not None else "GET")
    try:
        with opener.open(req, timeout=10) as response:
            return response.status, response.headers, response.read().decode()
    except HTTPError as error:
        return error.code, error.headers, error.read().decode()

def token(html):
    match = re.search(r'name="__RequestVerificationToken"[^>]*value="([^"]+)"', html)
    assert match, "No existe un token antifalsificación en el formulario."
    return unescape(match.group(1))

def ids(html):
    return set(re.findall(r'data-product-id="(\d+)"', html))

def estado(html, prod_id, valor):
    match = re.search(r'<tr data-product-id="' + str(prod_id) + r'".*?</tr>', html, re.S)
    assert match and re.search(r'class="status [^"]+">.*?' + valor + r'</span>', match.group(), re.S), f"Estado incorrecto para producto {prod_id}."

def guardar_html(name, html):
    tmp = os.getenv("CAPTURE_HTML_DIR")
    if tmp:
        root = Path(tmp)
        root.mkdir(parents=True, exist_ok=True)
        # Respuesta HTML real recibida desde ASP.NET Core: se conserva sin modificar.
        (root / name).write_text(html, encoding="utf-8")

code, _, admin = request("/MenuAdmin/Index")
assert code == 200 and ids(admin) == {"1", "2", "3", "4", "5"}
estado(admin, 1, "Activo")
estado(admin, 4, "Inactivo")
guardar_html("01_menu_admin_inicial.html", admin)
print("OK - GET admin muestra cinco productos.")

code, _, menu = request("/Menu/Index")
assert code == 200 and ids(menu) == {"1", "2", "3", "5"}
print("OK - GET estudiante excluye productos inactivos.")

code, headers, _ = request("/MenuAdmin/CambiarEstado", {"id": 1, "__RequestVerificationToken": token(admin)})
assert code == 302 and "MenuAdmin" in headers["Location"]
code, _, admin = request(headers["Location"])
assert code == 200
estado(admin, 1, "Inactivo")
assert "fue desactivado" in admin
guardar_html("02_producto_desactivado.html", admin)
print("OK - POST desactiva producto y redirige.")

code, _, menu = request("/Menu/Index")
assert code == 200 and ids(menu) == {"2", "3", "5"}
guardar_html("03_menu_estudiantil_activos.html", menu)
print("OK - El estudiante solo ve los tres productos activos después del cambio.")

code, headers, _ = request("/MenuAdmin/CambiarEstado", {"id": 1, "__RequestVerificationToken": token(admin)})
assert code == 302
code, _, admin = request(headers["Location"])
estado(admin, 1, "Activo")
code, _, menu = request("/Menu/Index")
assert code == 200 and ids(menu) == {"1", "2", "3", "5"}
print("OK - POST reactiva y vuelve a mostrar el producto.")

code, _, _ = request("/MenuAdmin/CambiarEstado", {"id": 99999, "__RequestVerificationToken": token(admin)})
assert code == 404
code, _, _ = request("/MenuAdmin/CambiarEstado", {"id": 1})
assert code == 400
code, _, _ = request("/MenuAdmin/CambiarEstado/1")
assert code == 405
print("OK - ID desconocido: 404; POST sin token: 400; GET de modificación: 405.")
print("Todas las verificaciones HTTP pasaron.")
