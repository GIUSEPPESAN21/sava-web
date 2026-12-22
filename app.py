"""Página web de SAVA Software (Streamlit).

Ejecutar en local:  streamlit run app.py
Los textos están en content.py, el diseño en assets/style.css
y las animaciones en assets/fx.js.

Regla de SAVA: esta página NO muestra precios. Cada servicio explica cómo
funciona y lleva botones directos a WhatsApp e Instagram.
Colores de botones: verde para WhatsApp y los de Instagram para Instagram. Son las dos acciones que buscamos.

Lo interactivo usa un mismo patrón: un grupo [data-tabs] con botones [data-tab] y paneles [data-panel].
Sin JavaScript se ven todos los paneles, uno debajo de otro.
"""
import base64
import importlib.util
import re
from pathlib import Path
from urllib.parse import quote

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

import promo

BASE = Path(__file__).parent


def load_content():
    """Lee content.py desde el archivo en cada visita.

    Así Streamlit Cloud siempre usa la última versión. No se usa importlib.reload: si dos personas
    entran al tiempo justo después de publicar, una puede recibir los textos viejos y ver un error.
    """
    spec = importlib.util.spec_from_file_location("sava_content", BASE / "content.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


C = load_content()
PROMO_ON = promo.vigente(C.PROMO_HASTA)
CLIENTS, TEXT = C.CLIENTS, C.TEXT
EMAIL, PHONE_DISPLAY, PHONE_TEL, WHATSAPP_NUMBER = C.EMAIL, C.PHONE_DISPLAY, C.PHONE_TEL, C.WHATSAPP_NUMBER
INSTAGRAM, INSTAGRAM_DM, INSTAGRAM_USER = C.INSTAGRAM, C.INSTAGRAM_DM, C.INSTAGRAM_USER
LINKEDIN_COMPANY, TIKTOK, TIKTOK_USER, YOUTUBE = C.LINKEDIN_COMPANY, C.TIKTOK, C.TIKTOK_USER, C.YOUTUBE

ASSETS = BASE / "assets"

# ---------------------------------------------------------------- idioma
lang = st.query_params.get("lang", "es")
if lang not in TEXT:
    lang = "es"
T = TEXT[lang]

st.set_page_config(
    page_title=T["page_title"],
    page_icon=Image.open(ASSETS / "icono.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_data
def b64(name: str) -> str:
    data = (ASSETS / name).read_bytes()
    mime = {"jpg": "image/jpeg", "png": "image/png", "mp4": "video/mp4"}[name.rsplit(".", 1)[-1]]
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"


def html(block: str) -> None:
    # Sin sangrías: Markdown trata como código las líneas con 4 espacios al inicio.
    # «Bre-B» no se parte entre renglones; solo en el texto, nunca dentro de una etiqueta (enlaces, aria-label).
    limpio = "\n".join(line.strip() for line in block.splitlines())
    st.markdown(re.sub(r"Bre-B(?![^<>]*>)", '<span class="nb">Bre-B</span>', limpio), unsafe_allow_html=True)


def embed(code: str, height: int) -> None:
    """Inserta HTML propio con JavaScript. st.iframe reemplaza a components.html (que Streamlit retira)."""
    if hasattr(st, "iframe"):
        st.iframe(code, height=height)
    else:  # Streamlit < 1.52
        components.html(code, height=height, scrolling=height > 0)


def wa_link(text: str) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(text)}"


WA_DEFAULT = wa_link(T["wa_default"])
MAIL_LINK = f'mailto:{EMAIL}?subject={quote(T["mail_subject"])}&body={quote(T["mail_body"])}'
EXT = 'target="_blank" rel="noopener"'

SOCIAL_SVG = {
    "whatsapp": '<svg viewBox="0 0 24 24"><path d="M20.5 3.5A11 11 0 0 0 3.2 17.1L2 22l5-1.3A11 11 0 0 0 20.5 3.5zM12 20.1a9 9 0 0 1-4.6-1.3l-.3-.2-3 .8.8-2.9-.2-.3A9 9 0 1 1 12 20.1zm5-6.7c-.3-.1-1.6-.8-1.9-.9-.3-.1-.4-.1-.6.1l-.9 1.1c-.2.2-.3.2-.6.1a7.4 7.4 0 0 1-3.7-3.2c-.3-.5.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-2c-.2-.5-.4-.5-.6-.5h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.6-.6 1.8-1.3.2-.6.2-1.2.2-1.3-.1-.1-.2-.2-.5-.3z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.7 4.8 6.1V21h-4v-5.4c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H9z"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24"><path d="M16.6 2h-3.4v13.4a2.9 2.9 0 1 1-2-2.8V9.1a6.3 6.3 0 1 0 5.4 6.3V8.6a8 8 0 0 0 4.4 1.3V6.5a4.5 4.5 0 0 1-4.4-4.5z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24"><path fill-rule="evenodd" d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM12 2c-2.7 0-3 0-4.1.1C4.2 2.3 2.3 4.2 2.1 7.9 2 9 2 9.3 2 12s0 3 .1 4.1c.2 3.7 2.1 5.6 5.8 5.8 1.1.1 1.4.1 4.1.1s3 0 4.1-.1c3.7-.2 5.6-2.1 5.8-5.8.1-1.1.1-1.4.1-4.1s0-3-.1-4.1c-.2-3.7-2.1-5.6-5.8-5.8C15 2 14.7 2 12 2z"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 7.2L4 7.4V17h16V7.4z"/></svg>',
}


ICONS = {
    "stock": '<svg viewBox="0 0 24 24"><path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/></svg>',
    "nfc": '<svg viewBox="0 0 24 24"><path d="M6 9a5 5 0 0 1 0 6M10 6.5a9 9 0 0 1 0 11M14 4a13 13 0 0 1 0 16"/></svg>',
    "check": '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    "bell": '<svg viewBox="0 0 24 24"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10.3 20a1.9 1.9 0 0 0 3.4 0"/></svg>',
    "cash": '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/></svg>',
    "chat": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9.5L5 20v-4H4z"/><path d="M8 9.5h8M8 12.5h5"/></svg>',
    "tool": '<svg viewBox="0 0 24 24"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94z"/></svg>',
    "drug": '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><path d="M12 8v8M8 12h8"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><rect x="6.5" y="2.5" width="11" height="19" rx="2.6"/><path d="M10.5 18.3h3"/></svg>',
    "shirt": '<svg viewBox="0 0 24 24"><path d="M20.4 3.5 16 2a4 4 0 0 1-8 0L3.6 3.5a2 2 0 0 0-1.3 2.2l.6 3.5a1 1 0 0 0 1 .8H6v10a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V10h2.1a1 1 0 0 0 1-.8l.6-3.5a2 2 0 0 0-1.3-2.2z"/></svg>',
    "cup": '<svg viewBox="0 0 24 24"><path d="M4.5 9h12v6.5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4z"/><path d="M16.5 10.5H18a2.6 2.6 0 0 1 0 5.2h-1.6M8 3v2.6M12.5 3v2.6"/></svg>',
    "shop": '<svg viewBox="0 0 24 24"><path d="M4.5 11v9h15v-9M3 10.5 5.2 4h13.6L21 10.5zM9.5 20v-5h5v5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}

html(f"<style>{(ASSETS / 'style.css').read_text(encoding='utf-8')}</style>")


def wa_btn(text: str, label: str, cls: str = "") -> str:
    """Botón de WhatsApp con el mensaje ya escrito."""
    return f'<a class="btn btn-wa {cls}" href="{wa_link(text)}" {EXT}>{SOCIAL_SVG["whatsapp"]}<span>{label}</span></a>'


def ig_btn(label: str, cls: str = "") -> str:
    return f'<a class="btn btn-ig {cls}" href="{INSTAGRAM_DM}" {EXT}>{SOCIAL_SVG["instagram"]}<span>{label}</span></a>'


def clock(cls: str = "") -> str:
    """Cuenta regresiva real de la promoción. Los números los pone fx.js; sin JavaScript no se muestra."""
    cells = "".join(f'<span><b data-u="{u}">--</b><small>{name}</small></span>' for u, name in zip("dhms", T["promo"]["clock"], strict=True))
    return f'<div class="clock {cls}" data-end="{promo.cierre(C.PROMO_HASTA)}" role="timer" aria-live="off">{cells}</div>'


def h2(text: str, extra: str = "") -> str:
    return f'<div class="h2 {extra}" role="heading" aria-level="2" data-reveal>{text}</div>'


def pause_btn() -> str:
    """Pausa de los bloques que avanzan solos (la pone a funcionar fx.js)."""
    return f'<button type="button" class="pause" aria-label="{T["pause"]}" data-pause="{T["pause"]}" data-play="{T["play"]}"><i></i></button>'


# ---------------------------------------------------------------- barra superior
links = "".join(f'<a href="#{a}" target="_self">{label}</a>' for a, label in T["nav"])
lang_switch = (
    f'<a class="{"on" if lang == "es" else ""}" href="?lang=es" target="_self" lang="es">ES</a>'
    f'<a class="{"on" if lang == "en" else ""}" href="?lang=en" target="_self" lang="en">EN</a>'
)
html(f"""
<div class="nav"><div class="wrap">
<a class="brand" href="#inicio" target="_self"><img src="{b64('logo_blanco.png')}" alt="SAVA Software"></a>
<div class="links">{links}</div>
<div class="right"><span class="lang">{lang_switch}</span>{wa_btn(T['wa_default'], T['nav_cta'], 'btn-sm')}
<details class="menu"><summary aria-label="{T['menu']}"><i></i><i></i></summary><div class="menu-box">{links}</div></details></div>
</div></div>
""")

def steps(group: str, labels: list[str]) -> str:
    """Los tres pasos numerados de una escena."""
    return f'<div class="steps" aria-label="{group}">' + "".join(
        f'<button type="button" class="step {"on" if i == 0 else ""}" data-tab="{i}" aria-pressed="{"true" if i == 0 else "false"}"><b>{i + 1}</b><span>{x}</span></button>'
        for i, x in enumerate(labels)) + "</div>"


# ---------------------------------------------------------------- portada: promesa, lema y lo que hacemos
offer = "".join(f'<a class="offer-c" href="#{to}" target="_self"><i>{ICONS[k]}</i><b>{name}</b><p>{d}</p><span>{T["offer_go"]}{ICONS["arrow"]}</span></a>'
                for k, to, name, d in T["offer"])
html(f"""
<section class="hero" id="inicio">
<div class="gridlines"></div>
<div class="wrap hero-top">
<div class="hero-copy">
<div class="h1" role="heading" aria-level="1">{T['hero_title']}</div>
<p class="lema">{T['hero_lema']}</p>
<p class="lead">{T['hero_lead']}</p>
<div class="ctas">{wa_btn(T['wa_default'], T['hero_wa'], 'btn-lg shine')}{ig_btn(T['hero_ig'], 'btn-lg')}</div>
<p class="fine">{T['hero_note']}</p>
</div>
<div class="offer-wrap"><img class="bird" src="{b64('colibri_blanco.png')}" alt="">
<div class="offer">{offer}<p class="offer-more">{T['offer_more']}</p></div></div>
</div>
</section>
""")

# ---------------------------------------------------------------- chip NFC: solo la escena de cómo funciona
P, NM = T["promo"], T["nfc_mock"]
html(f"""
<section class="sec nfc-sec" id="nfc"><div class="wrap pair">
<div>{h2(T['nfc_title'])}<p class="sub">{T['nfc_lead']}</p>
<div class="duo">{wa_btn(T['nfc_wa'], T['nfc_cta'], 'btn-lg')}{ig_btn(T['hero_ig'], 'btn-lg')}</div><p class="note">{T['nfc_note']}</p></div>
<div class="film" data-tabs="nfc" data-auto="4500">{pause_btn()}
<div class="stage" role="img" aria-label="{NM['alt']}">
<div class="stand">{ICONS['shop']}<b>{NM['biz']}</b><i class="chip">{ICONS['nfc']}</i><span>{NM['stand']}</span></div>
<div class="ph"><div class="ph-in">
<div class="ph-page"><i class="ph-logo">{ICONS['shop']}</i><b>{NM['biz']}</b><small>{NM['pay']}</small><span class="ph-key">{NM['key']}</span>
<span class="ph-copy"><i>{NM['copy']}</i><i>{ICONS['check']}{NM['copied']}</i></span>
<span class="ph-links"><i>{SOCIAL_SVG['whatsapp']}</i><i>{SOCIAL_SVG['instagram']}</i></span></div>
<div class="ph-sheet">{ICONS['cash']}<b>{NM['sheet']}</b></div>
<div class="ph-wait">{ICONS['nfc']}<b>{NM['wait']}</b></div>
</div></div></div>
{steps(T['nfc_title'], T['nfc_steps'])}
</div>
</div></section>
""")

# ---------------------------------------------------------------- programa de inventario: escena corta y promoción
IM = T["inv_mock"]
rows = "".join(f'<li class="{"sold" if a != b else ""}"><span>{name}</span><em style="--a:{a / 15:.2f};--b:{b / 15:.2f}"></em><b><u>{a}</u><u>{b}</u></b></li>' for name, a, b in IM["rows"])
msgs = "".join(f'<p>{ICONS[k]}<b>{x}</b></p>' for k, x in IM["msgs"])
promo_card = ""
if PROMO_ON:
    promo_card = f"""<a class="promo" href="{wa_link(P['wa'])}" {EXT}>
<span class="promo-n"><b>{C.PROMO_PCT} %</b><small>{P['off']}</small></span>
<span class="promo-t"><b>{P['title']}</b><small>{P['until']}</small></span>
<span class="promo-go">{P['cta']}{ICONS['arrow']}</span></a>"""
html(f"""
<section class="sec inv-sec" id="inventario"><div class="gridlines"></div><div class="wrap pair">
<div class="inv-copy">{h2(T['inv_title'])}<p class="sub">{T['inv_lead']}</p>
<div class="duo">{wa_btn(T['inv_wa'], T['inv_cta'], 'btn-lg')}{ig_btn(T['hero_ig'], 'btn-lg')}</div>{promo_card}</div>
<div class="film" data-tabs="inv" data-auto="4500">{pause_btn()}
<div class="stage inv" role="img" aria-label="{IM['alt']}">
<div class="app-w"><div class="app-top"><i>{ICONS['shop']}</i><b>{IM['biz']}</b><small>{IM['tag']}</small></div>
<ul>{rows}</ul><div class="app-msg">{msgs}</div></div></div>
{steps(T['inv_title'], T['inv_steps'])}
</div>
</div></section>
""")

# ---------------------------------------------------------------- «¿qué negocio tienes?»: qué le sirve a cada uno y WhatsApp con los datos del local por completar
biz_tabs = biz_panels = ""
for i, b in enumerate(T["biz"]):
    on = "on" if i == 0 else ""
    fits = "".join(f"<li><i>{ICONS[k]}</i><span><b>{name}</b>{d}</span></li>" for k, name, d in b["fits"])
    biz_tabs += f'<button type="button" class="biz-b {on}" data-tab="{i}" aria-pressed="{"true" if on else "false"}">{ICONS[b["icon"]]}<span>{b["label"]}</span></button>'
    biz_panels += f"""<div class="panel biz-p {on}" data-panel="{i}"><b>{b['line']}</b><ul>{fits}</ul>{wa_btn(T['biz_wa'].format(biz=b['value']), b['cta'])}</div>"""
html(f"""
<section class="sec bg2 biz-sec" id="negocios"><div class="wrap pair" data-tabs="biz" data-auto="5500">
<div>{h2(T['biz_title'])}<p class="sub">{T['biz_hint']}</p><div class="biz-grid">{biz_tabs}</div></div>
<div class="biz-out">{pause_btn()}{biz_panels}</div>
</div></section>
""")

# ---------------------------------------------------------------- hoy / con SAVA: cambia sola al llegar y sigue alternando (tocar el interruptor la detiene un momento)
swap = "".join(f'<div class="sw-card">{ICONS[k]}<b>{name}</b><div class="sw-txt"><p class="sw-a">{a}</p><p class="sw-b">{b}</p></div></div>'
               for k, name, a, b in T["swap"])
html(f"""
<section class="sec swap" id="cambio"><div class="wrap">
<div class="swap-top">{h2(T['swap_title'])}
<button type="button" class="switch" role="switch" aria-checked="false" aria-label="{T['swap_on']}"><span>{T['swap_off']}</span><span>{T['swap_on']}</span></button></div>
<div class="sw-grid">{swap}</div>
<div class="duo">{wa_btn(T['swap_wa'], T['swap_cta'], 'btn-lg')}{ig_btn(T['hero_ig'], 'btn-lg')}</div>
</div></section>
""")

# ---------------------------------------------------------------- planes (sin precios: la cotización va por WhatsApp)
plans = ""
for p in T["plans"]:
    main = bool(p.get("main"))
    on = "on" if main else ""
    items = "".join(f"<li>{ICONS['check']}<span>{x}</span></li>" for x in p["items"])
    note = f'<span class="plan-main">{p["main"]}</span>' if main else ""
    off = f'<span class="plan-off">{C.PROMO_PCT} % {P["off"]}</span>' if PROMO_ON else ""
    mensaje = promo.mensaje_con_descuento(p["wa"], P["wa_add"]) if PROMO_ON else p["wa"]
    plans += f"""
<div class="plan {on}"><div class="plan-tag">{note}</div><div class="plan-n" role="heading" aria-level="3">{p['name']}</div><p class="plan-f">{p['fit']}</p>{off}
<ul class="ticks">{items}</ul>{wa_btn(mensaje, P['plan_cta'] if PROMO_ON else T['plans_cta'])}</div>"""
promo_bar = f'<div class="plan-promo"><div><b>{C.PROMO_PCT} % {P["off"]}</b><span>{P["until"]}</span></div>{clock()}</div>' if PROMO_ON else ""
N = T["plan_nfc"]
terms = f'<p class="terms">{P["terms"]}</p>' if PROMO_ON else ""
html(f"""
<section class="sec plans-sec" id="planes"><div class="gridlines"></div><div class="wrap">
{h2(T['plans_title'])}<p class="sub">{T['plans_lead']}</p>
<div class="plan-nfc"><i>{ICONS['nfc']}</i><div><div class="plan-n" role="heading" aria-level="3">{N['name']}</div><p>{N['fit']}</p></div>
{wa_btn(T['nfc_wa'], N['cta'], 'btn-lg')}</div>
<div class="plans-top"><div class="plans-inv" role="heading" aria-level="3">{T['plans_inv']}</div>{promo_bar}</div>
<div class="plans">{plans}</div>
<p class="plans-more">{T['plans_more']}</p>
{terms}
<p class="plans-note">{T['svc_note']}</p>
</div></section>
""")

# ---------------------------------------------------------------- cómo trabajamos: tres cifras
how = "".join(f'<li data-reveal><b>{n}</b><span>{unit}</span><p>{d}</p></li>' for n, unit, d in T["how"])
html(f"""
<section class="sec how-sec" id="como"><div class="wrap">
{h2(T['how_title'])}
<ol class="how">{how}</ol>
</div></section>
""")

# ---------------------------------------------------------------- dudas: la conversación avanza sola; se puede tocar una duda
doubts = answers = ""
for i, (label, question, answer) in enumerate(T["faq"]):
    on = "on" if i == 0 else ""
    doubts += f'<button type="button" class="doubt {on}" data-tab="{i}" aria-pressed="{"true" if on else "false"}">{label}</button>'
    answers += f'<div class="panel talk {on}" data-panel="{i}"><p class="me">{question}</p><p class="sava">{answer}</p></div>'
html(f"""
<section class="sec faq-sec" id="faq"><div class="wrap pair" data-tabs="faq" data-auto="8000">
<div>{h2(T['faq_title'])}<p class="sub">{T['faq_lead']}</p><div class="doubts">{doubts}</div></div>
<div class="chat"><div class="chat-top"><img src="{b64('logo_blanco.png')}" alt="SAVA Software">{pause_btn()}</div>
<div class="chat-body">{answers}</div>
<div class="duo chat-foot">{wa_btn(T['faq_wa'], T['faq_cta'])}{ig_btn(T['hero_ig'])}</div></div>
</div></section>
""")

# ---------------------------------------------------------------- contacto: cierre corto con todas las formas de escribirnos
more = [("phone", f"tel:{PHONE_TEL}", f"{T['cta_call']} {PHONE_DISPLAY}", ""), ("mail", MAIL_LINK, T["cta_mail"], ""),
        ("tiktok", TIKTOK, "TikTok", EXT), ("youtube", YOUTUBE, "YouTube", EXT), ("linkedin", LINKEDIN_COMPANY, "LinkedIn", EXT)]
more_html = "".join(f'<a class="mini" href="{u}" {ext}>{SOCIAL_SVG[k]}<span>{n}</span></a>' for k, u, n, ext in more if u)
html(f"""
<section class="cta-sec" id="contacto"><div class="gridlines"></div><div class="wrap">
{h2(T['cta_title'])}
<p class="sub">{T['cta_lead']}</p>
<div class="duo">{wa_btn(T['wa_default'], T['cta_wa'], 'btn-lg shine')}{ig_btn(T['cta_ig'], 'btn-lg')}</div>
<p class="fine">{T['cta_hours']}</p>
<div class="cta-more"><span>{T['cta_more']}</span>{more_html}</div>
</div></section>
""")

# ---------------------------------------------------------------- clientes: logos fijos (solo autorizados), sin movimiento
clients = [c for c in CLIENTS if c.get("autorizado")]
if clients:
    tiles = "".join(
        f'<a class="lw-tile" href="{c["instagram"]}" {EXT}>'
        f'<span class="lw-logo"><img src="{b64(c["logo"])}" alt="Logo de {c["name"]}" loading="lazy"></span>'
        f'<b>{c["name"]}</b><small>{c[f"hace_{lang}"]}</small></a>'
        for c in clients)
    html(f"""
<section class="clients-sec" id="clientes"><div class="wrap">
<p class="clients-t">{T['clients_title']}</p>
<div class="logo-grid" style="--cols:{min(len(clients), 6)}">{tiles}</div>
</div></section>
""")

# ---------------------------------------------------------------- pie de página
c1, c2, c3 = T["foot_cols"]
f_prod = "".join(f'<a href="{wa_link(s["wa"])}" {EXT}>SAVA {s["name"]}</a>' for s in T["services"])
f_nav = "".join(f'<a href="#{a}" target="_self">{label}</a>' for a, label in T["nav"][1:])
html(f"""
<div class="foot"><div class="wrap">
<div class="foot-grid">
<div class="foot-brand"><img src="{b64('logo_blanco.png')}" alt=""><div class="foot-name">SAVA Software</div><p>{T['footer_tag']}</p>
<a href="https://savasoftware.streamlit.app" target="_self">savasoftware.streamlit.app</a></div>
<div><b>{c1}</b>{f_prod}</div>
<div><b>{c2}</b>{f_nav}</div>
<div><b>{c3}</b><a href="{WA_DEFAULT}" {EXT}>WhatsApp {PHONE_DISPLAY}</a><a href="{INSTAGRAM}" {EXT}>Instagram @{INSTAGRAM_USER}</a><a href="{TIKTOK}" {EXT}>TikTok @{TIKTOK_USER}</a></div>
</div>
<details><summary>{T['privacy_title']}</summary><p>{T['privacy']}</p></details>
<div class="copy">{T['footer_rights']}</div>
</div></div>
""")

# Contacto siempre a la mano: dos botones redondos en computador y una barra con los dos en celular.
html(f"""<div class="dock">{wa_btn(T['wa_default'], T['bar_cta'])}{ig_btn(T['hero_ig'])}</div>""")

# ---------------------------------------------------------------- animaciones y mensaje de WhatsApp (mejora progresiva)
# Si el navegador bloquea este script, la página se ve completa igual y los botones siguen funcionando.
embed(f"<script>{(ASSETS / 'fx.js').read_text(encoding='utf-8')}</script>", 1)
