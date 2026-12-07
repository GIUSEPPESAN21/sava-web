"""Datos de la página de pagos de Forro Motos (cliente de SAVA)."""
from pathlib import Path

HTML = (Path(__file__).resolve().parents[1] / "static" / "pagar-forromotos.html").read_text(encoding="utf-8")


def test_datos_de_pago_dados_por_el_cliente():
    assert 'data-llave="@MSP991"' in HTML
    assert 'data-entidad="Nu"' in HTML
    assert 'data-titular="María Camila Saldaña Palacios"' in HTML
    assert 'data-whatsapp="573163535884"' in HTML


def test_datos_del_negocio():
    for dato in ("Cra 8 # 10-31", "316 353 5884", "instagram.com/forro_motos_",
                 "tiktok.com/@tapizadosmoto", "facebook.com/share/183rqPDseC", "Tapizados de motocicleta"):
        assert dato in HTML, dato


def test_enlaces_sin_rastreo():
    for rastreo in ("bqrl=", "mibextid", "_t=", "_r=1"):
        assert rastreo not in HTML, rastreo


def test_nu_va_primero_porque_es_la_entidad_de_la_llave():
    assert HTML.index('data-pkg="com.nu.production"') < HTML.index(">Bancolombia<")


def test_logo_liviano():
    logo = Path(__file__).resolve().parents[1] / "static" / "forromotos-logo.webp"
    assert logo.stat().st_size < 120_000
