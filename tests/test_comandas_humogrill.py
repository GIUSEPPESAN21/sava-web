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
PEDIDO_PAGADO = PEDIDO_PAGADO.replace("\nTotal: $ 83.000", "\nDomicilio: $ 4.000\nTotal: $ 87.000")

SOLO_PAGO = """Hola Humo & Grill, ya hice el pago por Bre-B.
Valor pagado: $ 54.000

Te envío el comprobante:"""


def firma(items, total):
    """Copia en Python de firma() de las dos páginas (FNV-1a de 32 bits en base 36)."""
    texto = ";".join(f"{q}x{n}({o})" for q, n, o in items) + f"={total}"
    h = 2166136261
    for ch in texto:
        h = ((h ^ ord(ch)) * 16777619) & 0xFFFFFFFF
    digitos, out = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ", ""
    while True:
        h, d = divmod(h, 36)
        out = digitos[d] + out
        if not h:
            return "HG-" + out


CODIGO_MESA = firma([(1, "Panceta", "Con monedas de plátano"), (2, "Blue Hell", ""), (1, "Coca-Cola 400 ml", "")], 97000)
CODIGO_PAGADO = firma([(1, "Picada x2", ""), (1, "Limonada de coco", "")], 87000)  # 83.000 + 4.000 de domicilio
PEDIDO_MESA = PEDIDO_MESA.replace("salsas aparte\n", f"salsas aparte\nCódigo de verificación: {CODIGO_MESA}\n")
PEDIDO_PAGADO = PEDIDO_PAGADO.replace("Nombre: Luis\n", f"Nombre: Luis\nCódigo de verificación: {CODIGO_PAGADO}\n")


def carta(html):
    m = re.search(r"var MENU=\[.*?\];\n", html, re.DOTALL)
    assert m, "falta la carta"
    return m.group(0)


# ---------- reglas de seguridad (las mismas de las páginas de pago) ----------

def test_carta_identica_a_la_de_la_web():
    assert carta(HTML) == carta(WEB), "copia la variable MENU de humogrill.html sin cambios"


def test_misma_firma_en_la_web_y_en_comandas():
    def funcion(html):
        m = re.search(r"function firma\(items,total\)\{.*?\}return 'HG-'.*?\}\n", html, re.DOTALL)
        assert m, "falta firma()"
        return m.group(0)
    assert funcion(HTML) == funcion(WEB)
    assert "L.push('Código de verificación: '+firma(cart,total()))" in WEB


def test_el_total_nunca_sale_del_mensaje():
    assert "return a+(it.carta!==null?it.carta:0)" in HTML
    assert "it.msg" not in HTML.replace("it={q:q,n:escrito,o:'',msg:msg,carta:null}", "")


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
    assert set(re.findall(r"https://([a-z0-9.-]+)", HTML)) <= {"wa.me", "www.instagram.com"}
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
    # Modo suspensión (pago pendiente): se quita el aviso para probar el programa que sigue intacto debajo.
    page.evaluate("document.documentElement.classList.remove('suspendida')")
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
    assert r["avisos"] == [] and r["estado"].startswith("✓ Pedido verificado")
    t = r["tickets"][0]
    for texto in ("MESA 5", "1 × Panceta", "Con monedas de plátano", "2 × Blue Hell", "$ 70.000",
                  "TOTAL$ 97.000", "PAGO: POR ACORDAR", "NOTA: sin cebolla / salsas aparte", "Cliente: Ana",
                  "✓ PEDIDO VERIFICADO", CODIGO_MESA):
        assert texto in t, texto
    assert pagina.errores == []


def test_pedido_pagado_a_domicilio(pagina):
    r = pegar(pagina, PEDIDO_PAGADO)
    t = r["tickets"][0]
    assert "DOMICILIO" in t and "Dirección: Cra 14 # 5-20, barrio El Carmen" in t
    assert "Domicilio$ 4.000" in t and "TOTAL$ 87.000" in t
    assert "PAGÓ CON BRE-B: VERIFICA EN BOLD QUE LLEGARON $ 87.000" in t
    assert "✓ PEDIDO VERIFICADO" in t and r["avisos"] == []


def test_domicilio_editado_o_quitado_no_cambia_el_total(pagina):
    sin_domicilio = PEDIDO_PAGADO.replace("Domicilio: $ 4.000\n", "").replace("Total: $ 87.000", "Total: $ 83.000")
    r = pegar(pagina, sin_domicilio)
    assert "TOTAL$ 87.000" in r["tickets"][0] and "⚠ REVISAR: MENSAJE EDITADO" in r["tickets"][0]
    r = pegar(pagina, PEDIDO_PAGADO.replace("Domicilio: $ 4.000", "Domicilio: $ 0"))
    assert any("El mensaje dice domicilio de $ 0. No se tiene en cuenta" in a for a in r["avisos"])
    assert "TOTAL$ 87.000" in r["tickets"][0]


def test_mesa_y_recoger_no_pagan_domicilio(pagina):
    t = pegar(pagina, PEDIDO_MESA)["tickets"][0]
    assert "Domicilio" not in t and "TOTAL$ 97.000" in t


def test_misma_tarifa_de_domicilio_en_las_dos_paginas():
    assert HTML.count("var DOMICILIO=4000;") == 1 and WEB.count("var DOMICILIO=4000;") == 1
    assert "function total(){return subtotal()+domicilio()}" in WEB
    assert "return entrega==='Domicilio'&&cart.length?DOMICILIO:0" in WEB
    assert "if(domicilio())L.push('Domicilio: '+cop(DOMICILIO));" in WEB


def test_web_suma_4000_al_elegir_domicilio(pagina):
    web = pagina.context.browser.new_page()
    web.goto((RAIZ / "static" / "humogrill.html").as_uri())
    web.evaluate("document.documentElement.classList.remove('suspendida')")
    web.evaluate("document.querySelector('[aria-label=\"Agregar Blue Hell al pedido\"]').click()")

    def ver(entrega):
        web.evaluate("(n)=>[...document.querySelectorAll('#seg-ent .sg')].find(b=>b.textContent===n).click()", entrega)
        return web.evaluate("[document.getElementById('tot').textContent, document.getElementById('cb-p').textContent,"
                            " document.getElementById('amt').textContent, document.getElementById('feebox').hidden]")

    assert ver("Domicilio") == ["$ 39.000", "$ 39.000", "$ 39.000", False]
    assert ver("Mesa") == ["$ 35.000", "$ 35.000", "$ 35.000", True]
    assert ver("Recoger en el local") == ["$ 35.000", "$ 35.000", "$ 35.000", True]
    web.close()


def test_aviso_de_pago_sin_pedido(pagina):
    r = pegar(pagina, SOLO_PAGO)
    assert len(r["tickets"]) == 1 and "AVISO DE PAGO" in r["tickets"][0] and "$ 54.000" in r["tickets"][0]


def test_precio_cambiado_en_el_chat_se_avisa_y_manda_la_carta(pagina):
    trampa = PEDIDO_MESA.replace("Blue Hell — $ 70.000", "Blue Hell — $ 50.000").replace("$ 97.000", "$ 77.000")
    r = pegar(pagina, trampa)
    assert any("Blue Hell decía $ 50.000. No se tiene en cuenta: según la carta vale $ 70.000" in a
               for a in r["avisos"])
    assert any("no coincide con la carta. Se cobra $ 97.000" in a for a in r["avisos"])
    t = r["tickets"][0]
    assert "TOTAL$ 97.000" in t and "$ 50.000" not in t.split("OJO:")[0] and "⚠ REVISAR: MENSAJE EDITADO" in t


def test_cantidad_cambiada_con_precio_ajustado_no_pasa_la_verificacion(pagina):
    """Si alguien cambia cantidad, precio y total para que cuadren, el código delata la edición."""
    trampa = PEDIDO_MESA.replace("• 2 × Blue Hell — $ 70.000", "• 1 × Blue Hell — $ 35.000")
    trampa = trampa.replace("Total: $ 97.000", "Total: $ 62.000")
    r = pegar(pagina, trampa)
    assert any("código de verificación no coincide" in a for a in r["avisos"])
    assert "⚠ REVISAR: MENSAJE EDITADO" in r["tickets"][0] and "TOTAL$ 62.000" in r["tickets"][0]


def test_mensaje_sin_codigo_pide_revisar(pagina):
    r = pegar(pagina, PEDIDO_MESA.replace(f"Código de verificación: {CODIGO_MESA}\n", ""))
    assert any("no trae código de verificación" in a for a in r["avisos"])
    assert "TOTAL$ 97.000" in r["tickets"][0]


def test_plato_que_no_esta_en_la_carta(pagina):
    r = pegar(pagina, PEDIDO_MESA.replace("Coca-Cola 400 ml", "Pizza hawaiana"))
    assert any("«Pizza hawaiana» no está en la carta: NO tiene precio" in a for a in r["avisos"])
    t = r["tickets"][0]
    assert "SIN PRECIO" in t and "TOTAL$ 92.000" in t, "lo que no está en la carta no suma"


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


def test_en_suspension_solo_se_ve_el_aviso(pagina):
    for nombre in ("humogrill.html", "humogrill-comandas.html"):
        vista = pagina.context.browser.new_page()
        vista.goto((RAIZ / "static" / nombre).as_uri())
        if vista.evaluate("document.documentElement.classList.contains('suspendida')"):
            texto = vista.evaluate("document.body.innerText")
            assert "suspendid" in texto or "fuera de servicio" in texto, nombre
            assert "Bre-B" not in texto and "Imprimir" not in texto, nombre
        vista.close()
