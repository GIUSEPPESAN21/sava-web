"""Datos de la página de pagos de La Fábrica de tu Fragancia (cliente de SAVA)."""
import colorsys
import re
from pathlib import Path

HTML = (Path(__file__).resolve().parents[1] / "static" / "pagar-lafabricadetufragancia.html").read_text(encoding="utf-8")


def test_datos_de_pago_del_aviso_del_local():
    assert 'data-llave="0092208788"' in HTML  # los ceros del comienzo son parte de la llave
    assert 'data-entidad="Nequi"' in HTML
    assert 'data-titular="LA FABRICA DE TU FRAGANCIA JEAN LONDONO"' in HTML


def test_comprobantes_al_whatsapp_del_local():
    assert 'data-whatsapp="573117195774"' in HTML and HTML.count("wa.me/573117195774") == 1


def test_negro_blanco_y_dorado_con_el_logo_del_cliente():
    """Pedido de Joseph (29 dic 2026): el dorado predomina; ningún otro color y el logo de su Instagram."""
    propio = HTML.split("/*tarjeta-sava*/")[0] + HTML.split("/*fin-tarjeta-sava*/")[1].split("<!--tarjeta-sava-->")[0]
    dorados = 0
    for color in re.findall(r"#([0-9A-Fa-f]{6})\b", propio):
        r, g, b = (int(color[i:i + 2], 16) for i in (0, 2, 4))
        if max(r, g, b) - min(r, g, b) > 8:
            tono = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[0] * 360
            assert 36 <= tono <= 50, color
            dorados += 1
    assert dorados >= 20
    assert 'src="lafabricadetufragancia-logo.webp"' in HTML


def _luz(color):
    canales = (int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    r, g, b = (c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canales)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def test_los_titulos_dorados_se_leen_sobre_blanco():
    """Títulos grandes: contraste mínimo de 3 a 1 en todo el degradado."""
    degradado = re.search(r"--tit:linear-gradient\(([^;]+)\);", HTML).group(1)
    for color in re.findall(r"#[0-9A-F]{6}", degradado):
        assert 1.05 / (_luz(color) + 0.05) >= 3, color


def test_ocho_sellos_como_en_el_programa_de_puntos():
    """El cliente pidió 8 sellos (29 dic 2026); la muestra y el texto dicen lo mismo."""
    assert HTML.count("de muestra\"") == 8
    assert HTML.count('<button type="button" class="on" aria-label="Sello ') == 8  # los 8 con el logo desde el inicio
    assert "puestos=ss.length" in HTML
    assert "Completa 8 sellos" in HTML and "4 sellos" not in HTML


def test_el_movimiento_respeta_a_quien_lo_apaga():
    assert "prefers-reduced-motion:reduce" in HTML.split("<script>")[-1]


def test_lleva_a_sus_puntos_y_a_su_ficha():
    assert "https://sava-fidelizacion.streamlit.app/?n=la-fabrica-de-tu-fragancia" in HTML
    assert "instagram.com/lafabricadetufragancia/" in HTML and "destination_place_id=ChIJ" in HTML


def test_no_quedan_datos_de_otro_cliente():
    assert "aroma" not in HTML.lower() and "573177067265" not in HTML
