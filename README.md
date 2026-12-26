# SAVA Software · Página web

Página web de SAVA Software («SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer»), hecha en Streamlit, en español e inglés (`?lang=es` / `?lang=en`).

**Productos:** SAVA Stock (inventario y ventas, con SAVA Basic como plan de entrada), SAVA Setup (instalación y capacitación), SAVA Care (soporte y mejoras) y SAVA NFC (etiqueta que abre la página web del negocio, con pago Bre-B). SAVA Flow ya no hace parte del portafolio.

## Estructura

| Archivo | Para qué sirve |
|---|---|
| `app.py` | Diseño de la página: portada con «¿Qué negocio tienes?», cambio Hoy / Con SAVA, planes, cómo trabajamos, dudas, contacto y clientes |
| `promo.py` | Vigencia de las promociones (hora de Colombia). El porcentaje y la fecha están en `content.py` |
| `content.py` | Todos los textos en español e inglés: servicios, preguntas, mensajes de WhatsApp y datos de contacto |
| `assets/style.css` | Colores de marca, tipografía (Poppins e Inter), animaciones y diseño para celular |
| `assets/fx.js` | Lo que avanza solo mientras se ve (negocios, Hoy / Con SAVA y dudas, con pausa) y la cuenta regresiva de la promoción (si se bloquea, la página se ve completa y los botones funcionan igual) |
| `assets/` | Logos e ícono |

## Web de Humo & Grill

`static/humogrill.html` es la web del restaurante Humo & Grill (carta oficial completa, pedido por WhatsApp al 317 838 5671 y pago con Bre-B). Se ve en `https://savasoftware.streamlit.app/~/+/app/static/humogrill.html`. La llave Bre-B va en `data-llave` del `<main>`: mientras esté vacía, la sección de pago no aparece. Después de editar el script, corre `python tools/actualizar_csp.py static/humogrill.html`.

## Chip «todo en un solo toque» (plantilla)

`static/chip-todo-en-uno-demo.html` es la página que abre el chip NFC de la mesa: **Menú, Pagar con Bre-B, Tarjeta de puntos (SAVA Fidelización), Wi-Fi por QR y Buzón de sugerencias**, con una barra abajo para llegar a cada parte con un toque. La demo usa un negocio inventado («Café Demo SAVA»), la llave `@LLAVE-DEMO` y el WhatsApp de SAVA. Se ve en `https://savasoftware.streamlit.app/~/+/app/static/chip-todo-en-uno-demo.html`.

Página para un cliente nuevo:

1. Copia el archivo como `static/chip-<cliente>.html`.
2. Cambia **solo** el bloque `DATOS DEL NEGOCIO` (JSON al comienzo): nombre, frase, dirección, llave Bre-B, entidad, titular, WhatsApp del local, enlace de puntos (`?n=<enlace>` de SAVA Fidelización), red y clave del Wi-Fi de invitados (nunca la red interna: la clave se ve en la mesa) y la carta. Cambia el color en `--acento` al comienzo del `<style>`. Quita «Demo de SAVA Software» y el pie de demo. El JSON no lleva `</`.
3. Agrega la página a `PAGINAS` en `tools/tarjeta_sava.py` (color y texto de WhatsApp), corre `python tools/tarjeta_sava.py` y `python tools/actualizar_csp.py static/chip-<cliente>.html` (el JSON no cambia la CSP; el código sí).
4. Agrega su prueba en `tests/` copiando `tests/test_chip_todo_en_uno.py` y cambiando los datos de demo por los del cliente.
5. Agrega su URL a la prueba diaria de páginas: la lista está en `tools/despertar_apps.py`. La demo **no** va en esa lista.

## Contacto

**Regla de SAVA: la web no muestra precios.** Los botones llevan a WhatsApp (con el mensaje ya escrito) y al chat de Instagram de @savasoftware; la cotización se envía por WhatsApp. La sección **Contacto** reúne todas las opciones: WhatsApp, Instagram, llamada, correo, TikTok, YouTube y LinkedIn. Los colores son los del portal de pago de SAVA: grafito y un solo azul oscuro (#1D4ED8). El verde lleno se reserva para los botones de WhatsApp y el degradado morado, rosado y naranja para los de Instagram. La portada es general (frase, lema y lo que hacemos). Después van el chip **SAVA NFC** (`nfc_steps`) y el programa de inventario (`inv_steps`), cada uno con una escena de tres pasos. La promoción del 15 % es solo de inventario. Los negocios (`biz`) muestran qué les sirve (`fits`) y abren WhatsApp con los datos del local por completar; `value` completa el mensaje. El tiempo de cada escena está en `data-auto` (milisegundos) en `app.py`. En celular, `zoom` en `assets/style.css` aleja toda la vista.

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
