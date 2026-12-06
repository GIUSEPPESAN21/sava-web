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


def test_portada_logo_contacto_y_demo_rapido():
    html = page(run("es"))
    hero = html[html.index('id="inicio"'):html.index('id="como"')]
    assert 'class="lockup"' in hero and "data:image/png;base64," in hero, "logo grande en la portada"
    assert "btn btn-wa" in hero and "btn btn-ig" in hero
    assert "data:video/mp4;base64," in hero and hero.count("data-seek=") == 4
    video = Path(APP).parent / "assets" / "demo_corto.mp4"
    assert video.stat().st_size < 300_000


def test_todas_las_opciones_de_contacto():
    html = page(run("es"))
    contacto = html[html.index('id="contacto"'):]
    for enlace in ("https://wa.me/573222074527", "https://ig.me/m/savasoftware", "tel:+573222074527", "mailto:",
                   "https://www.tiktok.com/@sava_tech_ia", "https://www.youtube.com/@Giuseppe_san",
                   "https://www.linkedin.com/company/savasoftware/"):
        assert enlace in contacto, enlace


def test_redes_con_publicaciones_de_instagram_y_tiktok():
    """Imágenes propias (siempre cargan), no insertos de terceros que fallan o alargan la página."""
    import content
    html = page(run("es"))
    sec = html[html.index('id="redes"'):html.index('id="faq"')]
    assert sec.count('class="fd-it"') == len(content.FEED) == 8
    assert "https://www.instagram.com/savasoftware" in sec and "https://www.tiktok.com/@sava_tech_ia" in sec
    assert [r for _, r, _ in content.FEED] == ["ig", "tt"] * 4, "Instagram y TikTok intercalados"
    for img, _, alt in content.FEED:
        assert (Path(APP).parent / "static" / "redes" / img).exists(), img
        assert "$" not in alt
    src = Path(APP).read_text(encoding="utf-8")
    assert "embed.js" not in src, "sin insertos de terceros"


def test_pagina_corta_y_sin_secciones_viejas():
    html = page(run("es"))
    secciones = re.findall(r'<section class="[^"]*" id="(\w+)"', html)
    assert secciones == ["inicio", "como", "servicios", "redes", "faq", "clientes", "contacto"]
    assert 'id="nosotros"' not in html and "SAVA Flow" not in html


def test_clientes_solo_autorizados_con_su_instagram():
    import content
    html = page(run("es"))
    sec = html[html.index('id="clientes"'):html.index('id="contacto"')]
    autorizados = [c for c in content.CLIENTS if c["autorizado"]]
    assert autorizados, "debe haber al menos un cliente autorizado"
    for c in content.CLIENTS:
        if c["autorizado"]:
            assert c["name"] in sec and c["instagram"] in sec, c["name"]
            assert (Path(APP).parent / "assets" / c["logo"]).exists(), c["logo"]
        else:
            assert c["name"] not in sec, f"{c['name']} no ha autorizado"
    # la primera vuelta es accesible; las copias del carrusel quedan ocultas
    assert sec.count('class="lw-tile"') >= 2 * len(autorizados)
    assert sec.count('aria-hidden="true" tabindex="-1"') == sec.count('class="lw-tile"') - len(autorizados)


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
