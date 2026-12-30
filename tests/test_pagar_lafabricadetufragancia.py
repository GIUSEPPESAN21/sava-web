"""Datos de la página de pagos de La Fábrica de tu Fragancia (cliente de SAVA)."""
from pathlib import Path

HTML = (Path(__file__).resolve().parents[1] / "static" / "pagar-lafabricadetufragancia.html").read_text(encoding="utf-8")


def test_datos_de_pago_del_aviso_del_local():
    assert 'data-llave="0092208788"' in HTML  # los ceros del comienzo son parte de la llave
    assert 'data-entidad="Nequi"' in HTML
    assert 'data-titular="LA FABRICA DE TU FRAGANCIA JEAN LONDONO"' in HTML


def test_sin_whatsapp_no_manda_comprobantes_a_nadie():
    """Mientras el local no dé su número, el botón queda oculto y se muestra el pago en el mostrador."""
    assert 'data-whatsapp=""' in HTML and 'id="wa" hidden' in HTML
    assert "waB.hidden=!D.wa" in HTML
    assert "mostrador" in HTML


def test_lleva_a_sus_puntos_y_a_su_ficha():
    assert "https://sava-fidelizacion.streamlit.app/?n=la-fabrica-de-tu-fragancia" in HTML
    assert "instagram.com/lafabricadetufragancia/" in HTML and "destination_place_id=ChIJ" in HTML


def test_no_quedan_datos_de_otro_cliente():
    assert "aroma" not in HTML.lower() and "573177067265" not in HTML
