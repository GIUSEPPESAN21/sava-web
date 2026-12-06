"""Página web de SAVA Software (Streamlit).

Ejecutar en local:  streamlit run app.py
Los textos están en content.py, el diseño en assets/style.css
y las animaciones en assets/fx.js.

Regla de SAVA: esta página NO muestra precios. Cada servicio explica cómo
funciona y lleva botones directos a WhatsApp e Instagram.
"""
import base64
import importlib
from pathlib import Path
from urllib.parse import quote

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

import content

importlib.reload(content)  # Streamlit Cloud: siempre usa la última versión de content.py
from content import (
    CLIENTS,
    EMAIL,
    INSTAGRAM,
    INSTAGRAM_DM,
    INSTAGRAM_USER,
    LINKEDIN_COMPANY,
    PHONE_DISPLAY,
    PHONE_TEL,
    TEXT,
    TIKTOK,
    TIKTOK_USER,
    WHATSAPP_NUMBER,
    YOUTUBE,
)

BASE = Path(__file__).parent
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
    st.markdown("\n".join(line.strip() for line in block.splitlines()), unsafe_allow_html=True)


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


def social_row(cls: str = "social-icons") -> str:
    items = [("whatsapp", WA_DEFAULT, "WhatsApp"), ("instagram", INSTAGRAM, "Instagram"),
             ("tiktok", TIKTOK, "TikTok"), ("youtube", YOUTUBE, "YouTube"), ("linkedin", LINKEDIN_COMPANY, "LinkedIn")]
    links = "".join(f'<a href="{u}" {EXT} aria-label="{n}" title="{n}">{SOCIAL_SVG[k]}</a>'
                    for k, u, n in items if u)
    return f'<div class="{cls}">{links}</div>'


ICONS = {
    "stock": '<svg viewBox="0 0 24 24"><path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/></svg>',
    "nfc": '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="11" height="12" rx="2"/><path d="M17 8.5a5 5 0 0 1 0 7M19.5 6a8.5 8.5 0 0 1 0 12"/><circle cx="8.5" cy="12" r="1.6"/></svg>',
    "setup": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M8.5 10l2.5 2.5L15.5 8"/></svg>',
    "care": '<svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5L15.5 10"/></svg>',
    "check": '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "bell": '<svg viewBox="0 0 24 24"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10.3 20a1.9 1.9 0 0 0 3.4 0"/></svg>',
    "how1": '<svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 11h7M8.5 14h4"/></svg>',
    "how2": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M10 9.5l4 2.5-4 2.5z"/></svg>',
    "how3": '<svg viewBox="0 0 24 24"><path d="M3 10.5 12 4l9 6.5V20H3z"/><path d="M9 20v-6h6v6"/></svg>',
}

html(f"<style>{(ASSETS / 'style.css').read_text(encoding='utf-8')}</style>")

# ---------------------------------------------------------------- barra superior
links = "".join(f'<a href="#{a}" target="_self">{label}</a>' for a, label in T["nav"])
lang_switch = (
    f'<a class="{"on" if lang == "es" else ""}" href="?lang=es" target="_self">ES</a>'
    f'<a class="{"on" if lang == "en" else ""}" href="?lang=en" target="_self">EN</a>'
)
html(f"""
<div class="nav"><div class="wrap">
<a class="brand" href="#inicio" target="_self"><img src="{b64('logo_blanco.png')}" alt="SAVA Software"><span class="brand-sub">Software</span></a>
<div class="links">{links}</div>
<div class="right">{social_row("social-icons nav-social")}<span class="lang">{lang_switch}</span>
<a class="btn btn-wa btn-sm" href="{WA_DEFAULT}" {EXT}>{SOCIAL_SVG['whatsapp']}<span>{T['nav_cta']}</span></a></div>
</div><div class="progress"><i></i></div></div>
""")

# ---------------------------------------------------------------- portada: logo, promesa, contacto y demo en vivo
trust = "".join(f'<span style="--i:{i}">{ICONS["check"]}{t}</span>' for i, t in enumerate(T["trust"]))
steps = "".join(f'<button type="button" class="dm-step{" on" if i == 0 else ""}" data-seek="{s}">{label}</button>'
                for i, (s, label) in enumerate(T["demo_steps"]))
html(f"""
<section class="hero hero2" id="inicio">
<div class="aurora"><i class="a1"></i><i class="a2"></i><i class="a3"></i></div>
<div class="gridlines"></div>
<div class="wrap h2-grid">
<div class="h2-copy">
<div class="lockup"><span class="glow"></span><img src="{b64('logo_blanco.png')}" alt="SAVA Software"><span class="lk-sub">Software</span></div>
<div class="eyebrow"><span class="pulse"></span>{T['hero_eyebrow']}</div>
<div class="h1">{T['hero_title']}</div>
<p class="hero-lead">{T['hero_lead']}</p>
<div class="ctas">
<a class="btn btn-wa btn-lg shine" href="{WA_DEFAULT}" {EXT}>{SOCIAL_SVG['whatsapp']}<span>{T['hero_wa']}</span></a>
<a class="btn btn-ig btn-lg" href="{INSTAGRAM}" {EXT}>{SOCIAL_SVG['instagram']}<span>{T['hero_ig']}</span></a>
</div>
<div class="trust">{trust}</div>
</div>
<div class="h2-demo" data-demo>
<div class="device">
<div class="dev-top"><i></i><i></i><i></i><span>{T['demo_label']}</span></div>
<div class="dm-video"><video src="{b64('demo_corto.mp4')}" autoplay muted loop playsinline preload="auto"></video><div class="dm-bar"><i></i></div></div>
</div>
<div class="float f1">{ICONS['bell']}<span>{T['float1']}</span></div>
<div class="float f2">{SOCIAL_SVG['whatsapp']}<span>{T['float2']}</span></div>
<div class="dm-steps chips">{steps}</div>
<p class="demo-cap">{T['demo_note']}</p>
</div>
</div>
</section>
""")

# ---------------------------------------------------------------- cómo funciona (3 pasos)
how = "".join(
    f'<div class="how-it" data-reveal style="--d:{i * .1:.1f}s"><span class="how-n">{i + 1}</span>'
    f'<span class="how-i">{ICONS[f"how{i + 1}"]}</span><b>{t}</b><p>{d}</p></div>'
    for i, (t, d) in enumerate(T["how"]))
html(f"""
<section class="sec" id="como"><div class="wrap">
<div class="head" data-reveal><div class="kicker">{T['how_kicker']}</div><div class="h2">{T['how_title']}</div></div>
<div class="how">{how}</div>
</div></section>
""")

# ---------------------------------------------------------------- servicios (sin precios: cómo funciona + WhatsApp e Instagram)
cards = ""
for i, s in enumerate(T["services"]):
    items = "".join(f"<li>{ICONS['check']}<span>{x}</span></li>" for x in s["how"])
    cards += f"""
<article class="svc-card spot svc-{s['key']}" data-reveal style="--d:{i * .08:.2f}s">
<div class="svc-top"><span class="svc-ico">{ICONS[s['key']]}</span><div><div class="svc-name"><small>SAVA</small>{s['name']}</div><span class="svc-tag">{s['tag']}</span></div></div>
<p class="svc-line">{s['line']}</p>
<ul class="svc-how">{items}</ul>
<div class="svc-ask">{T['svc_ask']} SAVA {s['name']}</div>
<div class="svc-btns">
<a class="btn btn-wa" href="{wa_link(s['wa'])}" {EXT}>{SOCIAL_SVG['whatsapp']}<span>{T['svc_wa']}</span></a>
<a class="btn btn-ig" href="{INSTAGRAM_DM}" {EXT}>{SOCIAL_SVG['instagram']}<span>{T['svc_ig']}</span></a>
</div>
</article>"""
html(f"""
<section class="sec bg2" id="servicios"><div class="wrap">
<div class="head" data-reveal><div class="kicker">{T['svc_kicker']}</div><div class="h2">{T['svc_title']}</div></div>
<div class="svc-grid">{cards}</div>
<p class="svc-note">{T['svc_note']}</p>
</div></section>
""")

# ---------------------------------------------------------------- redes: últimas publicaciones de Instagram y TikTok
html(f"""
<section class="sec social-sec" id="redes"><div class="wrap">
<div class="head" data-reveal><div class="kicker">{T['social_kicker']}</div><div class="h2">{T['social_title']}</div><p class="lead">{T['social_lead']}</p></div>
</div></section>
""")

EMBED_CSS = (
    "<style>html,body{margin:0;background:transparent;font-family:Inter,system-ui,-apple-system,sans-serif}"
    ".box{display:flex;justify-content:center}"
    ".fb{box-sizing:border-box;width:100%;max-width:540px;margin:0 auto;padding:34px 24px;border-radius:18px;text-align:center;"
    "background:linear-gradient(160deg,#0D1117,#1E232B);color:#fff;border:0}"
    ".fb img{width:84px;height:84px;border-radius:50%;border:3px solid #fff;box-shadow:0 10px 30px rgba(37,99,235,.5)}"
    ".fb b{display:block;font-size:20px;margin:14px 0 4px}.fb p{margin:0 0 18px;color:#CBD5E1;font-size:14px;line-height:1.5}"
    ".fb a{display:inline-block;padding:12px 20px;border-radius:12px;color:#fff;font-weight:800;text-decoration:none}"
    ".ig a{background:linear-gradient(135deg,#F58529,#DD2A7B 50%,#8134AF)}.tt a{background:#000;box-shadow:0 0 0 2px #25F4EE}"
    "</style>"
)


def fallback(cls: str, url: str, user: str, label: str) -> str:
    """Tarjeta que se ve mientras carga el inserto oficial (o si la red lo bloquea)."""
    return (f'<img src="{b64("icono.png")}" alt="SAVA"><b>@{user}</b><p>{T["social_lead"]}</p>'
            f'<a href="{url}" target="_blank" rel="noopener">{label}</a>')


IG_EMBED = (f'{EMBED_CSS}<div class="box"><blockquote class="instagram-media fb ig" '
            f'data-instgrm-permalink="https://www.instagram.com/{INSTAGRAM_USER}/?utm_source=ig_embed&amp;utm_campaign=loading" '
            f'data-instgrm-version="14">{fallback("ig", INSTAGRAM, INSTAGRAM_USER, T["ig_follow"])}</blockquote></div>'
            '<script async src="https://www.instagram.com/embed.js"></script>')
TT_EMBED = (f'{EMBED_CSS}<div class="box"><blockquote class="tiktok-embed fb tt" cite="{TIKTOK}" data-unique-id="{TIKTOK_USER}" '
            f'data-embed-type="creator"><section>{fallback("tt", TIKTOK, TIKTOK_USER, T["tt_follow"])}</section></blockquote></div>'
            '<script async src="https://www.tiktok.com/embed.js"></script>')

with st.container(key="redes_feed"):
    col_ig, col_tt = st.columns(2, gap="large")
    with col_ig:
        embed(IG_EMBED, 600)
        html(f'<a class="btn btn-ig feed-btn" href="{INSTAGRAM}" {EXT}>{SOCIAL_SVG["instagram"]}<span>{T["ig_follow"]} · @{INSTAGRAM_USER}</span></a>')
    with col_tt:
        embed(TT_EMBED, 600)
        html(f'<a class="btn btn-tt feed-btn" href="{TIKTOK}" {EXT}>{SOCIAL_SVG["tiktok"]}<span>{T["tt_follow"]} · @{TIKTOK_USER}</span></a>')

# ---------------------------------------------------------------- preguntas frecuentes (sin precios)
faq = "".join(f'<details class="qa" data-reveal><summary>{q}<span class="pm"></span></summary><div class="ans"><p>{a}</p></div></details>'
              for q, a in T["faq"])
html(f"""
<section class="sec" id="faq"><div class="wrap narrow">
<div class="head" data-reveal><div class="kicker">{T['faq_kicker']}</div><div class="h2">{T['faq_title']}</div></div>
<div class="faq">{faq}</div>
</div></section>
""")

# ---------------------------------------------------------------- clientes: carrusel de logos (solo autorizados)
clients = [c for c in CLIENTS if c.get("autorizado")]
if clients:
    def tile(c: dict, hidden: bool) -> str:
        extra = ' aria-hidden="true" tabindex="-1"' if hidden else ""
        return (f'<a class="lw-tile" href="{c["instagram"]}" {EXT}{extra} title="{c["name"]}">'
                f'<span class="lw-logo"><img src="{b64(c["logo"])}" alt="Logo de {c["name"]}" loading="lazy"></span>'
                f'<b>{c["name"]}</b><small>{c[lang]}</small></a>')
    # El carrusel se mueve media pista y vuelve a empezar: la segunda mitad es copia de la primera.
    # Solo la primera vuelta de logos es "real" para lectores de pantalla y teclado; las copias se ocultan.
    reps = max(2, -(-8 // len(clients)))  # cada mitad con al menos 8 logos para llenar pantallas anchas
    track = "".join(tile(c, hidden=(i >= len(clients))) for i, c in enumerate(clients * reps * 2))
    html(f"""
<section class="sec clients-sec" id="clientes"><div class="wrap">
<div class="head" data-reveal><div class="kicker">{T['clients_kicker']}</div><div class="h2">{T['clients_title']}</div><p class="lead">{T['clients_lead']}</p></div>
</div>
<div class="logo-wall" data-reveal><div class="lw-track" style="--n:{len(clients) * reps}">{track}</div></div>
</section>
""")

# ---------------------------------------------------------------- contacto: todas las opciones
cta_chips = "".join(f"<span>{c}</span>" for c in T["cta_chips"])
more = [("phone", f"tel:{PHONE_TEL}", T["cta_call"], ""), ("mail", MAIL_LINK, T["cta_mail"], ""),
        ("tiktok", TIKTOK, "TikTok", EXT), ("youtube", YOUTUBE, "YouTube", EXT), ("linkedin", LINKEDIN_COMPANY, "LinkedIn", EXT)]
more_html = "".join(f'<a class="mini" href="{u}" {ext}>{SOCIAL_SVG[k]}<span>{n}</span></a>' for k, u, n, ext in more if u)
html(f"""
<section class="cta-sec" id="contacto"><div class="wrap">
<div class="cta-box" data-reveal>
<div class="aurora soft"><i class="a1"></i><i class="a2"></i></div>
<img class="cta-bird" src="{b64('colibri_blanco.png')}" alt="">
<div class="kicker light">{T['cta_kicker']}</div>
<div class="h2">{T['cta_title']}</div>
<div class="keys cta-keys">{cta_chips}</div>
<p class="cta-lead">{T['cta_lead']}</p>
<div class="cta-btns">
<a class="big-btn wa" href="{WA_DEFAULT}" {EXT}><span class="bi">{SOCIAL_SVG['whatsapp']}</span><span class="bt"><b>{T['cta_wa']}</b><small>{T['cta_wa_sub']}</small></span><span class="ba">{ICONS['arrow']}</span></a>
<a class="big-btn ig" href="{INSTAGRAM_DM}" {EXT}><span class="bi">{SOCIAL_SVG['instagram']}</span><span class="bt"><b>{T['cta_ig']}</b><small>{T['cta_ig_sub']}</small></span><span class="ba">{ICONS['arrow']}</span></a>
</div>
<div class="cta-more"><span>{T['cta_more']}</span>{more_html}</div>
<div class="cta-foot">WhatsApp {PHONE_DISPLAY} · Instagram @{INSTAGRAM_USER} · TikTok @{TIKTOK_USER}</div>
</div>
</div></section>
""")

# ---------------------------------------------------------------- pie de página
foot_links = "".join(f'<a href="#{a}" target="_self">{label}</a>' for a, label in T["nav"])
html(f"""
<div class="foot"><div class="wrap">
<div class="row">
<div><img src="{b64('logo_blanco.png')}" alt="SAVA Software"><p>{T['footer_tag']}</p></div>
<div class="flinks">{foot_links}</div>
<div><b class="follow">{T['follow']}</b>{social_row()}
<a class="plain" href="{WA_DEFAULT}" {EXT}>WhatsApp {PHONE_DISPLAY}</a><a class="plain" href="{MAIL_LINK}">{EMAIL}</a></div>
</div>
<details><summary>{T['privacy_title']}</summary><p>{T['privacy']}</p></details>
<div class="copy">{T['footer_rights']}</div>
</div></div>
""")

html(f'<a class="wa-float" href="{WA_DEFAULT}" {EXT} aria-label="WhatsApp">{SOCIAL_SVG["whatsapp"]}</a>')

# ---------------------------------------------------------------- animaciones (mejora progresiva)
# Si el navegador bloquea este script, la página se ve completa igual: solo no hay animaciones.
embed(f"<script>{(ASSETS / 'fx.js').read_text(encoding='utf-8')}</script>", 1)
