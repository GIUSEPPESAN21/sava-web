"""Portal de pago de SAVA (static/pagar.html), rediseño del 18 dic 2026: solo la llave de la empresa y la marca de SAVA."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
HTML = (RAIZ / "static" / "pagar.html").read_text(encoding="utf-8")
LLAVE_SAVA = "0093777379"


def test_solo_la_llave_de_la_empresa():
    assert HTML.count(LLAVE_SAVA) == 1
    assert "Nequi Negocios" in HTML
    # Nada de la llave personal ni del selector de llaves
    for x in ("@UXK614", "Personal", 'role="tab"', "data-key=", "tablist"):
        assert x not in HTML, x


def test_marca_de_sava_visible():
    assert re.search(r'<img src="data:image/png;base64,[A-Za-z0-9+/=]{1000,}" alt="SAVA Software"', HTML)
    assert "SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer" in HTML
    assert "IA para pymes" not in HTML
    assert "#0D1117" in HTML and "#1D4ED8" in HTML
    assert "html{background:#1E232B}" in HTML and "background-attachment:fixed" not in HTML, "fondo oscuro hasta abajo"


def test_un_solo_azul_de_sava():
    # Pedido de Joseph (18-dic-2026): solo el azul oscuro de SAVA, ningún otro azul.
    otros = ["#2563EB", "#3B82F6", "#7FA8FF", "#EFF4FF", "#C9D8FF", "#9DB8FF", "#BFD3FF",
             "37,99,235", "59,130,246", "127,168,255"]
    for color in otros:
        assert color.lower() not in HTML.lower(), color


def test_animaciones_respetan_movimiento_reducido():
    assert "@keyframes" in HTML
    assert "prefers-reduced-motion:reduce" in HTML


def test_sigue_mostrando_bre_b_para_el_robot_diario():
    assert "Bre-B" in HTML and "<title>Paga con Bre-B · SAVA Software</title>" in HTML


def test_enlaces_externos_aislados_y_conocidos():
    for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', HTML):
        assert 'rel="noopener noreferrer"' in tag, tag
    assert '<a class="sava" href="https://wa.me/573222074527" target="_blank" rel="noopener noreferrer"' in HTML
    assert '<a class="sava-ig" href="https://www.instagram.com/savasoftware" target="_blank" rel="noopener noreferrer"' in HTML
    assert set(re.findall(r"https://([a-z0-9.-]+)", HTML)) <= {"wa.me", "www.instagram.com", "apps.apple.com",
                                                              "play.google.com", "sava-fidelizacion.streamlit.app",
                                                              "sava-basic.streamlit.app", "sava-stock.streamlit.app"}


def test_lleva_a_la_tarjeta_de_puntos_de_sava():
    # Pedido de Joseph (26-dic-2026): vincular el pago con la vista NFC de SAVA Fidelización.
    assert ('<a class="pts-b" href="https://sava-fidelizacion.streamlit.app/NFC?vista=cliente" '
            'target="_blank" rel="noopener noreferrer">Ver mi tarjeta de puntos</a>') in HTML


def test_sin_codigo_peligroso_ni_recursos_de_terceros():
    for x in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "new Function",
              "location.search", "location.hash", "postMessage", "dataset.key"):
        assert x not in HTML, x
    assert not re.search(r"<script[^>]+src=", HTML)
    assert not re.search(r"<link[^>]+", HTML)
    assert "@import" not in HTML and "url(http" not in HTML


def test_dos_scripts_con_hash_en_la_csp():
    sin_comentarios = re.sub(r"<!--.*?-->", "", HTML, flags=re.DOTALL)
    assert len(re.findall(r"<script\b", sin_comentarios)) == len(re.findall(r"'sha256-", HTML)) == 2
