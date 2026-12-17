"""Seguridad de TODAS las páginas de pago de clientes (static/pagar-*.html excepto la de SAVA), de las demos de locales
(static/demo-*.html) y de las webs de clientes con pedido y pago (static/humogrill.html)."""
import re
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
from actualizar_csp import csp_para  # noqa: E402

PAGINAS = sorted([*(RAIZ / "static").glob("pagar-*.html"), *(RAIZ / "static").glob("demo-*.html"),
                  RAIZ / "static" / "humogrill.html"])
DOMINIOS = {"wa.me", "www.instagram.com", "www.facebook.com", "www.google.com",
            "apps.apple.com", "play.google.com", "www.tiktok.com"}


@pytest.fixture(params=PAGINAS, ids=lambda p: p.name)
def html(request):
    return request.param.read_text(encoding="utf-8")


def test_hay_paginas_de_clientes():
    assert len(PAGINAS) >= 2


def test_csp_al_dia_con_el_codigo(html):
    m = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html)
    assert m, "falta la CSP"
    assert m.group(1) == csp_para(html), "corre: python tools/actualizar_csp.py <pagina>"


def test_anti_encuadre_y_sin_referer(html):
    assert "window.top!==window.self" in html
    assert "html:not(.ok-top) body{display:none}" in html
    assert '<meta name="referrer" content="no-referrer">' in html
    assert 'name="robots" content="noindex' in html


def test_enlaces_externos_aislados_y_conocidos(html):
    for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', html):
        assert 'rel="noopener noreferrer"' in tag, tag
    assert set(re.findall(r"https://([a-z0-9.-]+)", html)) <= DOMINIOS


def test_sin_codigo_peligroso(html):
    for x in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(",
              "new Function", "location.search", "location.hash", "postMessage"):
        assert x not in html, x
    assert not re.search(r"<script[^>]+src=", html)
    assert not re.search(r"<link[^>]+stylesheet", html)


def test_datos_de_pago_en_un_solo_lugar(html):
    for campo in ("data-llave", "data-entidad", "data-titular", "data-whatsapp"):
        assert len(re.findall(campo + r'="', html)) == 1, campo
    assert "revisa que el pago salga a nombre de" in html


def test_imagenes_locales_existen(html):
    for src in re.findall(r'<img[^>]+src="([^"]+)"', html):
        assert (RAIZ / "static" / src).exists(), src


def test_un_hash_por_cada_script_real(html):
    """Cuenta las etiquetas de script reales (fuera de comentarios) contra los hashes de la CSP."""
    sin_comentarios = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    reales = len(re.findall(r"<script\b", sin_comentarios))
    hashes = len(re.findall(r"'sha256-", html))
    assert reales == hashes == 2


def test_pagina_de_pago_de_sava_tambien_protegida():
    html = (RAIZ / "static" / "pagar.html").read_text(encoding="utf-8")
    m = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html)
    assert m and m.group(1) == csp_para(html), "corre: python tools/actualizar_csp.py static/pagar.html"
    assert "window.top!==window.self" in html
    assert '<meta name="referrer" content="no-referrer">' in html


def test_csp_bloquea_inyeccion_y_contenido_inseguro():
    for pagina in [*PAGINAS, RAIZ / "static" / "pagar.html"]:
        html = pagina.read_text(encoding="utf-8")
        for regla in ("require-trusted-types-for 'script'", "trusted-types 'none'", "upgrade-insecure-requests",
                      "form-action 'none'", "base-uri 'none'", "connect-src 'none'"):
            assert regla in html, (pagina.name, regla)


CLIENTES = [p for p in PAGINAS if p.name.startswith("pagar-") or p.name == "humogrill.html"]


@pytest.mark.parametrize("pagina", CLIENTES, ids=lambda p: p.name)
def test_credito_discreto_de_sava(pagina):
    """Cada página de cliente lleva abajo el logo, el nombre y el WhatsApp de SAVA, sin competir con la marca del local."""
    html = pagina.read_text(encoding="utf-8")
    assert html.count('class="sava"') == 1
    assert '<a class="sava" href="https://wa.me/573222074527" target="_blank" rel="noopener noreferrer"' in html
    assert 'src="sava-icono.png"' in html and "SAVA Software" in html and "322 207 4527" in html
    assert html.index('class="sava"') > html.index("data-llave="), "el crédito va abajo, después del pago"


@pytest.mark.parametrize("nombre", ["humogrill.html", "pagar-applecellpro.html", "pagar-bugaaccesorios.html",
                                    "pagar-forromotos.html", "pagar-nuwandaplay.html",
                                    "pagar-almacenadictos.html"])
def test_credito_de_sava_con_lema_e_instagram(nombre):
    html = (Path(__file__).resolve().parent.parent / "static" / nombre).read_text(encoding="utf-8")
    assert "SAVA lleva la tecnología a tu negocio para hacerlo crecer" in html
    assert '<a class="sava-ig" href="https://www.instagram.com/savasoftware" target="_blank"' in html
    assert "IA para pymes" not in html


@pytest.mark.parametrize("pagina", CLIENTES, ids=lambda p: p.name)
def test_credito_de_sava_con_el_diseno_nuevo(pagina):
    """Todos los portales de pago llevan la misma tarjeta de SAVA (17 dic 2026): logo grande y botones."""
    html = pagina.read_text(encoding="utf-8")
    assert html.count('<div class="sava-box">') == 1 and html.count(".sava-box{") == 1
    assert 'width="52" height="52"' in html and ">WhatsApp</a>" in html and ">Instagram</a>" in html
