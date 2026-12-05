"""Página de pagos Bre-B de Apple CellPro (cliente de SAVA)."""
import re
from pathlib import Path

HTML = (Path(__file__).resolve().parents[1] / "static" / "pagar-applecellpro.html").read_text(encoding="utf-8")


def test_datos_de_pago_en_un_solo_bloque():
    for campo in ("data-llave", "data-entidad", "data-titular", "data-whatsapp"):
        assert len(re.findall(campo + r'="', HTML)) == 1, campo


def test_avisa_revisar_titular_y_no_copia_sin_llave():
    assert "revisa que el pago salga a nombre de" in HTML
    assert "Llave pendiente" in HTML and "b.disabled=true" in HTML


def test_no_indexada_y_sin_recursos_externos():
    assert 'name="robots" content="noindex' in HTML
    assert not re.search(r'<script[^>]+src=', HTML)
    assert not re.search(r'<link[^>]+stylesheet', HTML)


def test_seis_bancos_con_android_e_ios():
    bancos = re.findall(r'<a class="bk"[^>]*data-pkg="[^"]+"[^>]*data-ios="https://apps\.apple\.com/[^"]+"', HTML)
    assert len(bancos) == 6


def test_datos_de_la_tarjeta_y_logo_local():
    for dato in ("Carrera 14 # 10-93", "Buga", "319 469 0033", "instagram.com/applecellpro", "Garantía y seguridad"):
        assert dato in HTML, dato
    assert 'src="applecellpro-logo.jpg"' in HTML
    assert (Path(__file__).resolve().parents[1] / "static" / "applecellpro-logo.jpg").exists()


# ---------------------------------------------------------------- seguridad
import base64
import hashlib

DOMINIOS_PERMITIDOS = {
    "wa.me", "www.instagram.com", "www.google.com", "apps.apple.com", "play.google.com",
}


def _csp():
    m = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', HTML)
    assert m, "falta la política de seguridad (CSP)"
    return m.group(1)


def test_csp_estricta():
    csp = _csp()
    for regla in ("default-src 'none'", "base-uri 'none'", "form-action 'none'",
                  "object-src 'none'", "connect-src 'none'", "img-src 'self'"):
        assert regla in csp, regla
    assert "unsafe-eval" not in csp and "script-src 'unsafe-inline'" not in csp


def test_csp_cubre_exactamente_los_scripts_de_la_pagina():
    """Si alguien edita el código sin actualizar la CSP, esta prueba falla."""
    scripts = re.findall(r"<script>(.*?)</script>", HTML, re.S)
    esperados = {"'sha256-%s'" % base64.b64encode(hashlib.sha256(x.encode()).digest()).decode() for x in scripts}
    permitidos = set(re.findall(r"'sha256-[A-Za-z0-9+/=]+'", _csp()))
    assert esperados == permitidos


def test_no_se_puede_meter_dentro_de_otra_pagina():
    assert "window.top!==window.self" in HTML
    assert "html:not(.ok-top) body{display:none}" in HTML


def test_sin_referer_y_enlaces_externos_aislados():
    assert '<meta name="referrer" content="no-referrer">' in HTML
    for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', HTML):
        assert 'rel="noopener noreferrer"' in tag, tag


def test_solo_enlaza_a_dominios_conocidos():
    hosts = set(re.findall(r"https://([a-z0-9.-]+)", HTML))
    assert hosts <= DOMINIOS_PERMITIDOS, hosts - DOMINIOS_PERMITIDOS


def test_no_inserta_html_ni_lee_la_url():
    for peligroso in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write",
                      "eval(", "new Function", "location.search", "location.hash", "postMessage"):
        assert peligroso not in HTML, peligroso


def test_whatsapp_de_comprobantes_es_el_de_la_tarjeta():
    assert 'data-whatsapp="573194690033"' in HTML


def test_datos_reales_de_pago():
    assert 'data-llave="1115092735"' in HTML
    assert 'data-entidad="DaviPlata"' in HTML
    assert 'data-titular="Alejandro Salazar"' in HTML


def test_pestana_nequi_directo():
    assert 'data-nequi="3203062431"' in HTML
    assert 'data-nequi-titular="Alejandro Salazar"' in HTML
    assert 'role="tablist"' in HTML and 'id="p-nequi"' in HTML
    assert "A otro Nequi" in HTML


def test_daviplata_va_primero_en_bre_b():
    assert HTML.index(">DaviPlata</a>") < HTML.index(">Bancolombia</a>")
