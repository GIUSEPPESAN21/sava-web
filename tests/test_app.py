"""Pruebas automáticas de la página. Ejecutar con:  python -m pytest -q"""
import re
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def run(lang="es"):
    at = AppTest.from_file(APP, default_timeout=30)
    at.query_params["lang"] = lang
    at.run()
    return at


def page(at):
    return "\n".join(m.value for m in at.markdown)


def embeds(at):
    return "\n".join(getattr(el, "proto", None) and str(el.proto) or "" for el in at.get("iframe"))


def test_carga_en_espanol_e_ingles():
    for lang in ("es", "en"):
        at = run(lang)
        assert not at.exception, at.exception
        assert len(at.text_input) == 0, "no hay formulario: el contacto es por WhatsApp e Instagram"


def test_no_muestra_precios():
    """Regla de SAVA: ni la web ni la publicidad muestran precios."""
    for lang in ("es", "en"):
        html = page(run(lang))
        visible = re.sub(r"<style>.*?</style>", "", html, flags=re.DOTALL)  # sin la hoja de estilos
        visible = re.sub(r"data:[^\"')]+", "", visible)  # sin imágenes/videos en base64
        assert not re.search(r"\$\s?\d", visible), re.search(r".{40}\$\s?\d.{20}", visible)
        assert "COP" not in visible and "/mes" not in visible and "/month" not in visible
        for viejo in ('id="oferta"', 'id="planes"', 'id="cotizador"', "of-price", "money"):
            assert viejo not in visible, viejo


def test_cada_servicio_con_whatsapp_e_instagram():
    html = page(run("es"))
    cards = re.findall(r'<article class="svc-card.*?</article>', html, re.DOTALL)
    assert [re.search(r"svc-(\w+)\" data", c).group(1) for c in cards] == ["stock", "nfc", "setup", "care"]
    for c in cards:
        assert "https://wa.me/573222074527?text=" in c and "c%C3%B3mo%20funciona" in c, "WhatsApp con mensaje escrito"
        assert "https://ig.me/m/savasoftware" in c, "Instagram directo"
        assert c.count("<li>") == 4, "cómo funciona en 4 puntos"


def test_portada_logo_contacto_y_productos():
    html = page(run("es"))
    hero = html[html.index('id="inicio"'):html.index('id="servicios"')]
    assert 'class="lockup"' in hero and "data:image/png;base64," in hero, "logo grande en la portada"
    assert "btn btn-wa" in hero and "btn btn-ig" in hero
    assert hero.count('class="orb ') == 4, "los 4 productos en la portada"
    assert "<video" not in html, "sin demo de la app"


def test_todas_las_opciones_de_contacto():
    html = page(run("es"))
    contacto = html[html.index('id="contacto"'):]
    for enlace in ("https://wa.me/573222074527", "https://ig.me/m/savasoftware", "tel:+573222074527", "mailto:",
                   "https://www.tiktok.com/@sava_tech_ia", "https://www.youtube.com/@Giuseppe_san",
                   "https://www.linkedin.com/company/savasoftware/"):
        assert enlace in contacto, enlace


def test_sin_deslizar_ni_carruseles():
    """Todo se ve con solo bajar: nada se desliza a los lados ni se mueve solo."""
    css = (Path(APP).parent / "assets" / "style.css").read_text(encoding="utf-8")
    assert "scroll-snap" not in css and "overflow-x:auto" not in css
    html = page(run("es"))
    for viejo in ('id="redes"', "lw-track", "logo-wall", 'class="feed"', "embed.js"):
        assert viejo not in html, viejo


def test_pagina_corta_y_sin_secciones_viejas():
    html = page(run("es"))
    secciones = re.findall(r'<section class="[^"]*" id="(\w+)"', html)
    assert secciones == ["inicio", "servicios", "como", "clientes", "faq", "contacto"]
    assert 'id="nosotros"' not in html and "SAVA Flow" not in html


def test_clientes_solo_autorizados_con_su_instagram():
    import content
    html = page(run("es"))
    sec = html[html.index('id="clientes"'):html.index('id="faq"')]
    autorizados = [c for c in content.CLIENTS if c["autorizado"]]
    assert autorizados, "debe haber al menos un cliente autorizado"
    for c in content.CLIENTS:
        if c["autorizado"]:
            assert c["name"] in sec and c["instagram"] in sec, c["name"]
            assert (Path(APP).parent / "assets" / c["logo"]).exists(), c["logo"]
        else:
            assert c["name"] not in sec, f"{c['name']} no ha autorizado"
    assert sec.count('class="lw-tile"') == len(autorizados), "cada cliente una sola vez, sin copias de carrusel"


def test_cliente_sin_autorizacion_no_aparece():
    """Copia temporal de la página donde NuwandaPlay pierde la autorización."""
    src = Path(APP).read_text(encoding="utf-8")
    linea = 'clients = [c for c in CLIENTS if c.get("autorizado")]'
    assert linea in src
    src = src.replace(linea, 'CLIENTS = [dict(c, autorizado=c["name"] != "NuwandaPlay") for c in CLIENTS]\n' + linea)
    tmp = Path(APP).parent / "_prueba_autorizacion.py"
    tmp.write_text(src, encoding="utf-8")
    try:
        at = AppTest.from_file(str(tmp), default_timeout=30)
        at.run()
        html = page(at)
    finally:
        tmp.unlink()
    assert not at.exception
    assert "Apple CellPro" in html and "NuwandaPlay" not in html


def test_oculta_el_perfil_del_creador_de_streamlit():
    js = (Path(APP).parent / "assets" / "fx.js").read_text(encoding="utf-8")
    assert "hideCreatorBadge" in js and 'share.streamlit.io/user/' in js
    assert "try {" in js, "si Streamlit lo bloquea, la página no debe romperse"


def test_lema_y_pie_de_marca():
    """Lema nuevo en portada y pie; el pie lleva logo, nombre, enlace y botones de WhatsApp e Instagram."""
    for lang, lema in (("es", "SAVA lleva la tecnología a tu negocio para hacerlo crecer"),
                       ("en", "SAVA brings technology to your business to help it grow")):
        html = page(run(lang))
        assert "IA para pymes" not in html and "AI for small businesses" not in html
        pie = html[html.index('class="foot"'):]
        assert lema in html[html.index('id="inicio"'):html.index('id="servicios"')] and lema in pie
        assert 'class="foot-name">SAVA Software' in pie and ">savasoftware.streamlit.app</a>" in pie
        assert "btn btn-wa" in pie and 'href="https://www.instagram.com/savasoftware"' in pie
