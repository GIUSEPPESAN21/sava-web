# Humo & Grill · Imprimir los pedidos en la tiquetera

Página: `https://savasoftware.streamlit.app/~/+/app/static/humogrill-comandas.html`
(uso interno del local; no está enlazada desde la web de clientes y no aparece en Google).

Impresora del local: **DigitalPOS DIG-E200I** (fabricada por Gainscha), térmica de 80 mm,
USB + LAN, 200 mm/s, con puerto para cajón monedero.

## Cómo funciona

1. El cliente arma su pedido en `humogrill.html` y lo manda por WhatsApp.
2. En el computador del local, el cajero copia el mensaje (Ctrl+C) y lo pega (Ctrl+V)
   en la página de comandas.
3. La página lee el pedido, recalcula cada precio con la carta y arma el ticket de 80 mm:
   número de comanda del día, hora de Bogotá, **MESA N / DOMICILIO / RECOGER** en grande,
   productos con acompañamiento, nota en recuadro, total y estado del pago
   (`PAGO: POR ACORDAR` o `PAGADO CON BRE-B · VERIFICAR COMPROBANTE`).
4. **Precios blindados.** El ticket nunca usa un precio escrito en el mensaje: cada precio y el
   total salen de la carta oficial que está dentro de la página. Si el cliente cambió un precio
   o el total en el chat, se ignora y el ticket lo imprime con «OJO:». Un plato que no está en
   la carta sale «SIN PRECIO» y no suma.
   Los pedidos a **domicilio** suman $ 4.000 fijos (línea «Domicilio» en el ticket); mesa y
   recoger no pagan domicilio. Si el mensaje trae otro valor de domicilio, se ignora.
   Cada pedido de la web trae un **código de verificación** (ej. `HG-AV0BL0`) calculado con los
   productos, cantidades y total. Si coincide, el ticket dice «✓ PEDIDO VERIFICADO»; si alguien
   editó el mensaje, dice «⚠ REVISAR: MENSAJE EDITADO». Si el cliente dice que ya pagó, el ticket
   dice cuánto debe haber llegado a Bold (el total de la carta).
5. Opción de 2 copias: caja (con precios) y cocina (sin precios, letra más grande).
6. Si se pega otra vez el mismo pedido en menos de 20 minutos, sale como REIMPRESIÓN con el
   mismo número. Si de verdad es otro pedido igual, hay un botón para darle número nuevo.

Nada sale del navegador: no hay servidor ni base de datos. En el computador solo quedan
guardados el número de comanda del día y los ajustes (copias, imprimir al pegar).

## Instalación en el computador del local (una sola vez, ~15 minutos)

1. **Driver de Windows.** Instalar el driver que trae la impresora (CD o enlace del vendedor
   DigitalPOS). Si no aparece, usar el driver de Gainscha/Gprinter para impresoras de 80 mm.
   Conectar por USB (lo más simple) o por red (LAN, configurando la IP de la impresora en el
   puerto del driver).
2. En *Configuración → Impresoras*, dejar la DIG-E200I como **impresora predeterminada**.
3. En *Preferencias de impresión* del driver: papel de **80 mm (rollo)** y **corte al final
   del documento**. Si al imprimir bota mucho papel en blanco, elegir el tamaño de rollo más
   corto que ofrezca el driver o activar la opción de reducir papel en blanco (el nombre exacto
   cambia según el driver).
4. Abrir la página en Chrome y pulsar **Configurar la tiquetera → Imprimir ticket de prueba**.
   En la ventana de impresión: destino la DIG-E200I, márgenes **Ninguno**, sin
   **encabezados y pies de página**. Imprimir.
5. **Imprimir sin ventana (recomendado).** Crear un acceso directo en el escritorio con este
   destino (una sola línea):

   ```
   "C:\Program Files\Google\Chrome\Application\chrome.exe" --user-data-dir="C:\HumoGrill\chrome-comandas" --kiosk-printing --app=https://savasoftware.streamlit.app/~/+/app/static/humogrill-comandas.html
   ```

   Nombre del acceso directo: «Comandas Humo & Grill». Con `--kiosk-printing` Chrome imprime
   directo en la impresora predeterminada, sin preguntar. El `--user-data-dir` aparte hace que
   funcione aunque haya otras ventanas de Chrome abiertas (el WhatsApp Web puede seguir en
   el Chrome normal).
6. En la página, marcar **Imprimir apenas pegue el pedido**. Desde ese momento: copiar en
   WhatsApp → pegar en Comandas → sale el ticket.

## Si algo falla

| Problema | Qué hacer |
|---|---|
| Sale la ventana de impresión | Abrir la página con el acceso directo del paso 5, no desde Chrome normal. |
| El ticket sale cortado a los lados | En el driver, papel de 80 mm; en Chrome, márgenes «Ninguno». |
| Imprime en otra impresora | La DIG-E200I debe ser la predeterminada de Windows. |
| «No encontré un pedido en ese texto» | Copiar el mensaje completo del cliente, desde «Hola Humo & Grill». |
| Pedido escrito a mano por el cliente | Se imprime el texto tal cual como «PEDIDO ESCRITO POR EL CLIENTE». |

## Pendiente / posibles mejoras

- Probar en el equipo real: ancho útil, corte y consumo de papel con el driver instalado.
- Abrir el cajón monedero al imprimir: se configura en el driver (opción de cajón al imprimir),
  no desde la página.
- Imprimir por red (ESC/POS, puerto 9100) sin driver requiere un programa pequeño instalado en
  el computador; un navegador no puede hablar directo con la impresora por LAN.

Soporte: SAVA Software · WhatsApp 322 207 4527.
