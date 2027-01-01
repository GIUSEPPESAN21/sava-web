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
                                                              "play.google.com", "sava-fidelizacion.streamlit.app"}


def test_la_demo_con_clave_se_pide_por_whatsapp():
    # Auditoría del 1-ene-2027: las demos de Basic y Stock piden una clave que no se muestra, así que no se enlazan.
    assert "sava-basic.streamlit.app" not in HTML and "sava-stock.streamlit.app" not in HTML
    assert HTML.count("u:'wa'") == 2 and "quiero ver la demo de" in HTML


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


def test_programas_rotan_solos_cada_3_segundos():
    # Pedido de Joseph (27-dic-2026): "¿qué programa es para tu negocio?" cambia solo cada 3 segundos.
    assert "SEG=3000" in HTML
    assert "show((cur+1)%P.length,true)" in HTML
    assert "@keyframes fill" in HTML and "animation:fill 3s linear" in HTML, "barra de avance de 3 s"


def test_rotacion_se_detiene_cuando_el_usuario_interactua():
    # Al tocar un programa espera antes de seguir, y se puede pausar con un botón (WCAG 2.2.2).
    assert "hasta=Date.now()+ESPERA" in HTML
    assert 'id="pr-auto"' in HTML and 'aria-pressed="false"' in HTML and ">Pausar<" in HTML
    for evento in ("pointerenter", "pointerleave", "focusin", "focusout", "visibilitychange", "IntersectionObserver"):
        assert evento in HTML, evento
    # Con movimiento reducido no rota: el botón queda oculto.
    assert "prefers-reduced-motion: reduce" in HTML and "pa.hidden=false" in HTML
    # El lector de pantalla no anuncia cada cambio automático, solo los que elige el usuario.
    assert "setAttribute('aria-live',solo?'off':'polite')" in HTML


def test_sin_pago_con_tarjeta_por_ahora():
    # 27-dic-2026: el enlace de pago con tarjeta o PSE queda fuera por ahora.
    for x in ("wompi", "checkout.wompi", "PSE"):
        assert x.lower() not in HTML.lower(), x


def test_pensada_primero_para_el_celular():
    # Pedido de Joseph (27-dic-2026): más amigable en el celular, toques cómodos y poco espacio vacío.
    assert "@media (max-width:420px)" in HTML
    assert "touch-action:manipulation" in HTML
    assert ".key{font-size:clamp(" in HTML and "white-space:nowrap" in HTML, "la llave no se parte en pantallas pequeñas"
    # Ningún botón o enlace táctil por debajo de 44 px de alto
    for alto in re.findall(r"min-height:(\d+)px", HTML):
        assert int(alto) >= 44, alto
