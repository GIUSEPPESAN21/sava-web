"""Seguridad, enlaces y límites de las demos públicas de locales."""
import base64
import hashlib
import re
from pathlib import Path

import content

RAIZ = Path(__file__).resolve().parents[1]
DEMO_PAGES = [RAIZ / "static" / demo["slug"] for demo in content.LOCAL_DEMOS]
DOMINIOS_PERMITIDOS = {"www.instagram.com", "wa.me"}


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


def test_enlaces_externos_son_solo_perfiles_de_instagram():
    for path in DEMO_PAGES:
        html = path.read_text(encoding="utf-8")
        assert not re.search(r'<a [^>]*target="_blank"[^>]*>(?![^<]*</a>)', html)
        for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', html):
            assert 'rel="noopener noreferrer"' in tag
        assert set(re.findall(r"https://([a-z0-9.-]+)", html)) <= DOMINIOS_PERMITIDOS
        assert not re.search(r'<script[^>]+src=', html)
        assert not re.search(r'<link[^>]+stylesheet', html)
        for unsafe in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write",
                       "eval(", "new Function", "location.search", "location.hash", "postMessage"):
            assert unsafe not in html, (path.name, unsafe)


def test_catalogos_de_red_wings_y_humo_solicitan_carta_sin_inventar():
    for slug, name in (("demo-redwings.html", "Red Wings"), ("demo-humo-grill.html", "Humo Grill")):
        html = (RAIZ / "static" / slug).read_text(encoding="utf-8")
        assert "carta actualizada" in html.lower(), name
        assert "no se muestran platos ni precios inventados" in html.lower(), name
        assert "prototipo" in html.lower() and "no se envía" in html.lower(), name
        assert not re.search(r"\$\s?\d|COP\s?\d", html), name


def test_los_pedidos_no_cobran_ni_envian_datos():
    for path in DEMO_PAGES:
        html = path.read_text(encoding="utf-8").lower()
        assert "no procesa pagos" in html
        assert "no se envía" in html
        assert 'method="post"' not in html
