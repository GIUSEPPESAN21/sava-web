"""Modo suspensión de Humo & Grill: misma URL (chips NFC), solo se ve el aviso y nada se borra."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PAGINAS = ("humogrill.html", "humogrill-comandas.html")


def test_aviso_y_estilos_de_suspension_presentes():
    for nombre in PAGINAS:
        html = (RAIZ / "static" / nombre).read_text(encoding="utf-8")
        assert html.count('<div class="aviso-suspension" role="alert">') == 1, nombre
        assert "html.suspendida body>*:not(.aviso-suspension){display:none!important}" in html, nombre
        assert "Para REACTIVAR" in html, nombre


def test_las_dos_paginas_en_el_mismo_estado():
    """Se suspenden y se reactivan juntas."""
    estados = {('<html lang="es" class="suspendida">' in (RAIZ / "static" / n).read_text(encoding="utf-8"))
               for n in PAGINAS}
    assert len(estados) == 1
