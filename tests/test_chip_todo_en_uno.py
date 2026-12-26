"""Plantilla «todo en un solo toque» del chip NFC de la mesa (demo con un negocio inventado).

Carta, pago Bre-B, tarjeta de puntos, Wi-Fi por QR y buzón de sugerencias en una sola página.
"""
import importlib
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
tarjeta_sava = importlib.import_module("tarjeta_sava")
csp_para = importlib.import_module("actualizar_csp").csp_para

PAGINA = RAIZ / "static" / "chip-todo-en-uno-demo.html"
HTML = PAGINA.read_text(encoding="utf-8")
SIN_COMENTARIOS = re.sub(r"<!--.*?-->", "", HTML, flags=re.DOTALL)
DOMINIOS = {"wa.me", "www.instagram.com", "apps.apple.com", "play.google.com", "sava-fidelizacion.streamlit.app"}


def datos():
    m = re.search(r'<script type="application/json" id="negocio">(.*?)</script>', HTML, re.DOTALL)
    assert m, "falta el bloque de DATOS DEL NEGOCIO"
    return json.loads(m.group(1))


def codigo():
    return re.findall(r"<script>(.*?)</script>", SIN_COMENTARIOS, re.DOTALL)[1]


def test_existe_y_tiene_un_solo_bloque_de_datos():
    assert PAGINA.exists()
    assert HTML.count('id="negocio"') == 1
    assert "DATOS DEL NEGOCIO" in HTML and "--acento:" in HTML


def test_csp_al_dia_y_protecciones():
    m = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', HTML)
    assert m, "falta la CSP"
    assert m.group(1) == csp_para(HTML), "corre: python tools/actualizar_csp.py static/chip-todo-en-uno-demo.html"
    for regla in ("default-src 'none'", "connect-src 'none'", "form-action 'none'", "base-uri 'none'",
                  "require-trusted-types-for 'script'", "trusted-types 'none'"):
        assert regla in m.group(1), regla
    assert len(re.findall(r"'sha256-", m.group(1))) == len(re.findall(r"<script>", SIN_COMENTARIOS)) == 2
    assert "window.top!==window.self" in HTML and "html:not(.ok-top) body{display:none}" in HTML
    assert '<meta name="referrer" content="no-referrer">' in HTML
    assert '<meta name="robots" content="noindex,nofollow">' in HTML


def test_sin_scripts_externos_ni_codigo_peligroso():
    assert not re.search(r"<script[^>]+src=", HTML)
    assert not re.search(r"<link[^>]+stylesheet", HTML)
    assert "@import" not in HTML and "@font-face" not in HTML
    for x in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "new Function",
              "location.search", "location.hash", "postMessage", "fetch(", "XMLHttpRequest", "localStorage"):
        assert x not in HTML, x
    assert 'method="post"' not in HTML.lower()


def test_enlaces_externos_aislados_y_conocidos():
    for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', HTML):
        assert 'rel="noopener noreferrer"' in tag, tag
    assert set(re.findall(r"https://([a-z0-9.-]+)", HTML)) <= DOMINIOS


def test_las_cinco_secciones_y_la_barra():
    for sec in ("menu", "pagar", "puntos", "wifi", "sugerencias"):
        assert f'<section class="sec" id="{sec}"' in HTML, sec
        assert f'<a href="#{sec}" data-sec="{sec}" aria-label=' in HTML, sec
    barra = HTML.split('<nav class="barra"', 1)[1].split("</nav>", 1)[0]
    for texto in ("Menú", "Pagar", "Puntos", "Wi-Fi", "Sugerencias"):
        assert texto + "</a>" in barra, texto
    assert "min-height:54px" in HTML and "min-height:44px" in HTML


def test_carta_de_ejemplo():
    carta = datos()["carta"]
    assert len(carta) >= 3
    for cat in carta:
        assert cat["items"]
        for plato in cat["items"]:
            assert isinstance(plato["p"], int) and 0 < plato["p"] < 1_000_000, plato["n"]
    assert "Carta de ejemplo, con precios de ejemplo" in HTML
    assert r"replace(/\B(?=(\d{3})+(?!\d))/g,'.')" in codigo(), "precios como $12.000"


def test_datos_de_demo_no_reales():
    d = datos()
    assert d["nombre"] == "Café Demo SAVA"
    assert d["llave"] == "@LLAVE-DEMO" and "(demo)" in d["entidad"] and "(demo)" in d["titular"]
    assert d["whatsapp"] == "573222074527", "en las demos los mensajes llegan a SAVA, no a un local"
    assert "demo de sava software" in HTML.lower()
    assert "no procesa pagos" in HTML and "No se envía ningún dato a servidores" in HTML


def test_pago_bre_b_como_las_paginas_de_pago():
    for x in ('id="key"', 'id="cp"', 'id="valor"', 'id="tit2"', 'class="bk"', "data-pkg=", "data-ios=",
              "Copia la llave", "Abre tu banco", "Envía el comprobante", "revisa que el pago salga a nombre de"):
        assert x in HTML, x
    assert "navigator.clipboard" in codigo() and "intent://#Intent;package=" in codigo()


def test_tarjeta_de_puntos_lleva_a_fidelizacion():
    assert "Suma puntos con cada compra y canjéalos por premios." in HTML
    assert 'href="https://sava-fidelizacion.streamlit.app/?n=demo"' in HTML
    assert "'https://sava-fidelizacion.streamlit.app/?n='+D.puntos" in codigo()
    assert "/^[a-z0-9-]{1,40}$/.test(" in codigo(), "el enlace de puntos se valida antes de usarlo"
    assert datos()["puntos"] == "demo"


def test_wifi_por_qr_con_escape_zxing():
    js = codigo()
    assert "function wifiEsc(s){return String(s).replace(/([\\\\;,:\"])/g,'\\\\$1')}" in js
    assert "'WIFI:T:'+t+';S:'+wifiEsc(red)+';P:'+" in js and "+';;'" in js
    assert "function qrMatriz(" in js and "createElementNS" in js
    assert "Copiar clave del Wi-Fi" in HTML
    assert "a la vista de quien esté en la mesa" in js, "la clave del Wi-Fi se ve en la mesa a propósito"
    wifi = datos()["wifi"]
    assert wifi["red"] and wifi["clave"] and wifi["tipo"] == "WPA"


def test_sugerencias_salen_por_whatsapp_sin_guardarse():
    assert 'id="sug"' in HTML and 'id="sug-nom"' in HTML and 'maxlength="500"' in HTML
    assert "Tu sugerencia se envía por WhatsApp al negocio" in HTML
    assert "'https://wa.me/'+D.wa+'?text='+encodeURIComponent(texto)" in codigo()


def test_texto_dinamico_solo_con_textcontent():
    js = codigo()
    assert js.count("textContent") > 10
    assert "JSON.parse($('negocio').textContent)" in js
    assert "</" not in json.dumps(datos(), ensure_ascii=False)


def test_firma_de_sava_y_lemas_prohibidos():
    assert tarjeta_sava.con_tarjeta(HTML, *tarjeta_sava.PAGINAS[PAGINA.name]) == HTML, "corre: python tools/tarjeta_sava.py"
    assert HTML.count('class="sava-box"') == 1
    for prohibido in ("Software + IA para pymes", "IA para pymes", "Tu negocio, bajo control", "bajo control"):
        assert prohibido.lower() not in HTML.lower(), prohibido


def test_no_muestra_precios_de_sava():
    """Los únicos valores en pesos son los de la carta inventada; los productos de SAVA nunca llevan precio."""
    fuera_de_datos = re.sub(r'<script type="application/json" id="negocio">.*?</script>', "", SIN_COMENTARIOS, flags=re.DOTALL)
    assert not re.search(r"\$\s?\d[\d.]{2,}", fuera_de_datos), "hay un precio fuera de la carta"
    textos = json.dumps(datos()["carta"], ensure_ascii=False)
    for producto in ("SAVA", "Stock", "Basic", "Setup", "Care", "NFC", "Fidelización", "licencia"):
        assert producto.lower() not in textos.lower(), producto


def test_no_va_en_el_robot_de_paginas():
    """Es una demo de plantilla: no se agrega a la prueba diaria (tools/despertar_apps.py)."""
    assert PAGINA.name not in (RAIZ / "tools" / "despertar_apps.py").read_text(encoding="utf-8")
