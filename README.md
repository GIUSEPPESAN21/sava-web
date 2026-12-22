# SAVA Software · Página web

Página web de SAVA Software («SAVA lleva la tecnología a tu negocio para hacerlo crecer»), hecha en Streamlit, en español e inglés (`?lang=es` / `?lang=en`).

**Productos:** SAVA Stock (inventario y ventas, con SAVA Basic como plan de entrada), SAVA Setup (instalación y capacitación), SAVA Care (soporte y mejoras) y SAVA NFC (etiqueta que abre la página web del negocio, con pago Bre-B). SAVA Flow ya no hace parte del portafolio.

## Estructura

| Archivo | Para qué sirve |
|---|---|
| `app.py` | Diseño de la página: portada con «¿Qué negocio tienes?», cambio Hoy / Con SAVA, productos para probar, cómo trabajamos, planes, dudas, contacto y clientes |
| `promo.py` | Vigencia de las promociones (hora de Colombia). El porcentaje y la fecha están en `content.py` |
| `content.py` | Todos los textos en español e inglés: servicios, preguntas, mensajes de WhatsApp y datos de contacto |
| `assets/style.css` | Colores de marca, tipografía (Poppins e Inter), animaciones y diseño para celular |
| `assets/fx.js` | Lo que responde al tocar: negocios, Hoy / Con SAVA, productos, planes, dudas, cuenta regresiva de la promoción y «arma tu mensaje» de WhatsApp (si se bloquea, la página se ve completa y los botones funcionan igual) |
| `assets/` | Logos e ícono |

## Web de Humo & Grill

`static/humogrill.html` es la web del restaurante Humo & Grill (carta oficial completa, pedido por WhatsApp al 317 838 5671 y pago con Bre-B). Se ve en `https://savasoftware.streamlit.app/~/+/app/static/humogrill.html`. La llave Bre-B va en `data-llave` del `<main>`: mientras esté vacía, la sección de pago no aparece. Después de editar el script, corre `python tools/actualizar_csp.py static/humogrill.html`.

## Contacto

**Regla de SAVA: la web no muestra precios.** Cada servicio explica cómo funciona y lleva botones a WhatsApp (con el mensaje ya escrito) y al chat de Instagram de @savasoftware; la cotización se envía por WhatsApp. La sección **Contacto** reúne todas las opciones: WhatsApp, Instagram, llamada, correo, TikTok, YouTube y LinkedIn. En ella, el visitante toca sus respuestas (negocio, ciudad, necesidad y día de visita) y el mensaje de WhatsApp se escribe solo. Los colores son los del portal de pago de SAVA: grafito y un solo azul oscuro (#1D4ED8). El verde lleno se reserva para los botones de WhatsApp y el degradado morado, rosado y naranja para los de Instagram. Los negocios de la portada (`biz`) van en el mismo orden que la primera pregunta de contacto, porque tocar uno la responde.

## Probar en tu computador

Pruebas automáticas (carga de la página, que no haya precios, contacto en cada servicio y redes): `pip install pytest` y luego `python -m pytest -q`. GitHub las corre solo en cada cambio (`.github/workflows/ci.yml`), incluidas las de navegador de las comandas de Humo & Grill.

## Robot que mantiene activas las apps

`.github/workflows/mantener-activas.yml` abre cada hora las apps de Streamlit y verifica las páginas de pago, las demos y las comandas. Como GitHub salta muchas corridas programadas, un servicio externo lo dispara cada hora: ver `docs/robot-externo.md`.


```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar en Streamlit Community Cloud

1. Entra a https://share.streamlit.io con tu cuenta de GitHub.
2. Pulsa **Create app**, elige este repositorio, la rama `main` y el archivo `app.py`.
3. En **App URL** escribe un nombre corto, por ejemplo `savasoftware`, y pulsa **Deploy**.

## Redes sociales

Pega los enlaces en `content.py` (`TIKTOK`, `YOUTUBE`, `INSTAGRAM`). Los enlaces aparecen solos en la sección de contacto.

---

## English

SAVA Software website built with Streamlit, in Spanish and English. Run locally with `pip install -r requirements.txt` and `streamlit run app.py`. To deploy, create an app at https://share.streamlit.io pointing to this repo, branch `main`, file `app.py`. Contact goes straight to WhatsApp and Instagram.
