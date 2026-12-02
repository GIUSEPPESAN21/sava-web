"""Pruebas automáticas de la página. Ejecutar con:  python -m pytest -q"""
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def run(lang="es"):
    at = AppTest.from_file(APP, default_timeout=30)
    at.query_params["lang"] = lang
    at.run()
    return at


def page(at):
    return "\n".join(m.value for m in at.markdown)


def test_carga_en_espanol_e_ingles():
    for lang in ("es", "en"):
        at = run(lang)
        assert not at.exception, at.exception
        assert len(at.text_input) == 0, "ya no hay formulario: el contacto es por WhatsApp e Instagram"


def test_sin_seccion_nosotros():
    html = page(run("es"))
    assert 'id="nosotros"' not in html
    assert "joseph.jpg" not in html and "CEO y fundador" not in html


def test_botones_directos_a_whatsapp_e_instagram():
    html = page(run("es"))
    assert 'id="contacto"' in html
    assert "https://wa.me/573222074527?text=" in html
    assert "diagn%C3%B3stico%20gratis" in html, "el mensaje de WhatsApp debe ir escrito"
    assert "https://ig.me/m/savasoftware" in html


def test_precios_en_pesos_colombianos():
    html = page(run("es"))
    for precio in ("$950.000", "$4.000.000", "$350.000", "$400.000", "$90.000", "$475.000",
                   "$40.000", "$60.000", "$1.490.000", "$890.000"):
        assert precio in html, precio
    assert "COP" in html
    en = page(run("en"))
    assert "$950,000" in en and "$4,000,000" in en


def test_oferta_principal_y_demo_interactiva():
    html = page(run("es"))
    assert 'id="oferta"' in html and 'class="of-card of-stock' in html and 'class="of-card of-nfc' in html
    assert html.index("of-stock") < html.index("of-nfc") < html.index('class="alts"'), "Stock y NFC primero; lo demás como opción alterna"
    assert 'id="demo"' in html and "data:video/mp4;base64," in html and html.count('data-seek=') == 4
    for viejo in ('id="planes"', 'id="cotizador"', 'id="productos"', 'class="valuebar"'):
        assert viejo not in html, viejo


def test_flow_en_pausa_y_nfc_con_instagram():
    html = page(run("es"))
    assert "SAVA Flow" not in html and 'data-k="flow"' not in html
    assert 'id="nfc"' in html and "https://www.instagram.com/savasoftware" in html
    assert "reseña" in html and "por 6 meses" in html, "NFC para redes y reseñas; SAVA Care por 6 meses"
