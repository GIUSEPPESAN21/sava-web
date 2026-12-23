"""Seguridad, enlaces y límites de las demos públicas de locales (pago Bre-B, carta y cuenta compartida)."""
import base64
import hashlib
import json
import re
from pathlib import Path

import content

RAIZ = Path(__file__).resolve().parents[1]
DEMO_PAGES = [RAIZ / "static" / demo["slug"] for demo in content.LOCAL_DEMOS]
DOMINIOS_PERMITIDOS = {"www.instagram.com", "wa.me", "apps.apple.com", "play.google.com",
                       "www.facebook.com", "www.google.com", "sava-fidelizacion.streamlit.app"}


def test_registro_de_demos_no_las_presenta_como_clientes():
    names = {demo["name"] for demo in content.LOCAL_DEMOS}
    assert names.isdisjoint(client["name"] for client in content.CLIENTS)
    assert all(demo["url"].endswith("/" + demo["slug"]) for demo in content.LOCAL_DEMOS)


def test_paginas_tienen_csp_hashes_y_protecciones():
    for path in DEMO_PAGES:
        html = path.read_text(encoding="utf-8")
        policy = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html)
        assert policy, path.name
        scripts = re.findall(r"<script>(.*?)</script>", re.sub(r"<!--.*?-->", "", html, flags=re.S), re.S)
        expected = {"'sha256-%s'" % base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
                    for script in scripts}
        allowed = set(re.findall(r"'sha256-[A-Za-z0-9+/=]+'", policy.group(1)))
        assert expected == allowed and len(scripts) == 2, path.name
        assert "default-src 'none'" in policy.group(1)
        assert "window.top!==window.self" in html
        assert "html:not(.ok-top) body{display:none}" in html
        assert '<meta name="referrer" content="no-referrer">' in html
        assert '<meta name="robots" content="noindex,nofollow">' in html


def test_enlaces_externos_son_solo_los_conocidos():
    for path in DEMO_PAGES:
        html = path.read_text(encoding="utf-8")
        # La tarjeta de SAVA lleva íconos dentro de sus enlaces; se revisa aparte en test_seguridad_pagos.
        propio = re.sub(r"<!--tarjeta-sava-->.*?<!--fin-tarjeta-sava-->", "", html, flags=re.DOTALL)
        assert not re.search(r'<a [^>]*target="_blank"[^>]*>(?![^<]*</a>)', propio)
        for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', html):
            assert 'rel="noopener noreferrer"' in tag
        assert set(re.findall(r"https://([a-z0-9.-]+)", html)) <= DOMINIOS_PERMITIDOS
        assert not re.search(r'<script[^>]+src=', html)
        assert not re.search(r'<link[^>]+stylesheet', html)
        for unsafe in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write",
                       "eval(", "new Function", "location.search", "location.hash", "postMessage"):
            assert unsafe not in html, (path.name, unsafe)


def test_red_wings_tiene_carta_interactiva_de_ejemplo():
    for slug, name in (("demo-redwings.html", "Red Wings"),):
        html = (RAIZ / "static" / slug).read_text(encoding="utf-8")
        assert "carta de ejemplo, con precios de ejemplo" in html.lower(), name
        menu = re.search(r"var MENU=(\[.*?\]);\n", html, re.DOTALL)
        assert menu, name
        categorias = json.loads(menu.group(1))
        assert len(categorias) >= 3, name
        for categoria in categorias:
            for plato in categoria["items"]:
                assert isinstance(plato["p"], int) and plato["p"] > 0, (name, plato["n"])
        assert 'id="cartbar"' in html and 'id="pedido"' in html, name


def test_cafe_cero_y_cheese_house_dividen_la_cuenta_sin_carta():
    for slug in ("demo-cafe-cero.html", "demo-cheese-house.html"):
        html = (RAIZ / "static" / slug).read_text(encoding="utf-8")
        assert "var MENU=[];" in html, slug
        assert 'id="split"' in html and 'id="cartbar"' not in html, slug


def test_datos_de_pago_son_de_ejemplo_y_el_whatsapp_es_de_sava():
    """Ley 1581 y llave personal: una demo nunca lleva la llave ni el WhatsApp reales de un local."""
    for path in DEMO_PAGES:
        html = path.read_text(encoding="utf-8")
        assert 'data-llave="@LLAVE-DEMO"' in html, path.name
        assert 'data-whatsapp="573222074527"' in html, path.name
        assert "demo de sava software" in html.lower(), path.name


def test_cada_demo_tiene_su_logo_y_entra_en_el_registro():
    for demo in content.LOCAL_DEMOS:
        assert (RAIZ / "static" / demo["logo"]).exists(), demo["name"]
        html = (RAIZ / "static" / demo["slug"]).read_text(encoding="utf-8")
        assert f'src="{demo["logo"]}"' in html and demo["name"] in html


def test_los_pedidos_no_cobran_ni_envian_datos():
    for path in DEMO_PAGES:
        html = path.read_text(encoding="utf-8").lower()
        assert "no procesa pagos" in html
        assert "no se envía" in html
        assert 'method="post"' not in html
