"""Datos de la página de pagos de NuwandaPlay (cliente de SAVA)."""
from pathlib import Path

HTML = (Path(__file__).resolve().parents[1] / "static" / "pagar-nuwandaplay.html").read_text(encoding="utf-8")


def test_datos_de_pago_dados_por_el_cliente():
    assert 'data-llave="@3164435229"' in HTML
    assert 'data-entidad="Nequi"' in HTML
    assert 'data-titular="Ricardo Rojas"' in HTML
    assert 'data-whatsapp="573157040290"' in HTML


def test_datos_del_perfil():
    for dato in ("Cra 1 # 6-11", "Guadalajara de Buga", "instagram.com/nuwandaplay",
                 "Envíos a toda Colombia", "315 704 0290"):
        assert dato in HTML, dato


def test_nequi_va_primero():
    assert HTML.index('class="bk main"') < HTML.index(">Bancolombia</a>")
    assert 'data-pkg="com.nequi.MobileApp"' in HTML.split('class="bk main"')[1][:120]
