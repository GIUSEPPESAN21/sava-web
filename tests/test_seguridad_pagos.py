"""Seguridad de TODAS las páginas de pago de clientes (static/pagar-*.html excepto la de SAVA) y de las
webs de clientes con pedido y pago (static/humogrill.html)."""
import re
import sys
from pathlib import Path

import pytest

import content

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
import tarjeta_sava  # noqa: E402
from actualizar_csp import csp_para  # noqa: E402

PAGINAS = sorted(p for p in [*(RAIZ / "static").glob("pagar-*.html"), RAIZ / "static" / "humogrill.html"])
DOMINIOS = {"wa.me", "www.instagram.com", "www.facebook.com", "www.google.com",
            "apps.apple.com", "play.google.com", "www.tiktok.com", "search.google.com",
            "sava-fidelizacion.streamlit.app"}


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


@pytest.mark.parametrize("pagina", PAGINAS, ids=lambda p: p.name)
def test_datos_de_pago_en_un_solo_lugar(pagina):
    html = pagina.read_text(encoding="utf-8")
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


@pytest.mark.parametrize("nombre", sorted(tarjeta_sava.PAGINAS))
def test_tarjeta_de_sava_igual_en_todas_las_paginas(nombre):
    """Un solo diseño (tools/tarjeta_sava.py): logo, nombre, lema, WhatsApp e Instagram, con el color del negocio."""
    html = (RAIZ / "static" / nombre).read_text(encoding="utf-8")
    assert tarjeta_sava.con_tarjeta(html, *tarjeta_sava.PAGINAS[nombre]) == html, "corre: python tools/tarjeta_sava.py"
    assert html.count('class="sava-box"') == html.count('class="sava"') == html.count('class="sava-ig"') == 1
    assert '<a class="sava" href="https://wa.me/573222074527' in html and html.count("Da clic aquí</span></a>") == 2
    assert 'href="https://www.instagram.com/savasoftware" target="_blank"' in html
    assert "SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer" in html and "IA para pymes" not in html
    assert (RAIZ / "static" / "sava-logo-tarjeta.png").exists()


def _luz(color):
    canales = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canales]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contraste(a, b):
    claro, oscuro = sorted((_luz(a), _luz(b)), reverse=True)
    return (claro + 0.05) / (oscuro + 0.05)


@pytest.mark.parametrize("nombre", sorted(tarjeta_sava.PAGINAS))
def test_tarjeta_de_sava_con_los_colores_de_la_pagina_y_legible(nombre):
    """Pedido de Joseph (1-ene-2027): la tarjeta se integra a la página. Todo texto se lee (4,5 a 1)."""
    tono = tarjeta_sava.PAGINAS[nombre][0]
    for letra in (tono.tinta, tono.gris, tono.acento):
        assert _contraste(letra, tono.fondo) >= 4.5, (nombre, letra)
    assert _contraste(tono.letra_boton, tono.boton) >= 4.5, nombre
    estilo = tarjeta_sava.css(tono)
    assert "#25D366" not in estilo and "#6D28D9" not in estilo
    assert ("brightness(0)" in estilo) is not tarjeta_sava.es_oscuro(tono.fondo)  # logo negro en claro, blanco en oscuro


def test_ninguna_pagina_se_queda_sin_tarjeta():
    assert set(tarjeta_sava.PAGINAS) == {p.name for p in (RAIZ / "static").glob("*.html")} - set(content.REDIRECTS)


@pytest.mark.parametrize("pagina", PAGINAS, ids=lambda p: p.name)
def test_la_tarjeta_va_despues_del_pago(pagina):
    html = pagina.read_text(encoding="utf-8")
    assert html.index('class="sava-box"') > html.index("data-llave="), "el crédito va abajo, después del pago"
    assert '<a class="sava" href="https://wa.me/573222074527" target="_blank" rel="noopener noreferrer"' in html


@pytest.mark.parametrize("ruta", [*PAGINAS, RAIZ / "static" / "pagar.html"], ids=lambda p: p.name)
def test_misma_frase_de_bre_b_y_aviso_para_iphone(ruta):
    """Auditoría del 1-ene-2027: una sola frase en todas, y en iPhone se explica que primero abre la App Store."""
    html = ruta.read_text(encoding="utf-8")
    assert "<b>enviar con llave</b>" in html and "pagar con llave" not in html
    assert "toca «Abrir»" in html and "ios?1800:" in html
