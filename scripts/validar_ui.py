"""Prueba funcional y capturas de evidencia del proyecto HU-04.
Requiere que la aplicación esté ejecutándose y el paquete playwright instalado.
"""
import os
import re
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

base = os.getenv("BASE_URL", "http://localhost:5080").rstrip("/")
out = Path(__file__).resolve().parents[1] / "docs" / "evidencias"
out.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    chromium = os.getenv("CHROMIUM_PATH")
    opciones = {"headless": True}
    if chromium:
        opciones["executable_path"] = chromium
    browser = p.chromium.launch(**opciones)
    context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    page = context.new_page()
    page.goto(f"{base}/MenuAdmin/Index")
    expect(page.locator("h1")).to_have_text("Administración del menú")
    expect(page.locator("tbody tr")).to_have_count(5)
    fila = page.locator('tr[data-product-id="1"]')
    expect(fila.locator(".status")).to_have_text("Activo")
    expect(page.locator('tr[data-product-id="4"] .status')).to_have_text("Inactivo")
    page.screenshot(path=str(out / "01_menu_admin_inicial.png"), full_page=True)
    print("OK - El administrador ve los cinco productos, incluidos los inactivos.")

    page.get_by_role("link", name="Ver menú estudiantil").click()
    expect(page.locator(".product-card")).to_have_count(4)
    expect(page.locator('.product-card[data-product-id="4"]')).to_have_count(0)
    page.get_by_role("link", name="Administrar menú").click()

    with page.expect_response(lambda r: "/MenuAdmin/CambiarEstado" in r.url and r.request.method == "POST") as post:
        page.get_by_role("button", name="Desactivar Café americano").click()
    assert post.value.status == 302, f"Se esperaba una redirección 302, se obtuvo {post.value.status}"
    expect(page.locator('tr[data-product-id="1"] .status')).to_have_text("Inactivo")
    expect(page.get_by_role("status")).to_contain_text("Café americano fue desactivado.")
    page.screenshot(path=str(out / "02_producto_desactivado.png"), full_page=True)
    print("OK - POST CambiarEstado modifica el estado y redirige al listado.")

    page.get_by_role("link", name="Ver menú estudiantil").click()
    expect(page.locator("h1")).to_have_text("Menú estudiantil")
    expect(page.locator(".product-card")).to_have_count(3)
    expect(page.locator('.product-card[data-product-id="1"]')).to_have_count(0)
    expect(page.locator('.product-card[data-product-id="4"]')).to_have_count(0)
    expect(page.locator(".product-card .status")).to_have_text(["Disponible"] * 3)
    page.screenshot(path=str(out / "03_menu_estudiantil_activos.png"), full_page=True)
    print("OK - El menú del estudiante excluye Café americano y Jugo de naranja.")

    page.get_by_role("link", name="Administrar menú").click()
    page.get_by_role("button", name="Activar Café americano").click()
    expect(page.locator('tr[data-product-id="1"] .status')).to_have_text("Activo")
    page.get_by_role("link", name="Ver menú estudiantil").click()
    expect(page.locator('.product-card[data-product-id="1"]')).to_have_count(1)
    print("OK - Activar devuelve el producto al menú del estudiante.")

    page.get_by_role("link", name="Administrar menú").click()
    token = page.locator('input[name="__RequestVerificationToken"]').first.get_attribute("value")
    assert token, "Falta el token antifalsificación."
    response = context.request.post(f"{base}/MenuAdmin/CambiarEstado",
                                    form={"id": "99999", "__RequestVerificationToken": token},
                                    max_redirects=0)
    assert response.status == 404, response.status
    response = context.request.post(f"{base}/MenuAdmin/CambiarEstado", form={"id": "1"}, max_redirects=0)
    assert response.status == 400, response.status
    response = context.request.get(f"{base}/MenuAdmin/CambiarEstado/1", max_redirects=0)
    assert response.status == 405, response.status
    print("OK - Identificador desconocido: 404; POST sin token: 400; GET de modificación: 405.")
    browser.close()

print("Todas las verificaciones pasaron. Capturas:", out)
