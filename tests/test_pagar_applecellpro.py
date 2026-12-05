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
