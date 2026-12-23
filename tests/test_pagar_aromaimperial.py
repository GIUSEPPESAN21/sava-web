"""Datos de la página de pagos de Aroma Imperial (cliente de SAVA)."""
from pathlib import Path

import content

STATIC = Path(__file__).resolve().parents[1] / "static"
HTML = (STATIC / "pagar-aromaimperial.html").read_text(encoding="utf-8")


def test_datos_de_pago_del_aviso_del_local():
    assert 'data-llave="0093391760"' in HTML  # los ceros del comienzo son parte de la llave
    assert 'data-entidad="Nequi"' in HTML
    assert 'data-titular="AROMA IMPERAIL JHONNIER CARVAJAL"' in HTML
    assert 'data-whatsapp="573177067265"' in HTML


def test_ya_no_es_demo():
    assert "demo" not in HTML.lower()
    assert "https://sava-fidelizacion.streamlit.app/?n=aroma-imperial" in HTML


def test_nequi_va_primero():
    assert 'data-pkg="com.nequi.MobileApp"' in HTML.split('class="bk main"')[1][:120]


def test_la_direccion_anterior_lleva_a_la_nueva():
    for vieja, nueva in content.REDIRECTS.items():
        assert (STATIC / nueva).is_file()
        assert f'content="0;url={nueva}"' in (STATIC / vieja).read_text(encoding="utf-8")


def test_redes_con_logo_y_sin_facebook():
    assert "facebook" not in HTML.lower()
    redes = HTML.split('class="soc"')[1].split("</div>")[0]
    assert redes.count("<svg") == redes.count('class="so ') == 3
    for enlace in ("instagram.com/aroma_imperial_/", "wa.me/573177067265", "google.com/maps/dir/"):
        assert enlace in redes
