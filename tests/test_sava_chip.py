"""Página del chip «todo en un solo toque» de SAVA Software (la propia de la empresa)."""
import importlib
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
tarjeta_sava = importlib.import_module("tarjeta_sava")
csp_para = importlib.import_module("actualizar_csp").csp_para

PAGINA = RAIZ / "static" / "sava-chip.html"
PLANTILLA = RAIZ / "static" / "chip-todo-en-uno-demo.html"
HTML = PAGINA.read_text(encoding="utf-8")
SIN_COMENTARIOS = re.sub(r"<!--.*?-->", "", HTML, flags=re.DOTALL)
DOMINIOS = {"wa.me", "www.instagram.com", "apps.apple.com", "play.google.com", "sava-fidelizacion.streamlit.app"}


def datos():
    m = re.search(r'<script type="application/json" id="negocio">(.*?)</script>', HTML, re.DOTALL)
    return json.loads(m.group(1))


def scripts(html):
    return re.findall(r"<script>(.*?)</script>", re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL), re.DOTALL)


def test_mismo_codigo_que_la_plantilla_y_csp_al_dia():
    assert scripts(HTML) == scripts(PLANTILLA.read_text(encoding="utf-8"))
    m = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', HTML)
    assert m and m.group(1) == csp_para(HTML)
    assert not re.search(r"<script[^>]+src=", HTML)
    assert set(re.findall(r"https://([a-z0-9.-]+)", HTML)) <= DOMINIOS


def test_datos_reales_de_sava():
    d = datos()
    pagar = (RAIZ / "static" / "pagar.html").read_text(encoding="utf-8")
    assert f'id="k">{d["llave"]}<' in pagar, "la llave debe ser la misma de la página de pago de SAVA"
    assert d["titular"] in pagar
    assert d["whatsapp"] == "573222074527"
    assert d["puntos"] == "sava-puntos"
    assert d["frase"] == "En SAVA llevamos la tecnología a tu negocio para hacerlo crecer"
    assert "</" not in json.dumps(d, ensure_ascii=False)


def test_servicios_sin_precios():
    for cat in datos()["carta"]:
        for item in cat["items"]:
            assert item["p"] == 0, item["n"]
    sin_datos = re.sub(r'<script type="application/json" id="negocio">.*?</script>', "", SIN_COMENTARIOS, flags=re.DOTALL)
    assert not re.search(r"\$\s?\d[\d.]{2,}", sin_datos)


def test_todo_en_una_pantalla():
    for sec in ("menu", "pagar", "puntos", "wifi", "sugerencias"):
        assert f'<section class="sec" id="{sec}"' in HTML, sec
    assert "Servicios</a>" in HTML and "Lo que hacemos</h2>" in HTML
    assert "Wi-Fi gratis (ejemplo)" in HTML, "el Wi-Fi de esta página es de demostración"


def test_firma_y_lemas():
    assert tarjeta_sava.con_tarjeta(HTML, *tarjeta_sava.PAGINAS[PAGINA.name]) == HTML
    for prohibido in ("Software + IA para pymes", "bajo control"):
        assert prohibido.lower() not in HTML.lower()


def test_en_la_prueba_diaria():
    assert PAGINA.name in (RAIZ / "tools" / "despertar_apps.py").read_text(encoding="utf-8")
