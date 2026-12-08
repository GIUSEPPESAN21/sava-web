"""Comandas de Humo & Grill: pegar el pedido de WhatsApp e imprimirlo en la tiquetera de 80 mm.

Uso interno del local (static/humogrill-comandas.html). Las pruebas de navegador usan Playwright
y se saltan si no hay Chromium disponible.
"""
import re
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
PAGINA = RAIZ / "static" / "humogrill-comandas.html"
HTML = PAGINA.read_text(encoding="utf-8")
WEB = (RAIZ / "static" / "humogrill.html").read_text(encoding="utf-8")
sys.path.insert(0, str(RAIZ / "tools"))
from actualizar_csp import csp_para

PEDIDO_MESA = """Hola Humo & Grill, quiero hacer este pedido:

• 1 × Panceta (Con monedas de plátano) — $ 22.000
• 2 × Blue Hell — $ 70.000
• 1 × Coca-Cola 400 ml — $ 5.000

Total: $ 97.000
Entrega: En la mesa
Mesa: 5
Nombre: Ana
Nota: sin cebolla
salsas aparte

¿Cómo les pago?"""

PEDIDO_PAGADO = """Hola Humo & Grill, ya hice el pago por Bre-B.

Mi pedido:
• 1 × Picada x2 — $ 68.000
• 1 × Limonada de coco — $ 15.000

Total: $ 83.000
Entrega: Domicilio
Dirección: Cra 14 # 5-20, barrio El Carmen
Nombre: Luis

Te envío el comprobante:"""

SOLO_PAGO = """Hola Humo & Grill, ya hice el pago por Bre-B.
Valor pagado: $ 54.000

Te envío el comprobante:"""


def carta(html):
    m = re.search(r"var MENU=\[.*?\];\n", html, re.DOTALL)
    assert m, "falta la carta"
    return m.group(0)


# ---------- reglas de seguridad (las mismas de las páginas de pago) ----------

def test_carta_identica_a_la_de_la_web():
    assert carta(HTML) == carta(WEB), "copia la variable MENU de humogrill.html sin cambios"


def test_csp_al_dia_y_protecciones():
    m = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', HTML)
    assert m and m.group(1) == csp_para(HTML), "corre: python tools/actualizar_csp.py static/humogrill-comandas.html"
    for regla in ("require-trusted-types-for 'script'", "trusted-types 'none'", "connect-src 'none'",
                  "form-action 'none'", "base-uri 'none'"):
        assert regla in HTML, regla
    assert "window.top!==window.self" in HTML and "html:not(.ok-top) body{display:none}" in HTML
    assert '<meta name="referrer" content="no-referrer">' in HTML
    assert 'name="robots" content="noindex' in HTML
    sin_comentarios = re.sub(r"<!--.*?-->", "", HTML, flags=re.DOTALL)
    assert len(re.findall(r"<script\b", sin_comentarios)) == 2


def test_sin_codigo_peligroso_ni_envios():
    for x in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "new Function",
              "location.search", "location.hash", "postMessage", "fetch(", "XMLHttpRequest", "sendBeacon"):
        assert x not in HTML, x
    assert not re.search(r"<script[^>]+src=", HTML)
    assert set(re.findall(r"https://([a-z0-9.-]+)", HTML)) <= {"wa.me"}
    for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', HTML):
        assert 'rel="noopener noreferrer"' in tag, tag


def test_ticket_de_80_mm_y_hora_de_bogota():
    assert "@page{margin:0}" in HTML
    assert ".tk{width:302px" in HTML  # 80 mm de papel, 72 mm útiles en pantalla
    assert HTML.count("timeZone:'America/Bogota'") == 3
    assert "window.print()" in HTML


def test_no_guarda_datos_del_cliente():
    """En el navegador solo se guarda el contador del día y los ajustes, nunca el texto del pedido."""
    claves = set(re.findall(r"guardarLS\('([^']+)'", HTML))
    assert claves == {"humogrill.comandas.contador", "humogrill.comandas.ajustes"}
    assert "sessionStorage" not in HTML and "indexedDB" not in HTML


# ---------- prueba en navegador ----------

def abrir(pw, opciones):
    try:
        return pw.chromium.launch(**opciones)
    except Exception as e:  # noqa: BLE001 - sin Chromium en este equipo
        print("Chromium no abrió con", opciones, type(e).__name__)
        return None


@pytest.fixture(scope="module")
def pagina():
    sync_api = pytest.importorskip("playwright.sync_api")
    pw = sync_api.sync_playwright().start()
    navegador = None
    for opciones in ({}, {"executable_path": "/opt/pw-browsers/chromium"}):
        if navegador is None:
            navegador = abrir(pw, opciones)
    if navegador is None:
        pw.stop()
        pytest.skip("Chromium no disponible")
    page = navegador.new_page()
    errores = []
    page.on("pageerror", lambda e: errores.append(str(e)))
    page.add_init_script("window.__impresiones=0;window.print=function(){window.__impresiones++};")
    page.goto(PAGINA.as_uri())
    page.errores = errores
    yield page
    navegador.close()
    pw.stop()


def pegar(page, texto):
    page.evaluate("(t)=>{var a=document.getElementById('msg');a.value=t;a.dispatchEvent(new Event('input'))}", texto)
    return page.evaluate("""() => ({
        estado: document.getElementById('status').textContent,
        avisos: [...document.querySelectorAll('#avisos li')].map(x => x.textContent),
        tickets: [...document.querySelectorAll('#print .tk')].map(x => x.textContent)})""")


def test_pedido_a_la_mesa(pagina):
    r = pegar(pagina, "[6:34 p. m., 8/12/2026] Ana: " + PEDIDO_MESA)
    assert r["avisos"] == []
    t = r["tickets"][0]
    for texto in ("MESA 5", "1 × Panceta", "Con monedas de plátano", "2 × Blue Hell", "$ 70.000",
                  "TOTAL$ 97.000", "PAGO: POR ACORDAR", "NOTA: sin cebolla / salsas aparte", "Cliente: Ana"):
        assert texto in t, texto
    assert pagina.errores == []


def test_pedido_pagado_a_domicilio(pagina):
    r = pegar(pagina, PEDIDO_PAGADO)
    t = r["tickets"][0]
    assert "DOMICILIO" in t and "Dirección: Cra 14 # 5-20, barrio El Carmen" in t
    assert "TOTAL$ 83.000" in t and "PAGADO CON BRE-B · VERIFICAR COMPROBANTE" in t


def test_aviso_de_pago_sin_pedido(pagina):
    r = pegar(pagina, SOLO_PAGO)
    assert len(r["tickets"]) == 1 and "AVISO DE PAGO" in r["tickets"][0] and "$ 54.000" in r["tickets"][0]


def test_precio_cambiado_en_el_chat_se_avisa_y_manda_la_carta(pagina):
    trampa = PEDIDO_MESA.replace("Blue Hell — $ 70.000", "Blue Hell — $ 50.000").replace("$ 97.000", "$ 77.000")
    r = pegar(pagina, trampa)
    assert any("Blue Hell decía $ 50.000, la carta dice $ 70.000" in a for a in r["avisos"])
    assert any("no coincide con la carta ($ 97.000)" in a for a in r["avisos"])
    assert "TOTAL$ 97.000" in r["tickets"][0]


def test_plato_que_no_esta_en_la_carta(pagina):
    r = pegar(pagina, PEDIDO_MESA.replace("Coca-Cola 400 ml", "Pizza hawaiana"))
    assert any("«Pizza hawaiana» no está en la carta" in a for a in r["avisos"])


def test_numero_de_comanda_copias_y_reimpresion(pagina):
    pagina.evaluate("localStorage.clear()")
    pagina.check("#c2")
    pegar(pagina, PEDIDO_MESA)
    pagina.click("#imprimir")
    pagina.wait_for_timeout(150)
    tickets = pagina.evaluate("[...document.querySelectorAll('#print .tk')].map(x => x.textContent)")
    assert len(tickets) == 2 and "Comanda #001" in tickets[0] and "COCINA" in tickets[1]
    assert "$" not in tickets[1], "la copia de cocina va sin precios"
    assert pagina.evaluate("window.__impresiones") == 1
    r = pegar(pagina, PEDIDO_MESA)
    assert "ya se imprimió como comanda #001" in r["estado"] and "REIMPRESIÓN" in r["tickets"][0]
    assert pagina.is_visible("#otro")
    pagina.click("#otro")
    pagina.wait_for_timeout(150)
    assert "Comanda #002" in pagina.evaluate("document.querySelector('#print .tk').textContent")
    pagina.check("#c1")


def test_texto_sin_pedido_no_se_imprime(pagina):
    r = pegar(pagina, "hola")
    assert r["tickets"] == [] and pagina.is_disabled("#imprimir")
