"""Datos de la página de pagos de Almacén Adictos (cliente de SAVA)."""
from pathlib import Path

HTML = (Path(__file__).resolve().parents[1] / "static" / "pagar-almacenadictos.html").read_text(encoding="utf-8")


def test_datos_de_pago_dados_por_el_cliente():
    assert 'data-llave="3183780124"' in HTML
    assert 'data-entidad="Nequi"' in HTML
    assert 'data-titular="José Gallego"' in HTML
    assert 'data-whatsapp="573183780124"' in HTML
    assert 'data-whatsapp2="573157636174"' in HTML


def test_dos_botones_para_comprobantes():
    assert 'id="wa"' in HTML and 'id="wa2"' in HTML
    assert "setWa('wa',D.wa);setWa('wa2',D.wa2);" in HTML


def test_datos_del_negocio():
    for dato in ("Cra. 13 # 8-75", "parqueadero del Éxito", "315 763 6174",
                 "Prendas para toda la familia", "Calidad al mejor precio"):
        assert dato in HTML, dato


def test_nequi_va_primero_porque_es_la_entidad_de_la_llave():
    assert HTML.index('data-pkg="com.nequi.MobileApp"') < HTML.index(">Bancolombia<")
    assert HTML.count('data-pkg="com.nequi.MobileApp"') == 1
