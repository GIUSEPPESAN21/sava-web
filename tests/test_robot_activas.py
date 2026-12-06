"""El robot que mantiene activas las apps debe vigilar TODAS las páginas de pago."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ROBOT = (RAIZ / "tools" / "despertar_apps.py").read_text(encoding="utf-8")
FLUJO = (RAIZ / ".github" / "workflows" / "mantener-activas.yml").read_text(encoding="utf-8")


def test_cada_pagina_de_pago_esta_en_el_robot():
    for pagina in sorted((RAIZ / "static").glob("pagar*.html")):
        url = f"https://savasoftware.streamlit.app/~/+/app/static/{pagina.name}"
        assert url in ROBOT, f"agrega {url} a PAGINAS_DE_PAGO en tools/despertar_apps.py"


def test_vigila_las_dos_apps():
    assert '"https://olatata.streamlit.app/"' in ROBOT
    assert '"https://savasoftware.streamlit.app/"' in ROBOT


def test_corre_al_menos_cada_hora():
    """Streamlit duerme las apps a las 12 h; GitHub puede saltarse corridas, así que va cada hora."""
    m = re.search(r'cron: "(\d+) (\S+) \* \* \*"', FLUJO)
    assert m and m.group(2) == "*"
