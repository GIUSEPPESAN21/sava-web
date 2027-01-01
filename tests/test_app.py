"""Pruebas automáticas de la página. Ejecutar con:  python -m pytest -q"""
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import unquote

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")
sys.path.insert(0, str(Path(APP).parent))
import content
import promo


@pytest.fixture(autouse=True)
def durante_la_promo(monkeypatch):
    """Las pruebas no dependen del día en que se corran."""
    monkeypatch.setattr(promo, "hoy", lambda: date(2026, 12, 22))


def test_promo_vigente_hasta_el_31_inclusive():
    hasta = content.PROMO_HASTA
    assert hasta == date(2026, 12, 31)
    assert promo.vigente(hasta, date(2026, 12, 31)) and not promo.vigente(hasta, date(2027, 1, 1))


def test_promo_con_porcentaje_condiciones_y_mensaje():
    for lang in ("es", "en"):
        html = page(run(lang))
        assert 'class="promo"' in html and html.count('class="plan-off"') == 3
        textos = content.TEXT[lang]["promo"]
        for clave in ("wa", "wa_add", "terms"):
            assert f"{content.PROMO_PCT} %" in textos[clave] or f"{content.PROMO_PCT}%" in textos[clave]
        planes, pie = html[html.index('id="planes"'):html.index('id="como"')], html[html.index('class="foot"'):]
        assert unquote(planes).count(textos["wa_add"]) == 3
        assert textos["terms"] not in planes and textos["terms"] in pie, "las condiciones van plegadas en el pie"


def test_cuenta_regresiva_termina_con_la_promo():
    fin = datetime.fromisoformat(promo.cierre(content.PROMO_HASTA))
    assert fin.utcoffset().total_seconds() == -5 * 3600, "hora de Colombia"
    assert abs((fin - datetime.fromisoformat("2027-01-01T00:00:00-05:00")).total_seconds()) <= 1
    assert f'data-end="{promo.cierre(content.PROMO_HASTA)}"' in page(run("es"))


def test_promo_se_oculta_al_vencer(monkeypatch):
    monkeypatch.setattr(promo, "hoy", lambda: date(2027, 1, 1))
    html = page(run("es"))
    for resto in ('class="promo"', 'class="plan-off"', "Condiciones de la promoción", 'class="clock"', "descuento"):
        assert resto not in re.sub(r"<style>.*?</style>", "", html, flags=re.DOTALL), resto


def test_el_pie_lleva_el_anio_en_curso(monkeypatch):
    monkeypatch.setattr(promo, "hoy", lambda: date(2027, 1, 1))
    for lang in ("es", "en"):
        pie = page(run(lang)).rsplit('class="foot"', 1)[1]
        assert "© 2027 SAVA Software" in pie and "{anio}" not in pie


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
        for viejo in ('id="oferta"', 'id="cotizador"', "of-price", "money"):
            assert viejo not in visible, viejo


def test_el_pie_lleva_cada_producto_a_whatsapp():
    """La sección de productos se quitó por pedido de Joseph (22-dic-2026); los cuatro siguen en el pie."""
    html = page(run("es"))
    pie = html[html.index('class="foot"'):]
    for sv in content.TEXT["es"]["services"]:
        enlace = re.search(rf'href="(https://wa\.me/573222074527\?text=[^"]+)"[^>]*>SAVA {sv["name"]}</a>', pie)
        assert enlace and unquote(enlace.group(1)).endswith(sv["wa"]), sv["name"]


def test_portada_promesa_contacto_y_negocios():
    html = page(run("es"))
    hero = html[html.index('id="inicio"'):html.index('id="nfc"')]
    assert "SAVA Lleva La Tecnología A Tu Negocio <em>Para Hacerlo Crecer</em>" in hero and "data:image/png;base64," in hero, "promesa y colibrí"
    assert "btn btn-wa" in hero and "btn btn-ig" in hero
    negocios = html[html.index('id="negocios"'):html.index('id="cambio"')]
    assert negocios.count('class="biz-b') == 6 and negocios.count("biz-p") == 6, "cada negocio tiene su respuesta"
    assert "<video" not in html


def test_nfc_es_pagina_con_pago_y_no_resenas():
    """Decisión de Joseph (dic-2026): SAVA NFC se promociona como página web con pago, sin reseñas de Google."""
    for lang in ("es", "en"):
        visible = page(run(lang)).lower()
        assert "reseña" not in visible and "review" not in visible
    nfc = content.TEXT["es"]["nfc_lead"]
    assert "página de tu negocio" in nfc and "Bre-B" in nfc


def test_portada_general_y_servicios_en_orden():
    """Pedido de Joseph (22-dic-2026): la portada habla de todo SAVA; luego el chip NFC, el inventario y, con discreción, Setup y Care."""
    for lang in ("es", "en"):
        T = content.TEXT[lang]
        html = page(run(lang))
        assert "%3Cspan" not in html, "el mensaje llega entero"
        hero = html[html.index('id="inicio"'):html.index('id="nfc"')]
        assert T["hero_title"] in hero and T["wa_default"] in unquote(hero) and T["nfc_wa"] not in unquote(hero)
        assert 'href="#nfc"' in hero and 'href="#inventario"' in hero and "SAVA Setup" in hero and "SAVA Care" in hero
        nfc, inv = html[html.index('id="nfc"'):html.index('id="inventario"')], html[html.index('id="inventario"'):html.index('id="negocios"')]
        assert T["nfc_wa"] in unquote(nfc) and all(x in nfc for x in T["nfc_steps"])
        assert T["inv_wa"] in unquote(inv) and all(x in inv for x in T["inv_steps"]) and T["inv_mock"]["tag"] in inv
        planes = html[html.index('id="planes"'):html.index('id="como"')]
        assert planes.index("SAVA NFC") < planes.index("SAVA Basic")
        tarjeta = planes[planes.index('class="plan-nfc"'):planes.index('class="plans-top"')]
        assert "15" not in tarjeta and T["promo"]["off"] not in tarjeta, "la promoción es solo de inventario"
        assert T["wa_default"] in unquote(html[html.index('class="dock"'):])


def test_logo_completo_y_nunca_el_colibri_en_un_cuadro_azul():
    html = page(run("es"))
    chat = html[html.index('class="chat-top"'):html.index('class="chat-body"')]
    assert 'alt="SAVA Software"' in chat
    css = (Path(APP).parent / "assets" / "style.css").read_text(encoding="utf-8")
    assert not re.search(r"\.chat-top img\{[^}]*background", css)


def test_planes_sin_precios_y_con_cotizacion():
    html = page(run("es"))
    planes = html[html.index('id="planes"'):html.index('id="como"')]
    for nombre in ("SAVA Basic", "SAVA Stock, suscripción", "SAVA Stock, licencia"):
        assert nombre in planes
    assert planes.count("https://wa.me/573222074527?text=") == 4


def test_cada_negocio_abre_whatsapp_con_sus_datos_por_completar():
    """Pedido de Joseph (22-dic-2026): «¿Qué negocio tienes?» y «cómo empezar» son un solo bloque, para todos los productos."""
    js = (Path(APP).parent / "assets" / "fx.js").read_text(encoding="utf-8")
    assert "innerHTML" not in js
    for lang in ("es", "en"):
        T = content.TEXT[lang]
        html = page(run(lang))
        negocios = html[html.index('id="negocios"'):html.index('id="cambio"')]
        enlaces = re.findall(r'href="https://wa\.me/573222074527\?text=([^"]+)"', negocios)
        assert [unquote(e) for e in enlaces] == [T["biz_wa"].format(biz=b["value"]) for b in T["biz"]]
        assert T["biz_wa"].count("\n") == 3, "nombre del local, ciudad e interés, cada uno en su línea"
        for b in T["biz"][:-1]:
            assert {k for k, *_ in b["fits"]} == {"nfc", "stock"}, "a cada negocio se le muestran los dos servicios"
        contacto = html[html.index('id="contacto"'):html.index('id="clientes"')]
        assert "biz-b" not in contacto and "<button" not in contacto and "quiz" not in html


def test_todas_las_opciones_de_contacto():
    html = page(run("es"))
    contacto = html[html.index('id="contacto"'):]
    for enlace in ("https://wa.me/573222074527", "https://ig.me/m/savasoftware", "tel:+573222074527", "mailto:",
                   "https://www.tiktok.com/@sava_soft", "https://www.youtube.com/@Giuseppe_san",
                   "https://www.linkedin.com/company/savasoftware/"):
        assert enlace in contacto, enlace


def test_contacto_solo_con_botones_y_redes_sin_texto_en_el_pie():
    """Pedido de Joseph (22-dic-2026): sin textos bajo los planes ni sobre los clientes; las redes son solo botones."""
    for lang in ("es", "en"):
        html = page(run(lang))
        contacto = html[html.index('id="contacto"'):html.index('id="clientes"')]
        assert contacto.count("<a ") == 2 and "btn-wa" in contacto and "btn-ig" in contacto
        planes = html[html.index('id="planes"'):html.index('id="como"')]
        assert planes.rstrip().split('<div class="plans">')[1].count('<p class="plan-f"') == 3 and "<p>" not in planes.split('<div class="plans">')[1], "después de las tarjetas no hay párrafos"
        redes = re.findall(r'<a class="net [^"]*"[^>]*aria-label="([^"]+)"[^>]*>(.*?)</a>', html, flags=re.DOTALL)
        assert len(redes) == 7 and all(not re.sub(r"<[^>]+>", "", dibujo).strip() for _, dibujo in redes)


def test_titulos_y_nombres_con_cada_inicial_en_mayuscula():
    """Regla fija de Joseph (22-dic-2026)."""
    css = (Path(APP).parent / "assets" / "style.css").read_text(encoding="utf-8")
    regla = re.search(r"([^{}]+)\{text-transform:capitalize;\}", css).group(1)
    for titulo in (".h1", ".h2", ".offer-c b", ".plan-n", ".step", ".clients-t"):
        assert titulo in regla, titulo
    for lang in ("es", "en"):
        titulo = content.TEXT[lang]["page_title"]
        assert not re.search(r"(?<![\w])[a-záéíóú]", titulo), titulo


def test_se_dice_visita_gratis_y_no_diagnostico():
    """Pedido de Joseph (23-dic-2026): «diagnóstico» le suena a clínica."""
    for lang in ("es", "en"):
        html = unquote(page(run(lang))).lower()
        assert "diagnóstico" not in html and "assessment" not in html
        assert ("visita gratis" if lang == "es" else "free visit") in html


def test_sin_deslizar_ni_carruseles():
    """Todo se ve con solo bajar: nada se desliza a los lados. Las escenas cambian en su sitio y tienen pausa."""
    css = (Path(APP).parent / "assets" / "style.css").read_text(encoding="utf-8")
    assert "scroll-snap" not in css and "overflow-x:auto" not in css
    html = page(run("es"))
    for viejo in ('id="redes"', "lw-track", "logo-wall", 'class="feed"', "embed.js"):
        assert viejo not in html, viejo


def test_un_solo_azul_de_sava_como_el_portal_de_pago():
    """Pedido de Joseph (22-dic-2026): la web usa los colores del portal de pago; el único azul es el oscuro."""
    raiz = Path(APP).parent
    estilos = "".join((raiz / f).read_text(encoding="utf-8") for f in ("assets/style.css", "app.py", ".streamlit/config.toml")).lower()
    for color in ("#2563eb", "#3b82f6", "#7fa8ff", "#2f6bff", "#dce7ff", "#eaf0fe", "#e6eeff", "37,99,235", "127,168,255"):
        assert color not in estilos, color
    assert "#1d4ed8" in estilos and "#0d1117" in estilos


def test_sin_seccion_de_productos_ni_programa_de_ejemplo():
    """Pedido de Joseph (22-dic-2026): «Míralo funcionando» sale del todo y los planes suben a su lugar."""
    for lang in ("es", "en"):
        html = page(run(lang))
        for viejo in ('id="servicios"', "#servicios", "v-sell", "svc-p", "Míralo funcionando", "Watch it work"):
            assert viejo not in html, viejo


def test_en_celular_la_vista_es_mas_alejada_y_legible():
    """Pedido de Joseph: en celular todo un poco más lejos, sin letra diminuta."""
    css = (Path(APP).parent / "assets" / "style.css").read_text(encoding="utf-8")
    celular = css[css.index("@media (max-width:760px)"):]
    zoom = float(re.search(r"zoom:(\.\d+);", celular).group(1))
    assert 0.8 <= zoom < 1
    letras = [float(x) for x in re.findall(r"font-size:([\d.]+)px", celular) if float(x) > 0]
    assert min(letras) * zoom >= 12


def test_orden_de_secciones_y_sin_secciones_viejas():
    html = page(run("es"))
    secciones = re.findall(r'<section class="[^"]*" id="(\w+)"', html)
    assert secciones == ["inicio", "nfc", "inventario", "negocios", "cambio", "planes", "como", "faq", "contacto", "clientes"]
    assert 'id="nosotros"' not in html and "SAVA Flow" not in html


def test_clientes_solo_autorizados_con_su_instagram():
    html = page(run("es"))
    sec = html[html.index('id="clientes"'):html.index('class="foot"')]
    autorizados = [c for c in content.CLIENTS if c["autorizado"]]
    assert autorizados, "debe haber al menos un cliente autorizado"
    for c in content.CLIENTS:
        if c["autorizado"]:
            assert c["name"] in sec and c["instagram"] in sec, c["name"]
            assert (Path(APP).parent / "assets" / c["logo"]).exists(), c["logo"]
        else:
            assert c["name"] not in sec, f"{c['name']} no ha autorizado"
    assert sec.count('class="lw-tile"') == len(autorizados), "cada cliente una sola vez, sin copias de carrusel"
    assert sec.count('<a class="lw-tile"') == sum(bool(c["instagram"]) for c in autorizados), "sin Instagram, sin enlace"
    assert 'href=""' not in sec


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
    """Lema nuevo en portada y pie; el pie lleva logo, nombre, enlace, WhatsApp e Instagram."""
    for lang, lema in (("es", "SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer"),
                       ("en", "SAVA Brings Technology To Your Business To Help It Grow")):
        html = page(run(lang))
        visible = re.sub(r"<[^>]+>", " ", html)
        assert not re.search(r"\b(IA|AI)\b", visible), "Joseph (22-dic-2026): el mensaje es gestión de inventarios y ventas, sin IA"
        pie = html[html.index('class="foot"'):]
        titular = re.search(r'<div class="h1"[^>]*>(.*?)</div>', html[html.index('id="inicio"'):]).group(1)
        assert re.sub(r"<[^>]+>", "", titular) == lema and lema in pie, "el titular de la portada es el lema"
        assert 'alt="SAVA Software"' in pie and "SAVA Software ·" in pie and ">savasoftware.streamlit.app</a>" in pie
        assert "https://wa.me/573222074527" in pie and 'href="https://www.instagram.com/savasoftware"' in pie


def test_las_escenas_avanzan_solas_y_se_pueden_pausar():
    """Negocios y dudas: un botón por panel, solo uno abierto al cargar, y pausa en cada bloque."""
    for lang in ("es", "en"):
        html = page(run(lang))
        for grupo, total, fin in (("nfc", 3, 'id="inventario"'), ("inv", 3, 'id="negocios"'), ("biz", 6, 'id="cambio"'), ("faq", 6, 'id="contacto"')):
            trozo = html[html.index(f'data-tabs="{grupo}"'):html.index(fin)]
            espera = int(re.match(r'data-tabs="\w+" data-auto="(\d{4})"', trozo).group(1))
            assert espera == {"nfc": 3825, "inv": 3825, "biz": 4675, "faq": 6800}[grupo], "ritmo que pidió Joseph (22-dic-2026): 15 % más rápido que 4,5, 5,5 y 8 s"
            botones, paneles = re.findall(r'data-tab="(\d)"', trozo), re.findall(r'data-panel="(\d)"', trozo)
            esperados = [str(i) for i in range(total)]
            assert botones == esperados and paneles == ([] if total == 3 else esperados), (lang, grupo)
            assert trozo.count('aria-pressed="true"') == 1 and trozo.count('class="pause"') == 1, (lang, grupo)
    js = (Path(APP).parent / "assets" / "fx.js").read_text(encoding="utf-8")
    assert "&& !reduce" in js, "quien pide menos movimiento no ve escenas automáticas"


def test_los_planes_se_ven_sin_tocar():
    html = page(run("es"))
    planes = html[html.index('id="planes"'):html.index('id="como"')]
    assert planes.count('<div class="plan ') == 3 and "<button" not in planes


def test_el_negocio_de_la_portada_llena_el_mensaje():
    html = page(run("es"))
    hero = unquote(html[html.index('id="negocios"'):html.index('id="cambio"')])
    for b in content.TEXT["es"]["biz"]:
        assert f"Tengo {b['value']}." in hero, b["label"]


def test_instagram_con_sus_colores():
    """Pedido de Joseph (22-dic-2026): el botón de Instagram no puede verse apagado."""
    css = (Path(APP).parent / "assets" / "style.css").read_text(encoding="utf-8")
    assert "--ig:linear-gradient(120deg,#7C3AED,#DB2777" in css and "background:var(--ig);color:#fff" in css
    html = page(run("es"))
    for ini, fin in (("inicio", "nfc"), ("nfc", "inventario"), ("inventario", "negocios"), ("cambio", "planes"), ("faq", "contacto"), ("contacto", "clientes")):
        assert "btn btn-ig" in html[html.index(f'id="{ini}"'):html.index(f'id="{fin}"')], ini
    assert "btn btn-ig" in html[html.index('class="dock"'):], "fijo al bajar"


def test_sin_javascript_se_lee_todo():
    """Los paneles solo se ocultan cuando el script ya cargó."""
    css = (Path(APP).parent / "assets" / "style.css").read_text(encoding="utf-8")
    for regla in re.findall(r"[^{}]*\.panel[^{}]*\{(?:display:none|visibility:hidden)[^}]*\}", css):
        assert ".js-on" in regla, regla


def test_la_frase_vieja_no_vuelve():
    """Pedido de Joseph (1-ene-2027): el titular es el lema; «bajo control» no se usa."""
    for lang in ("es", "en"):
        html = unquote(page(run(lang))).lower()
        assert "bajo control" not in html and "under control" not in html
