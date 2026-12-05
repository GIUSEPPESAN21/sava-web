"""Datos de la página de pagos de Buga Accesorios (cliente de SAVA)."""
from pathlib import Path

HTML = (Path(__file__).resolve().parents[1] / "static" / "pagar-bugaaccesorios.html").read_text(encoding="utf-8")


def test_datos_de_pago_dados_por_el_cliente():
    assert 'data-llave="@josed811"' in HTML
    assert 'data-entidad="Bancolombia"' in HTML
    assert 'data-titular="JOS*** GUI******** DUQ**** PER****"' in HTML  # como lo muestra Bre-B
    assert 'data-whatsapp="573163428420"' in HTML


def test_datos_de_la_tarjeta():
    for dato in ("Calle 7 # 13-80", "602 357 5059", "instagram.com/bugaaccesorios",
                 "facebook.com/bugaccesorios", "TODO EN TECNOLOGÍA"):
        assert dato in HTML, dato


def test_bancolombia_va_primero():
    assert HTML.index("Mi Bancolombia") < HTML.index(">Nequi<")
