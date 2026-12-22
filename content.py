"""Textos de la página de SAVA Software en español (es) e inglés (en).

Para cambiar un texto, edítalo aquí; app.py solo se encarga del diseño.
Los títulos se escriben como una frase normal: solo la primera letra en mayúscula.

Regla de SAVA (dic-2026): la web NO muestra precios. Cada servicio explica cómo
funciona y ofrece contacto directo por WhatsApp e Instagram; la cotización se
envía por WhatsApp.
"""

from datetime import date

WHATSAPP_NUMBER = "573222074527"
EMAIL = "joseph.sanchez@uniminuto.edu.co"
PHONE_DISPLAY = "+57 322 207 4527"
PHONE_TEL = "+573222074527"
LINKEDIN_COMPANY = "https://www.linkedin.com/company/savasoftware/"
# Redes sociales: pega aquí el enlace de cada perfil. Si queda vacío, el botón no aparece.
TIKTOK = "https://www.tiktok.com/@sava_soft"
TIKTOK_USER = "sava_soft"
YOUTUBE = "https://www.youtube.com/@Giuseppe_san"
INSTAGRAM = "https://www.instagram.com/savasoftware"
INSTAGRAM_USER = "savasoftware"
# Abre directamente el chat de Instagram con @savasoftware (Instagram no permite dejar el texto escrito).
INSTAGRAM_DM = "https://ig.me/m/savasoftware"
SITE_URL = "https://savasoftware.streamlit.app"


# Negocios que trabajan con SAVA (franja de logos, al final de la página).
# Regla: solo aparecen los que tengan autorizacion escrita del dueño (autorizado=True).
# hace_es / hace_en: lo que SAVA hizo para ese negocio (Estrategia e Identidad 2026, sección 5.5).
# Para quitar uno, pon autorizado=False; para agregar uno, suma una línea y su logo en assets/clientes/.
CLIENTS = [
    {"name": "Ola Tata", "logo": "clientes/olatata.jpg", "instagram": "https://www.instagram.com/olatata_1",
     "es": "Bolsos y accesorios · Buga y Tuluá", "en": "Bags and accessories · Buga and Tuluá", "hace_es": "Programa de inventario y ventas", "hace_en": "Inventory and sales software",
     "autorizado": True},
    {"name": "Apple CellPro", "logo": "clientes/applecellpro.png", "instagram": "https://www.instagram.com/applecellpro",
     "es": "Celulares y servicio técnico · Buga", "en": "Phones and repairs · Buga", "hace_es": "Página de pagos con Bre-B", "hace_en": "Bre-B payment page",
     "autorizado": True},
    {"name": "Buga Accesorios", "logo": "clientes/bugaaccesorios.png", "instagram": "https://www.instagram.com/bugaaccesorios",
     "es": "Accesorios y servicio técnico · Buga", "en": "Accessories and repairs · Buga", "hace_es": "Página de pagos con Bre-B", "hace_en": "Bre-B payment page",
     "autorizado": True},
    {"name": "NuwandaPlay", "logo": "clientes/nuwandaplay.jpg", "instagram": "https://www.instagram.com/nuwandaplay",
     "es": "Figuras y videojuegos · Buga", "en": "Figures and video games · Buga", "hace_es": "Página de pagos con Bre-B", "hace_en": "Bre-B payment page",
     "autorizado": True},
    {"name": "Forro Motos", "logo": "clientes/forromotos.png", "instagram": "https://www.instagram.com/forro_motos_",
     "es": "Tapizados de motocicleta · Buga", "en": "Motorcycle upholstery · Buga", "hace_es": "Página de pagos con Bre-B", "hace_en": "Bre-B payment page",
     "autorizado": True},
    {"name": "Humo & Grill", "logo": "clientes/humogrill.png", "instagram": "https://www.instagram.com/humogrill09",
     "es": "Ahumados y parrilla · Buga", "en": "Smokehouse and grill · Buga", "hace_es": "Carta web con pedidos por WhatsApp", "hace_en": "Web menu with WhatsApp orders",
     "autorizado": True},
]

# Demos públicas (prototipos, no implican relación comercial ni autorización de marca).
# Mantener URLs canónicas junto al contenido; no incluirlas en CLIENTS sin permiso escrito.
LOCAL_DEMOS = [
    {"name": "Red Wings", "slug": "demo-redwings.html",
     "url": "https://savasoftware.streamlit.app/~/+/app/static/demo-redwings.html",
     "instagram": "https://www.instagram.com/redwingsbga/", "location": "Buga",
     "accent": "#b8271c", "logo": "redwings-logo.png", "menu": "ejemplo"},
    {"name": "Café Cero", "slug": "demo-cafe-cero.html",
     "url": "https://savasoftware.streamlit.app/~/+/app/static/demo-cafe-cero.html",
     "instagram": "https://www.instagram.com/cafe.cerobuga/", "location": "Calle 0 sur con Carrera 6 esquina, Buga",
     "accent": "#6b4a3a", "logo": "cafecero-logo.png", "menu": "no-aplica"},
    {"name": "The Cheese House", "slug": "demo-cheese-house.html",
     "url": "https://savasoftware.streamlit.app/~/+/app/static/demo-cheese-house.html",
     "instagram": "https://www.instagram.com/the_cheese_house_losquesudos/", "location": "",
     "accent": "#ffd21f", "logo": "cheesehouse-logo.png", "menu": "no-aplica"},
    {"name": "ZonaTech", "slug": "demo-zonatech.html",
     "url": "https://savasoftware.streamlit.app/~/+/app/static/demo-zonatech.html",
     "instagram": "https://www.instagram.com/zona_tech.co/", "location": "Cra. 9 #20-83, Buga",
     "accent": "#ffd21a", "logo": "zonatech-logo.webp", "menu": "ejemplo"},
]


# Promoción de los programas de inventario (aprobada por Joseph el 22 dic 2026). La web muestra el
# porcentaje, nunca precios. Se oculta sola después de PROMO_HASTA (hora de Colombia).
PROMO_PCT = 15
PROMO_HASTA = date(2026, 12, 31)


TEXT = {
    "es": {
        "page_title": "SAVA Software | Chip NFC, inventario y ventas para negocios de Buga, Tuluá y Cali",
        "nav": [("nfc", "Chip NFC"), ("inventario", "Inventario"), ("planes", "Planes"),
                ("faq", "Preguntas"), ("clientes", "Clientes")],
        "nav_cta": "Agendar diagnóstico",
        "menu": "Menú",
        "pause": "Pausar", "play": "Reproducir",
        "wa_default": "Hola SAVA, quiero mi diagnóstico gratis de 30 min. Mi negocio y ciudad: ",
        "mail_subject": "Diagnóstico gratis · SAVA Software",
        "mail_body": "Hola SAVA, quiero mi diagnóstico gratis de 30 min.\n\nMi negocio y ciudad: \nTeléfono: ",
        # Portada
        "hero_lema": "SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer",
        "hero_title": "Tu negocio,<br><em>bajo control.</em>",
        "hero_lead": "Cobra con un toque, controla tu inventario y sabe cada día cómo va tu negocio.",
        "hero_wa": "Agendar diagnóstico gratis",
        "hero_ig": "Instagram",
        "hero_note": "30 minutos, en tu negocio y sin compromiso.",
        # Lo que hacemos: dos servicios que llevan a su sección, y Setup y Care en una línea
        "offer": [("nfc", "nfc", "Chip NFC", "Te pagan, te escriben y te siguen con solo acercar el celular."),
                  ("stock", "inventario", "Inventario y ventas", "Sabes qué tienes, qué vendes y qué debes pedir.")],
        "offer_go": "Ver cómo funciona",
        "offer_more": "Con instalación SAVA Setup y soporte SAVA Care.",
        # Chip NFC: sección corta, solo con su escena de tres pasos
        "nfc_cta": "Quiero mi chip NFC",
        "nfc_wa": "Hola SAVA, quiero mi chip NFC con la página de mi negocio y pago Bre-B. Mi negocio y ciudad: ",
        "nfc_steps": ["Acerca el celular", "Se abre tu página", "Te paga desde su banco"],
        "nfc_mock": {"stand": "Acerca tu celular aquí", "wait": "Acerca el celular", "biz": "Tu negocio", "pay": "Paga con Bre-B", "key": "@tunegocio",
                     "copy": "Copiar llave", "copied": "Copiada", "sheet": "Abre su banco, pega la llave y te paga", "alt": "Ejemplo: un celular se acerca al chip, se abre la página del negocio y el cliente copia la llave Bre-B"},
        "nfc_title": "Te pagan con solo acercar el celular",
        "nfc_lead": "El chip SAVA NFC abre la página de tu negocio, con tu logo, tu llave Bre-B, tu WhatsApp y tus redes. Tu cliente no descarga nada.",
        "nfc_note": "Funciona con los celulares que tienen NFC.",
        # Inventario: sección corta con su escena de tres pasos (los datos son de ejemplo)
        "inv_title": "Vendes y el inventario se cuenta solo",
        "inv_lead": "SAVA Stock es tu programa de inventario y ventas, con tu logo y tus colores, para el computador y el celular.",
        "inv_cta": "Quiero mi programa",
        "inv_wa": "Hola SAVA, quiero el programa de inventario y ventas para mi negocio. Mi negocio y ciudad: ",
        "inv_steps": ["Haces la venta", "El inventario baja solo", "Te avisa qué pedir"],
        "inv_mock": {"tag": "Ejemplo", "biz": "Tu negocio", "rows": [("Camiseta negra", 5, 2), ("Gorra azul", 14, 14), ("Bolso café", 9, 9)],
                     "msgs": [("cash", "Venta: 3 camisetas negras"), ("check", "Quedan 2 en inventario"), ("bell", "Pide camisetas negras")],
                     "alt": "Ejemplo: se venden 3 camisetas, el inventario baja de 5 a 2 y el programa avisa que hay que pedir más"},
        "promo": {
            "off": "de descuento", "title": "en programas de inventario", "until": "Solo hasta el 31 de diciembre", "clock": ["días", "horas", "min", "seg"],
            "cta": "Aprovechar", "plan_cta": "Quiero el descuento", "wa_add": "con el 15 % de descuento",
            "wa": "Hola SAVA, quiero aprovechar el 15 % de descuento en programas de inventario. Mi negocio y ciudad: ",
            "terms": "15 % sobre el valor del programa: SAVA Basic y SAVA Stock (suscripción o licencia). No incluye SAVA Care, SAVA Setup ni SAVA NFC. Aplica a compras confirmadas hasta el 31 de diciembre de 2026 y no se suma a otros descuentos.",
        },
        # Negocios: pasan solos y el visitante puede tocar el suyo ("value" completa el mensaje de WhatsApp)
        "biz_title": "¿Qué negocio tienes?", "biz_hint": "Toca el tuyo y mira qué te sirve. WhatsApp se abre con los datos de tu local listos para completar.",
        "biz": [
            {"icon": "cup", "label": "Restaurante", "value": "un restaurante o café", "line": "Que pidan, paguen y vuelvan.", "cta": "Empezar con mi restaurante",
             "fits": [("nfc", "Chip NFC en la mesa", "Abre tu página, tu pago Bre-B y tu WhatsApp."), ("stock", "Inventario y ventas", "Sabes qué se vende más y la caja cuadra.")]},
            {"icon": "phone", "label": "Celulares", "value": "un negocio de celulares y accesorios", "line": "Accesorios contados y pagos con un toque.", "cta": "Empezar con mi negocio",
             "fits": [("nfc", "Chip NFC en el mostrador", "Te pagan con Bre-B al acercar el celular."), ("stock", "Inventario y ventas", "Cada venta descuenta el accesorio sola.")]},
            {"icon": "shirt", "label": "Ropa o calzado", "value": "un negocio de ropa o calzado", "line": "Que te sigan y sepas qué se vende.", "cta": "Empezar con mi tienda",
             "fits": [("nfc", "Chip NFC en la vitrina", "Abre tu Instagram y tu pago Bre-B."), ("stock", "Inventario y ventas", "Reportes de lo que más sale y lo que no.")]},
            {"icon": "tool", "label": "Ferretería", "value": "una ferretería", "line": "Que no se te vaya una venta por un tornillo.", "cta": "Empezar con mi ferretería",
             "fits": [("stock", "Inventario y ventas", "Vendes por unidad o paquete y te avisa qué pedir."), ("nfc", "Chip NFC en el mostrador", "Te pagan con Bre-B sin dictar la llave.")]},
            {"icon": "drug", "label": "Droguería", "value": "una droguería", "line": "Encuentra, vende y repón sin cuaderno.", "cta": "Empezar con mi droguería",
             "fits": [("stock", "Inventario y ventas", "Vendes con lector y te avisa qué pedir."), ("nfc", "Chip NFC en el mostrador", "Te pagan con Bre-B y te escriben por WhatsApp.")]},
            {"icon": "shop", "label": "Otro", "value": "un negocio", "line": "Cuéntanos qué vendes y te decimos qué te sirve.", "cta": "Empezar con mi negocio",
             "fits": [("chat", "Diagnóstico gratis", "Te visitamos 30 minutos en tu local."), ("check", "Demo con tus productos", "Lista en menos de 48 horas, sin compromiso.")]},
        ],
        # Clientes
        "clients_title": "Negocios del Valle que ya trabajan con SAVA",
        # Hoy / Con SAVA: la sección cambia sola al llegar
        "swap_title": "Mira cómo cambia tu día", "swap_off": "Hoy", "swap_on": "Con SAVA", "swap_cta": "Quiero este cambio",
        "swap_wa": "Hola SAVA, quiero tener mi negocio bajo control. Mi negocio y ciudad: ",
        "swap": [("nfc", "Pagos", "Dictas tu llave una y otra vez.", "Tu cliente acerca el celular y te paga."),
                 ("stock", "Inventario", "Está en un cuaderno o en tu cabeza.", "Cada venta lo descuenta sola."),
                 ("bell", "Pedidos", "Te enteras cuando ya se agotó.", "Te avisa qué pedir antes de que se agote."),
                 ("cash", "Caja", "Cuentas de noche y la plata no cuadra.", "El cuadre del día sale del programa.")],
        # Productos: salen en el pie de página; cada uno abre WhatsApp con su mensaje
        "services": [
            {"key": "stock", "name": "Stock", "wa": "Hola SAVA, quiero saber cómo funciona SAVA Stock para mi negocio. Mi negocio y ciudad: "},
            {"key": "nfc", "name": "NFC", "wa": "Hola SAVA, quiero saber cómo funciona SAVA NFC, el chip con mi página web y pago. Mi negocio y ciudad: "},
            {"key": "setup", "name": "Setup", "wa": "Hola SAVA, quiero saber cómo funciona la instalación SAVA Setup. Mi negocio y ciudad: "},
            {"key": "care", "name": "Care", "wa": "Hola SAVA, quiero saber cómo funciona el soporte SAVA Care. Mi negocio y ciudad: "},
        ],
        "svc_note": "SAVA trabaja junto a tu facturador electrónico (Alegra, Siigo u otro). No lo reemplaza ni emite factura ante la DIAN.",
        # Cómo trabajamos: tres cifras
        "how_title": "Primero lo ves con tus productos. Después decides.",
        "how": [("30", "minutos", "Diagnóstico gratis en tu negocio"),
                ("48", "horas", "Demo lista con tus productos"),
                ("6", "meses", "Soporte con SAVA Care")],
        # Planes (sin precios)
        "plans_title": "Elige cómo empezar",
        "plans_lead": "El precio depende de tu negocio. Te enviamos la cotización por WhatsApp el mismo día.",
        "plans_cta": "Pedir cotización",
        "plan_nfc": {"name": "SAVA NFC", "fit": "El chip con la página de tu negocio: pago Bre-B, WhatsApp y redes.", "cta": "Quiero mi chip NFC"},
        "plans_inv": "Programas de inventario y ventas",
        "plans_more": "SAVA Setup carga tu catálogo y capacita a tu equipo en tu local. SAVA Care te da soporte por WhatsApp.",
        "plans": [
            {"name": "SAVA Basic", "fit": "Negocios pequeños que quieren empezar ya",
             "items": ["Registro de productos y ventas", "Cuadre de caja y estadísticas del mes", "SAVA Care por 6 meses"],
             "wa": "Hola SAVA, quiero la cotización de SAVA Basic. Mi negocio y ciudad: "},
            {"name": "SAVA Stock, suscripción", "fit": "Negocios de hasta 10 personas", "main": "El más recomendado",
             "items": ["Con tu logo, tus colores y tu catálogo cargado", "Pedido sugerido, reportes y resúmenes con IA", "SAVA Care por 6 meses"],
             "wa": "Hola SAVA, quiero la cotización de SAVA Stock por suscripción. Mi negocio y ciudad: "},
            {"name": "SAVA Stock, licencia", "fit": "Empresas de más de 10 personas",
             "items": ["El programa queda de tu empresa, con usuarios por rol", "Instalación y capacitación incluidas", "SAVA Care por 12 meses y 2 chips NFC"],
             "wa": "Hola SAVA, quiero la cotización de la licencia de SAVA Stock. Mi empresa y ciudad: "},
        ],
        # Dudas: (botón, pregunta, respuesta)
        "faq_title": "¿Qué te frena?", "faq_lead": "Esto es lo que más nos preguntan.", "faq_cta": "Tengo otra duda",
        "faq_wa": "Hola SAVA, tengo una duda antes de empezar: ",
        "faq": [
            ("Precio y cuotas", "¿Cuánto cuesta y cómo pago?", "Depende del tamaño de tu negocio y de lo que necesites. Te enviamos la cotización por WhatsApp el mismo día. La suscripción de SAVA Stock se puede pagar en 2 cuotas y la licencia en hasta 3."),
            ("El chip NFC", "¿Cómo funciona el chip NFC?", "Lo pones en tu mostrador, tus mesas o tu vitrina. Tu cliente acerca el celular y se abre tu página: ahí copia tu llave Bre-B, te escribe o ve tus redes. A quien no tenga NFC le compartes el enlace por WhatsApp."),
            ("Que no me sirva", "¿Y si no es lo que necesito?", "Por eso primero ves un demo con tus propios productos, en menos de 48 horas. Si no te convence, no compras."),
            ("Mi equipo no sabe", "¿Y si mi equipo no sabe de computadores?", "Los capacitamos en persona, en tu local y con tus productos. Les queda un manual y soporte por WhatsApp."),
            ("Ya tengo facturador", "¿SAVA reemplaza mi facturador electrónico?", "No. SAVA controla tu inventario, tus ventas y tus reportes, y trabaja junto a Alegra, Siigo o el que ya usas. No emite factura ante la DIAN."),
            ("Mis datos", "¿Qué pasa con la información de mi negocio?", "Es tuya y es reservada. Hacemos copias de seguridad y no mostramos los datos de un cliente a otro."),
        ],
        # Contacto: cierre corto; el toque por negocio está en «¿Qué negocio tienes?»
        "cta_title": "Empieza hoy con SAVA",
        "cta_lead": "Te visitamos 30 minutos, vemos qué necesitas y te mostramos cómo se vería en tu negocio.",
        "biz_wa": "Hola SAVA, quiero empezar. Tengo {biz}.\nNombre del local: \nCiudad: \nMe interesa (chip NFC, inventario o los dos): ",
        "cta_wa": "Agendar diagnóstico gratis",
        "cta_ig": "Instagram",
        "cta_hours": "Visitas de 9:00 a 12:00 y de 2:00 a 4:00 p. m. Confirmamos la hora por WhatsApp.",
        "cta_call": "Llamar",
        "cta_mail": "Correo",
        "cta_more": "También puedes",
        "bar_cta": "Agendar gratis",
        # Pie de página
        "footer_tag": "SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer",
        "foot_cols": ["Productos", "SAVA", "Contacto"],
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "privacy_title": "Tratamiento de datos personales",
        "privacy": "SAVA Software, representada por Joseph Javier Sánchez Acuña, usa los datos que nos compartes por WhatsApp o Instagram (nombre, contacto y datos de tu negocio) solo para responder tu solicitud, conforme a la Ley 1581 de 2012. Puedes conocer, actualizar, rectificar o pedir la eliminación de tus datos escribiendo a " + EMAIL + ".",
    },
    "en": {
        "page_title": "SAVA Software | NFC chip, inventory and sales for businesses in Buga, Tuluá and Cali",
        "nav": [("nfc", "NFC chip"), ("inventario", "Inventory"), ("planes", "Plans"),
                ("faq", "FAQ"), ("clientes", "Clients")],
        "nav_cta": "Book an assessment",
        "menu": "Menu",
        "pause": "Pause", "play": "Play",
        "wa_default": "Hi SAVA, I would like my free 30-min assessment. My business and city: ",
        "mail_subject": "Free assessment · SAVA Software",
        "mail_body": "Hi SAVA, I would like my free 30-min assessment.\n\nMy business and city: \nPhone: ",
        "hero_lema": "SAVA Brings Technology To Your Business To Help It Grow",
        "hero_title": "Your business,<br><em>under control.</em>",
        "hero_lead": "Get paid with one tap, control your inventory and know every day how your business is doing.",
        "hero_wa": "Book a free assessment",
        "hero_ig": "Instagram",
        "hero_note": "30 minutes, at your business, no strings attached.",
        "offer": [("nfc", "nfc", "NFC chip", "People pay, message and follow you by bringing their phone close."),
                  ("stock", "inventario", "Inventory and sales", "Know what you have, what you sell and what to order.")],
        "offer_go": "See how it works",
        "offer_more": "With SAVA Setup installation and SAVA Care support.",
        "nfc_cta": "I want my NFC chip",
        "nfc_wa": "Hi SAVA, I want my NFC chip with my business page and Bre-B payments. My business and city: ",
        "nfc_steps": ["Bring the phone close", "Your page opens", "They pay from their bank"],
        "nfc_mock": {"stand": "Bring your phone here", "wait": "Bring the phone close", "biz": "Your business", "pay": "Pay with Bre-B", "key": "@yourbusiness",
                     "copy": "Copy key", "copied": "Copied", "sheet": "They open their bank, paste the key and pay you", "alt": "Example: a phone comes close to the chip, the business page opens and the customer copies the Bre-B key"},
        "nfc_title": "Get paid when they bring their phone close",
        "nfc_lead": "The SAVA NFC chip opens your business page, with your logo, your Bre-B key, your WhatsApp and your social media. Your customer downloads nothing.",
        "nfc_note": "Works with phones that have NFC.",
        "inv_title": "You sell and the inventory counts itself",
        "inv_lead": "SAVA Stock is your inventory and sales software, with your logo and your colors, for computer and phone.",
        "inv_cta": "I want my software",
        "inv_wa": "Hi SAVA, I want the inventory and sales software for my business. My business and city: ",
        "inv_steps": ["You make the sale", "Inventory goes down", "It tells you what to order"],
        "inv_mock": {"tag": "Example", "biz": "Your business", "rows": [("Black T-shirt", 5, 2), ("Blue cap", 14, 14), ("Brown bag", 9, 9)],
                     "msgs": [("cash", "Sale: 3 black T-shirts"), ("check", "2 left in inventory"), ("bell", "Order black T-shirts")],
                     "alt": "Example: 3 T-shirts are sold, inventory goes from 5 to 2 and the software says it is time to order more"},
        "promo": {
            "off": "off", "title": "inventory software", "until": "Only until December 31", "clock": ["days", "hours", "min", "sec"],
            "cta": "Get it", "plan_cta": "I want the discount", "wa_add": "with the 15% discount",
            "wa": "Hi SAVA, I would like the 15% discount on inventory software. My business and city: ",
            "terms": "15% off the software price: SAVA Basic and SAVA Stock (subscription or license). SAVA Care, SAVA Setup and SAVA NFC are not included. Applies to purchases confirmed by December 31, 2026 and cannot be combined with other discounts.",
        },
        "biz_title": "What business do you have?", "biz_hint": "Tap yours and see what fits. WhatsApp opens with your store details ready to fill in.",
        "biz": [
            {"icon": "cup", "label": "Restaurant", "value": "a restaurant or café", "line": "Let them order, pay and come back.", "cta": "Start with my restaurant",
             "fits": [("nfc", "NFC chip on the table", "Opens your page, your Bre-B payment and your WhatsApp."), ("stock", "Inventory and sales", "Know what sells the most and close the day right.")]},
            {"icon": "phone", "label": "Phones", "value": "a phone and accessories store", "line": "Accessories counted and one-tap payments.", "cta": "Start with my store",
             "fits": [("nfc", "NFC chip on the counter", "Get paid with Bre-B when they bring the phone close."), ("stock", "Inventory and sales", "Every sale updates your accessories.")]},
            {"icon": "shirt", "label": "Clothing", "value": "a clothing or shoe store", "line": "Get followed and know what sells.", "cta": "Start with my store",
             "fits": [("nfc", "NFC chip on the window", "Opens your Instagram and your Bre-B payment."), ("stock", "Inventory and sales", "Reports on what sells the most and what doesn't.")]},
            {"icon": "tool", "label": "Hardware", "value": "a hardware store", "line": "Don't lose a sale over a screw.", "cta": "Start with my store",
             "fits": [("stock", "Inventory and sales", "Sell by unit or pack and know what to order."), ("nfc", "NFC chip on the counter", "Get paid with Bre-B without spelling out the key.")]},
            {"icon": "drug", "label": "Drugstore", "value": "a drugstore", "line": "Find, sell and restock without a notebook.", "cta": "Start with my drugstore",
             "fits": [("stock", "Inventory and sales", "Sell with a scanner and know what to order."), ("nfc", "NFC chip on the counter", "Get paid with Bre-B and messaged on WhatsApp.")]},
            {"icon": "shop", "label": "Other", "value": "a business", "line": "Tell us what you sell and we tell you what fits.", "cta": "Start with my business",
             "fits": [("chat", "Free assessment", "We visit your store for 30 minutes."), ("check", "Demo with your products", "Ready in under 48 hours, no strings attached.")]},
        ],
        "clients_title": "Local businesses already working with SAVA",
        "swap_title": "See how your day changes", "swap_off": "Today", "swap_on": "With SAVA", "swap_cta": "I want this change",
        "swap_wa": "Hi SAVA, I want my business under control. My business and city: ",
        "swap": [("nfc", "Payments", "You spell out your key over and over.", "Your customer taps their phone and pays."),
                 ("stock", "Inventory", "It lives in a notebook or in your head.", "Every sale updates it on its own."),
                 ("bell", "Orders", "You find out when it already ran out.", "It tells you what to order in time."),
                 ("cash", "Cash", "You count it at night and it doesn't add up.", "The daily count comes from the software.")],
        "services": [
            {"key": "stock", "name": "Stock", "wa": "Hi SAVA, I would like to know how SAVA Stock works for my business. My business and city: "},
            {"key": "nfc", "name": "NFC", "wa": "Hi SAVA, I would like to know how SAVA NFC works, the chip with my web page and payments. My business and city: "},
            {"key": "setup", "name": "Setup", "wa": "Hi SAVA, I would like to know how SAVA Setup installation works. My business and city: "},
            {"key": "care", "name": "Care", "wa": "Hi SAVA, I would like to know how SAVA Care support works. My business and city: "},
        ],
        "svc_note": "SAVA works alongside your e-invoicing tool (Alegra, Siigo or other). It does not replace it or issue DIAN invoices.",
        "how_title": "See it with your products first. Then decide.",
        "how": [("30", "minutes", "Free assessment at your business"),
                ("48", "hours", "Demo ready with your products"),
                ("6", "months", "Support with SAVA Care")],
        "plans_title": "Choose how to start",
        "plans_lead": "The price depends on your business. We send you the quote on WhatsApp the same day.",
        "plans_cta": "Get a quote",
        "plan_nfc": {"name": "SAVA NFC", "fit": "The chip with your business page: Bre-B payment, WhatsApp and social media.", "cta": "I want my NFC chip"},
        "plans_inv": "Inventory and sales software",
        "plans_more": "SAVA Setup loads your catalog and trains your team at your store. SAVA Care gives you support on WhatsApp.",
        "plans": [
            {"name": "SAVA Basic", "fit": "Small businesses that want to start now",
             "items": ["Product and sales records", "Cash count and monthly statistics", "SAVA Care for 6 months"],
             "wa": "Hi SAVA, I would like a quote for SAVA Basic. My business and city: "},
            {"name": "SAVA Stock, subscription", "fit": "Businesses with up to 10 people", "main": "Most recommended",
             "items": ["Your logo, your colors and your catalog loaded", "Suggested orders, reports and AI summaries", "SAVA Care for 6 months"],
             "wa": "Hi SAVA, I would like a quote for the SAVA Stock subscription. My business and city: "},
            {"name": "SAVA Stock, license", "fit": "Companies with more than 10 people",
             "items": ["The software belongs to your company, with users by role", "Installation and training included", "SAVA Care for 12 months and 2 NFC chips"],
             "wa": "Hi SAVA, I would like a quote for the SAVA Stock license. My company and city: "},
        ],
        "faq_title": "What is holding you back?", "faq_lead": "This is what people ask us the most.", "faq_cta": "I have another question",
        "faq_wa": "Hi SAVA, I have a question before starting: ",
        "faq": [
            ("Price and payment", "How much is it and how do I pay?", "It depends on the size of your business and what you need. We send you the quote on WhatsApp the same day. The SAVA Stock subscription can be paid in 2 installments and the license in up to 3."),
            ("The NFC chip", "How does the NFC chip work?", "You place it on your counter, your tables or your window. Your customer brings the phone close and your page opens: there they copy your Bre-B key, message you or see your social media. If a phone has no NFC, you share the link on WhatsApp."),
            ("It may not fit", "What if it is not what I need?", "That is why you first see a demo with your own products, in under 48 hours. If it doesn't convince you, you don't buy."),
            ("My team is not techy", "What if my team is not good with computers?", "We train them in person, at your store and with your products. They keep a manual and WhatsApp support."),
            ("I already e-invoice", "Does SAVA replace my e-invoicing tool?", "No. SAVA manages your inventory, sales and reports, and works alongside Alegra, Siigo or the tool you already use. It does not issue DIAN invoices."),
            ("My data", "What happens to my business data?", "It is yours and it is private. We make backups and never show one client's data to another."),
        ],
        "cta_title": "Start today with SAVA",
        "cta_lead": "We visit you for 30 minutes, see what you need and show you how it would look in your business.",
        "biz_wa": "Hi SAVA, I want to start. I have {biz}.\nStore name: \nCity: \nI am interested in (NFC chip, inventory or both): ",
        "cta_wa": "Book a free assessment",
        "cta_ig": "Instagram",
        "cta_hours": "Visits from 9:00 to 12:00 and 2:00 to 4:00 p.m. We confirm the time on WhatsApp.",
        "cta_call": "Call",
        "cta_mail": "Email",
        "cta_more": "You can also",
        "bar_cta": "Book for free",
        "footer_tag": "SAVA Brings Technology To Your Business To Help It Grow",
        "foot_cols": ["Products", "SAVA", "Contact"],
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "privacy_title": "Personal data policy",
        "privacy": "SAVA Software, represented by Joseph Javier Sánchez Acuña, uses the data you share with us on WhatsApp or Instagram (name, contact details and business information) only to answer your request, in accordance with Colombian Law 1581 of 2012. You can access, update, correct or request deletion of your data by writing to " + EMAIL + ".",
    },
}
