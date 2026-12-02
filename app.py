"""Página web de SAVA Software (Streamlit).

Ejecutar en local:  streamlit run app.py
Los textos y precios están en content.py, el diseño en assets/style.css
y las animaciones y el cotizador en assets/fx.js.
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
from content import (EMAIL, INSTAGRAM, INSTAGRAM_DM, LINKEDIN_COMPANY, PHONE_DISPLAY, PRICES, TEXT,  # noqa: E402
                     TIKTOK, WHATSAPP_NUMBER, YOUTUBE)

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


def cop(n: int) -> str:
    """Pesos colombianos: $950.000 en español y $950,000 en inglés."""
    txt = f"{n:,}"
    return "$" + (txt.replace(",", ".") if lang == "es" else txt)


def money(n: int, size: str = "") -> str:
    return f'<span class="money {size}">{cop(n)}<span class="code">COP</span></span>'


def wa_link(text: str) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(text)}"


WA_DEFAULT = wa_link(T["wa_default"])
care_m = cop(PRICES["care"])

SOCIAL_SVG = {
    "whatsapp": '<svg viewBox="0 0 24 24"><path d="M20.5 3.5A11 11 0 0 0 3.2 17.1L2 22l5-1.3A11 11 0 0 0 20.5 3.5zM12 20.1a9 9 0 0 1-4.6-1.3l-.3-.2-3 .8.8-2.9-.2-.3A9 9 0 1 1 12 20.1zm5-6.7c-.3-.1-1.6-.8-1.9-.9-.3-.1-.4-.1-.6.1l-.9 1.1c-.2.2-.3.2-.6.1a7.4 7.4 0 0 1-3.7-3.2c-.3-.5.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-2c-.2-.5-.4-.5-.6-.5h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.6-.6 1.8-1.3.2-.6.2-1.2.2-1.3-.1-.1-.2-.2-.5-.3z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.7 4.8 6.1V21h-4v-5.4c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H9z"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24"><path d="M16.6 2h-3.4v13.4a2.9 2.9 0 1 1-2-2.8V9.1a6.3 6.3 0 1 0 5.4 6.3V8.6a8 8 0 0 0 4.4 1.3V6.5a4.5 4.5 0 0 1-4.4-4.5z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24"><path fill-rule="evenodd" d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM12 2c-2.7 0-3 0-4.1.1C4.2 2.3 2.3 4.2 2.1 7.9 2 9 2 9.3 2 12s0 3 .1 4.1c.2 3.7 2.1 5.6 5.8 5.8 1.1.1 1.4.1 4.1.1s3 0 4.1-.1c3.7-.2 5.6-2.1 5.8-5.8.1-1.1.1-1.4.1-4.1s0-3-.1-4.1c-.2-3.7-2.1-5.6-5.8-5.8C15 2 14.7 2 12 2z"/></svg>',
}


def social_row(cls: str = "social-icons") -> str:
    items = [("whatsapp", WA_DEFAULT, "WhatsApp"), ("instagram", INSTAGRAM, "Instagram"),
             ("tiktok", TIKTOK, "TikTok"), ("youtube", YOUTUBE, "YouTube"), ("linkedin", LINKEDIN_COMPANY, "LinkedIn")]
    links = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{SOCIAL_SVG[k]}</a>'
                    for k, u, n in items if u)
    return f'<div class="{cls}">{links}</div>'


ICONS = {
    "stock": '<svg viewBox="0 0 24 24"><path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/></svg>',
    "basic": '<svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
    "nfc": '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="11" height="12" rx="2"/><path d="M17 8.5a5 5 0 0 1 0 7M19.5 6a8.5 8.5 0 0 1 0 12"/><circle cx="8.5" cy="12" r="1.6"/></svg>',
    "setup": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M8.5 10l2.5 2.5L15.5 8"/></svg>',
    "care": '<svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5L15.5 10"/></svg>',
    "bell": '<svg viewBox="0 0 24 24"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10.3 20a1.9 1.9 0 0 0 3.4 0"/></svg>',
    "chat": '<svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 11h7M8.5 14h4"/></svg>',
    "brush": '<svg viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 0 18c1 0 1.6-.8 1.6-1.6 0-.5-.2-.8-.4-1.1-.3-.3-.4-.7-.4-1.1 0-.9.7-1.6 1.6-1.6H16a5 5 0 0 0 5-5c0-4.3-4-7.6-9-7.6z"/><circle cx="7.5" cy="11.5" r="1"/><circle cx="10.5" cy="7.5" r="1"/><circle cx="15.5" cy="8.5" r="1"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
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
<a class="brand" href="#inicio" target="_self"><img src="{b64('logo_blanco.png')}" alt="SAVA Software"></a>
<div class="links">{links}</div>
<div class="right">{social_row("social-icons nav-social")}<span class="lang">{lang_switch}</span>
<a class="btn btn-blue btn-sm shine" href="#contacto" target="_self"><span class="long">{T['nav_cta']}</span><span class="short">{T['nav_cta_short']}</span></a></div>
</div><div class="progress"><i></i></div></div>
""")


# ---------------------------------------------------------------- portada
def stat_value(v) -> str:
    if isinstance(v, str):
        n = PRICES[v]
        return f'<b data-count="{n}" data-prefix="$" data-locale="{T["calc"]["locale"]}">{cop(n)}</b>'
    return f'<b data-count="{v}">{v}</b>'


stats = "".join(f'<div class="stat">{stat_value(v)}<em>{suf}</em><span>{t}</span></div>' for v, suf, t in T["stats"])
chips = "".join(f'<span style="--i:{i}">{k}</span>' for i, k in enumerate(T["hero_sub"]))
words = "".join(f"<span>{w}</span><i>✦</i>" for w in T["marquee"])
html(f"""
<section class="hero" id="inicio">
<div class="aurora"><i class="a1"></i><i class="a2"></i><i class="a3"></i></div>
<div class="gridlines"></div>
<div class="wrap">
<div class="emblem"><span class="halo"></span><span class="ring r1"></span><span class="ring r2"></span><img src="{b64('colibri_blanco.png')}" alt="SAVA"></div>
<div class="eyebrow"><span class="pulse"></span>{T['hero_eyebrow']}</div>
<div class="h1">{T['hero_title']}</div>
<p class="hero-lead">{T['hero_lead']}</p>
<div class="keys hero-keys">{chips}</div>
<div class="ctas">
<a class="btn btn-blue btn-lg shine" href="#contacto" target="_self">{T['hero_cta1']} <span class="arr">→</span></a>
<a class="btn btn-ghost btn-lg" href="#oferta" target="_self">{T['hero_cta2']}</a>
</div>
<div class="stats">{stats}</div>
</div>
<div class="marquee"><div class="track">{words}{words}</div></div>
</section>
""")

# ---------------------------------------------------------------- oferta principal: SAVA Stock + SAVA NFC (tarjetas simétricas)
half = cop(PRICES["subscription"] // 2)
stock_price_txt = f'{cop(PRICES["subscription"])} + {care_m}{T["per_month"]} {T["care_months"]}'
nfc_wa = wa_link(T["nfc_wa"])


def ul(items):
    return "".join(f"<li>{x}</li>" for x in items)


alt_price = {"basic": PRICES["basic"], "license": PRICES["license"], "setup": PRICES["setup"]}
alts = ""
for i, (k, name, sub, items) in enumerate(T["alt"]):
    items = [x.format(y1=cop(PRICES["basic"] + content.CARE_MONTHS * PRICES["care"])) for x in items]
    pre = f'<em>{T["alt_from"]}</em> ' if k == "basic" else ""
    alts += (f'<a class="alt-it" data-reveal style="--d:{i * 0.08:.2f}s" href="{wa_link(T["alt_wa"].format(name=name, price=cop(alt_price[k])))}" target="_blank" rel="noopener">'
             f'<span class="alt-n">{name}</span><span class="alt-s">{sub}</span><span class="alt-p">{pre}{cop(alt_price[k])}</span>'
             f'<ul>{ul(items)}</ul></a>')

html(f"""
<section class="sec bg2" id="oferta"><div class="wrap">
<div class="head" data-reveal><div class="kicker">{T['offer_kicker']}</div><div class="h2">{T['offer_title']}</div></div>
<div class="offer">
<div class="of-card of-stock spot" data-reveal>
<div class="of-top"><span class="of-badge">{T['stock_badge']}</span><span class="of-ico">{ICONS['stock']}</span></div>
<div class="of-name"><small>SAVA</small>Stock</div>
<div class="of-fit">{T['stock_fit']}</div>
<div class="of-price">{money(PRICES['subscription'], 'xl')}</div>
<div class="of-plus">+ SAVA Care {care_m}{T['per_month']} {T['care_months']}</div>
<div class="of-pay">{T['stock_pay'].format(half=half)}</div>
<ul class="of-list">{ul(T['stock_items'])}</ul>
<div class="of-y1"><small>{T['year1']}</small><b>{cop(PRICES['subscription'] + content.CARE_MONTHS * PRICES['care'])}<span class="code">COP</span></b></div>
<div class="of-btns">
<a class="btn btn-white shine" href="{wa_link(T['stock_wa'].format(price=stock_price_txt))}" target="_blank" rel="noopener">{T['stock_cta']}</a>
<a class="btn btn-ghost-w" href="#demo" target="_self">{T['demo_cta']}</a>
</div>
</div>
<div class="of-card of-nfc spot" id="nfc" data-reveal style="--d:.1s">
<div class="of-top"><span class="of-badge green">{T['nfc_badge']}</span><span class="of-ico">{ICONS['nfc']}</span></div>
<div class="of-name"><small>SAVA</small>NFC</div>
<div class="of-fit">{T['nfc_fit']}</div>
<div class="of-price green">{money(PRICES['nfc2'], 'xl')}</div>
<div class="of-plus">{T['nfc_plus']}</div>
<div class="of-pay">{T['nfc_title']}</div>
<ul class="of-list">{ul(T['nfc_items'])}</ul>
<div class="of-y1"><small>{T['nfc_total']}</small><b>{cop(PRICES['nfc'])}<span class="code">COP c/u</span></b></div>
<div class="of-btns">
<a class="btn btn-ig" href="{INSTAGRAM}" target="_blank" rel="noopener">{SOCIAL_SVG['instagram']}<span>{T['nfc_follow']}</span></a>
<a class="btn btn-wa" href="{nfc_wa}" target="_blank" rel="noopener">{SOCIAL_SVG['whatsapp']}<span>{T['nfc_order']}</span></a>
</div>
</div>
</div>
<div class="alts-t">{T['alt_title']}</div><div class="alts">{alts}</div>
<p class="price-note">{T['care_line'].format(care=care_m)} {T['price_note']}</p>
</div></section>
""")

# ---------------------------------------------------------------- demo interactiva (video centrado + 4 pasos iguales)
steps_html = "".join(
    f'<button type="button" class="dm-step{" on" if i == 0 else ""}" data-seek="{t}">'
    f'<img src="{b64(f"demo_{img}.jpg")}" alt="{ttl}" loading="lazy"><span class="dm-t"><b>{ttl}</b><small>{d}</small></span></button>'
    for i, (t, img, ttl, d) in enumerate(T["demo_steps"]))
html(f"""
<section class="sec dark" id="demo"><div class="aurora soft"><i class="a1"></i><i class="a2"></i></div><div class="wrap">
<div class="head" data-reveal><div class="kicker">{T['demo_kicker']}</div><div class="h2">{T['demo_title']}</div><p class="lead">{T['demo_lead']}</p></div>
<div class="dm" data-demo data-reveal>
<div class="dm-video"><video src="{b64('demo_corto.mp4')}" autoplay muted loop playsinline preload="auto"></video><div class="dm-bar"><i></i></div></div>
<div class="dm-steps">{steps_html}</div>
</div>
<p class="demo-cap">{T['demo_note']}</p>
</div></section>
""")

# ---------------------------------------------------------------- preguntas frecuentes
faq = ""
for q, a in [T["faq"][i] for i in (0, 1, 5, 7)]:  # solo las 4 preguntas clave
    a = a.format(sub=cop(PRICES["subscription"]), care=care_m, lic=cop(PRICES["license"]), basic=cop(PRICES["basic"]),
                 nfc=cop(PRICES["nfc"]), nfc2=cop(PRICES["nfc2"]))
    faq += f'<details class="qa" data-reveal><summary>{q}<span class="pm"></span></summary><div class="ans"><p>{a}</p></div></details>'
html(f"""
<section class="sec" id="faq"><div class="wrap narrow">
<div class="head" data-reveal><div class="kicker">{T['faq_kicker']}</div><div class="h2">{T['faq_title']}</div></div>
<div class="faq">{faq}</div>
</div></section>
""")

# ---------------------------------------------------------------- agenda tu diagnóstico (WhatsApp e Instagram)
cta_chips = "".join(f"<span>{c}</span>" for c in T["cta_chips"])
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
<a class="big-btn wa" href="{WA_DEFAULT}" target="_blank" rel="noopener"><span class="bi">{SOCIAL_SVG['whatsapp']}</span><span class="bt"><b>{T['cta_wa']}</b><small>{T['cta_wa_sub']}</small></span><span class="ba">{ICONS['arrow']}</span></a>
<a class="big-btn ig" href="{INSTAGRAM_DM}" target="_blank" rel="noopener"><span class="bi">{SOCIAL_SVG['instagram']}</span><span class="bt"><b>{T['cta_ig']}</b><small>{T['cta_ig_sub']}</small></span><span class="ba">{ICONS['arrow']}</span></a>
</div>
<div class="cta-foot">WhatsApp {PHONE_DISPLAY} · Instagram @{content.INSTAGRAM_USER}</div>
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
<a class="plain" href="{WA_DEFAULT}" target="_blank">WhatsApp {PHONE_DISPLAY}</a><a class="plain" href="mailto:{EMAIL}">{EMAIL}</a></div>
</div>
<details><summary>{T['privacy_title']}</summary><p>{T['privacy']}</p></details>
<div class="copy">{T['footer_rights']}</div>
</div></div>
""")

html(f'<a class="wa-float" href="{WA_DEFAULT}" target="_blank" rel="noopener" aria-label="WhatsApp">{SOCIAL_SVG["whatsapp"]}</a>')

# ---------------------------------------------------------------- animaciones y cotizador (mejora progresiva)
# Si el navegador bloquea este script, la página se ve completa igual: solo no hay animaciones ni cálculo en vivo.
components.html(f"<script>{(ASSETS / 'fx.js').read_text(encoding='utf-8')}</script>", height=0)
