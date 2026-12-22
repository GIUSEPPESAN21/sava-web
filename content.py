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
TIKTOK = "https://www.tiktok.com/@sava_tech_ia"
TIKTOK_USER = "sava_tech_ia"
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
        "nav": [("nfc", "Chip NFC"), ("planes", "Planes"), ("como", "Cómo trabajamos"),
                ("faq", "Preguntas"), ("clientes", "Clientes")],
        "nav_cta": "Agendar diagnóstico",
        "menu": "Menú",
        "pause": "Pausar", "play": "Reproducir",
        "wa_default": "Hola SAVA, quiero mi diagnóstico gratis de 30 min. Mi negocio y ciudad: ",
        "mail_subject": "Diagnóstico gratis · SAVA Software",
        "mail_body": "Hola SAVA, quiero mi diagnóstico gratis de 30 min.\n\nMi negocio y ciudad: \nTeléfono: ",
        # Portada
        "hero_lema": "SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer",
        "hero_title": "Tu negocio,<br><em>a un toque.</em>",
        "hero_lead": "Pon el chip SAVA NFC en tu mostrador. Tu cliente acerca el celular y se abre tu página para pagarte con Bre-B, escribirte y seguirte.",
        "hero_wa": "Quiero mi chip NFC",
        "hero_ig": "Instagram",
        "hero_note": "Te lo entregamos programado, con tu logo y tus colores.",
        # Chip NFC (producto principal desde el 22-dic-2026): la escena de la portada tiene tres pasos
        "nfc_wa": "Hola SAVA, quiero mi chip NFC con la página de mi negocio y pago Bre-B. Mi negocio y ciudad: ",
        "nfc_steps": ["Acerca el celular", "Se abre tu página", "Te paga desde su banco"],
        "nfc_mock": {"stand": "Acerca tu celular aquí", "wait": "Acerca el celular", "biz": "Tu negocio", "pay": "Paga con Bre-B", "key": "@tunegocio",
                     "copy": "Copiar llave", "copied": "Copiada", "sheet": "Abre su banco, pega la llave y te paga", "alt": "Ejemplo: un celular se acerca al chip, se abre la página del negocio y el cliente copia la llave Bre-B"},
        "nfc_title": "Un chip que trabaja por tu negocio",
        "nfc_lead": "Tu cliente no descarga nada: acerca el celular y listo.",
        "nfc_uses": [("cash", "Te pagan", "Con tu llave Bre-B, desde cualquier banco."),
                     ("chat", "Te escriben", "Tu WhatsApp se abre sin guardar el número."),
                     ("heart", "Te siguen", "Tu Instagram y tus redes en el mismo lugar."),
                     ("shop", "Te recuerdan", "Una página con tu logo, tu nombre y tus colores.")],
        "nfc_where_t": "Ponlo donde te vean", "nfc_where": ["Mostrador", "Mesas", "Vitrina"],
        "nfc_note": "Funciona con los celulares que tienen NFC.",
        "promo": {
            "off": "de descuento", "title": "en programas de inventario", "until": "Solo hasta el 31 de diciembre", "clock": ["días", "horas", "min", "seg"],
            "cta": "Aprovechar", "plan_cta": "Quiero el descuento", "wa_add": "con el 15 % de descuento",
            "wa": "Hola SAVA, quiero aprovechar el 15 % de descuento en programas de inventario. Mi negocio y ciudad: ",
            "terms": "15 % sobre el valor del programa: SAVA Basic y SAVA Stock (suscripción o licencia). No incluye SAVA Care, SAVA Setup ni SAVA NFC. Aplica a compras confirmadas hasta el 31 de diciembre de 2026 y no se suma a otros descuentos.",
        },
        # Negocios: pasan solos y el visitante puede tocar el suyo ("value" completa el mensaje de WhatsApp)
        "biz_title": "¿Qué negocio tienes?", "biz_hint": "Mira lo que SAVA haría en el tuyo, con el chip NFC, el programa de inventario o los dos.",
        "biz": [
            {"icon": "cup", "label": "Restaurante", "value": "un restaurante o café", "line": "Tu página y tu pago, a un toque de la mesa.", "with": "SAVA NFC",
             "how": ["Página web con tu logo y tus colores", "Te pagan con Bre-B desde cualquier banco", "Abre tu WhatsApp y tus redes"], "cta": "Lo quiero en mi restaurante"},
            {"icon": "phone", "label": "Celulares", "value": "un negocio de celulares y accesorios", "line": "Pagos con un toque y accesorios contados.", "with": "SAVA NFC + SAVA Stock",
             "how": ["Te pagan con Bre-B al acercar el celular", "Cada venta descuenta el inventario sola", "Sabes qué accesorio se vende más"], "cta": "Lo quiero en mi negocio"},
            {"icon": "shirt", "label": "Ropa o calzado", "value": "un negocio de ropa o calzado", "line": "Que te sigan, te paguen y sepas qué se vende.", "with": "SAVA NFC + SAVA Stock",
             "how": ["El chip abre tu Instagram y tu pago Bre-B", "Reportes de lo que más se vende", "Un programa con tu logo y tus colores"], "cta": "Lo quiero en mi tienda"},
            {"icon": "tool", "label": "Ferretería", "value": "una ferretería", "line": "Que no se te vaya una venta por un tornillo agotado.", "with": "SAVA Stock",
             "how": ["Vendes por unidad o por paquete", "Te avisa qué pedir antes de que se agote", "El cuadre de caja sale del programa"], "cta": "Lo quiero en mi ferretería"},
            {"icon": "drug", "label": "Droguería", "value": "una droguería", "line": "Encuentra, vende y repón sin abrir el cuaderno.", "with": "SAVA Stock",
             "how": ["Vendes con lector de códigos de barras", "Te avisa qué pedir antes de que se agote", "Ves qué producto se vende más"], "cta": "Lo quiero en mi droguería"},
            {"icon": "shop", "label": "Otro", "value": "un negocio", "line": "Cuéntanos qué vendes y te lo mostramos funcionando.", "with": "Diagnóstico gratis",
             "how": ["Te visitamos 30 minutos en tu local", "Demo con tus productos en menos de 48 horas", "Decides después, sin compromiso"], "cta": "Quiero que me visiten"},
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
                ("6", "meses", "Soporte después de instalar")],
        # Planes (sin precios)
        "plans_title": "Elige cómo empezar",
        "plans_lead": "El precio depende de tu negocio. Te enviamos la cotización por WhatsApp el mismo día.",
        "plans_cta": "Pedir cotización",
        "plan_nfc": {"tag": "Nuestro producto principal", "name": "SAVA NFC", "fit": "El chip con la página de tu negocio, para que te paguen, te escriban y te sigan.",
                     "items": ["Página web con tu logo y tus colores", "Pago con Bre-B desde cualquier banco", "Tu WhatsApp y tus redes en un toque"], "cta": "Quiero mi chip NFC"},
        "plans_inv": "Programas de inventario y ventas",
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
            ("Cómo funciona", "¿Cómo funciona el chip NFC?", "Lo pones en tu mostrador, tus mesas o tu vitrina. Tu cliente acerca el celular y se abre tu página: ahí copia tu llave Bre-B, te escribe o ve tus redes."),
            ("Qué celulares", "¿Sirve con cualquier celular?", "Funciona con los celulares que tienen NFC, sin descargar ninguna aplicación. A los demás les compartes el enlace de tu página por WhatsApp."),
            ("El precio", "¿Cuánto cuesta?", "Depende del tamaño de tu negocio y de lo que necesites. Escríbenos y te enviamos la cotización por WhatsApp el mismo día, sin compromiso."),
            ("Pagar todo de una", "¿Puedo pagar en cuotas?", "Sí. La suscripción de SAVA Stock se puede pagar en 2 cuotas y la licencia en hasta 3."),
            ("Que no me sirva", "¿Y si no es lo que necesito?", "Por eso primero ves un demo con tus propios productos, en menos de 48 horas. Si no te convence, no compras."),
            ("Mi equipo no sabe", "¿Y si mi equipo no sabe de computadores?", "Los capacitamos en persona, en tu local y con tus productos. Les queda un manual y soporte por WhatsApp."),
            ("Ya tengo facturador", "¿SAVA reemplaza mi facturador electrónico?", "No. SAVA controla tu inventario, tus ventas y tus reportes, y trabaja junto a Alegra, Siigo o el que ya usas. No emite factura ante la DIAN."),
            ("Mis datos", "¿Qué pasa con la información de mi negocio?", "Es tuya y es reservada. Hacemos copias de seguridad y no mostramos los datos de un cliente a otro."),
        ],
        # Contacto: un toque en el negocio abre WhatsApp con el mensaje escrito
        "cta_title": "Empieza hoy con SAVA",
        "cta_lead": "Toca tu negocio, se abre WhatsApp y agendas tu diagnóstico gratis de 30 minutos.",
        "biz_wa": "Hola SAVA, quiero mi diagnóstico gratis de 30 minutos. Tengo {biz}. Mi ciudad: ",
        "cta_wa": "Quiero mi chip NFC",
        "cta_ig": "Instagram",
        "cta_hours": "Visitas de 9:00 a 12:00 y de 2:00 a 4:00 p. m. Confirmamos la hora por WhatsApp.",
        "cta_call": "Llamar",
        "cta_mail": "Correo",
        "cta_more": "También puedes",
        "bar_cta": "Quiero mi chip NFC",
        # Pie de página
        "footer_tag": "SAVA Lleva La Tecnología A Tu Negocio Para Hacerlo Crecer",
        "foot_cols": ["Productos", "SAVA", "Contacto"],
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "privacy_title": "Tratamiento de datos personales",
        "privacy": "SAVA Software, representada por Joseph Javier Sánchez Acuña, usa los datos que nos compartes por WhatsApp o Instagram (nombre, contacto y datos de tu negocio) solo para responder tu solicitud, conforme a la Ley 1581 de 2012. Puedes conocer, actualizar, rectificar o pedir la eliminación de tus datos escribiendo a " + EMAIL + ".",
    },
    "en": {
        "page_title": "SAVA Software | NFC chip, inventory and sales for businesses in Buga, Tuluá and Cali",
        "nav": [("nfc", "NFC chip"), ("planes", "Plans"), ("como", "How we work"),
                ("faq", "FAQ"), ("clientes", "Clients")],
        "nav_cta": "Book an assessment",
        "menu": "Menu",
        "pause": "Pause", "play": "Play",
        "wa_default": "Hi SAVA, I would like my free 30-min assessment. My business and city: ",
        "mail_subject": "Free assessment · SAVA Software",
        "mail_body": "Hi SAVA, I would like my free 30-min assessment.\n\nMy business and city: \nPhone: ",
        "hero_lema": "SAVA Brings Technology To Your Business To Help It Grow",
        "hero_title": "Your business,<br><em>one tap away.</em>",
        "hero_lead": "Place the SAVA NFC chip on your counter. Customers bring their phone close and your page opens so they can pay with Bre-B, message you and follow you.",
        "hero_wa": "I want my NFC chip",
        "hero_ig": "Instagram",
        "hero_note": "We deliver it programmed, with your logo and your colors.",
        "nfc_wa": "Hi SAVA, I want my NFC chip with my business page and Bre-B payments. My business and city: ",
        "nfc_steps": ["Bring the phone close", "Your page opens", "They pay from their bank"],
        "nfc_mock": {"stand": "Bring your phone here", "wait": "Bring the phone close", "biz": "Your business", "pay": "Pay with Bre-B", "key": "@yourbusiness",
                     "copy": "Copy key", "copied": "Copied", "sheet": "They open their bank, paste the key and pay you", "alt": "Example: a phone comes close to the chip, the business page opens and the customer copies the Bre-B key"},
        "nfc_title": "A chip that works for your business",
        "nfc_lead": "Your customers download nothing: they bring the phone close and that's it.",
        "nfc_uses": [("cash", "They pay you", "With your Bre-B key, from any Colombian bank."),
                     ("chat", "They message you", "Your WhatsApp opens without saving the number."),
                     ("heart", "They follow you", "Your Instagram and social media in one place."),
                     ("shop", "They remember you", "A page with your logo, your name and your colors.")],
        "nfc_where_t": "Place it where people see it", "nfc_where": ["Counter", "Tables", "Window"],
        "nfc_note": "Works with phones that have NFC.",
        "promo": {
            "off": "off", "title": "inventory software", "until": "Only until December 31", "clock": ["days", "hours", "min", "sec"],
            "cta": "Get it", "plan_cta": "I want the discount", "wa_add": "with the 15% discount",
            "wa": "Hi SAVA, I would like the 15% discount on inventory software. My business and city: ",
            "terms": "15% off the software price: SAVA Basic and SAVA Stock (subscription or license). SAVA Care, SAVA Setup and SAVA NFC are not included. Applies to purchases confirmed by December 31, 2026 and cannot be combined with other discounts.",
        },
        "biz_title": "What business do you have?", "biz_hint": "See what SAVA would do in yours, with the NFC chip, the inventory software or both.",
        "biz": [
            {"icon": "cup", "label": "Restaurant", "value": "a restaurant or café", "line": "Your page and your payments, one tap from the table.", "with": "SAVA NFC",
             "how": ["A web page with your logo and colors", "Get paid with Bre-B from any Colombian bank", "Opens your WhatsApp and social media"], "cta": "I want it in my restaurant"},
            {"icon": "phone", "label": "Phones", "value": "a phone and accessories store", "line": "One-tap payments and accessories counted.", "with": "SAVA NFC + SAVA Stock",
             "how": ["Get paid with Bre-B when they tap their phone", "Every sale updates your inventory", "Know which accessory sells the most"], "cta": "I want it in my store"},
            {"icon": "shirt", "label": "Clothing", "value": "a clothing or shoe store", "line": "Get followed, get paid and know what sells.", "with": "SAVA NFC + SAVA Stock",
             "how": ["The chip opens your Instagram and Bre-B payment", "Reports on what sells the most", "Software with your logo and colors"], "cta": "I want it in my store"},
            {"icon": "tool", "label": "Hardware", "value": "a hardware store", "line": "Don't lose a sale over a screw that ran out.", "with": "SAVA Stock",
             "how": ["Sell by unit or by pack", "It tells you what to order before it runs out", "The cash count comes from the software"], "cta": "I want it in my store"},
            {"icon": "drug", "label": "Drugstore", "value": "a drugstore", "line": "Find, sell and restock without the notebook.", "with": "SAVA Stock",
             "how": ["Sell with a barcode scanner", "It tells you what to order before it runs out", "See which product sells the most"], "cta": "I want it in my drugstore"},
            {"icon": "shop", "label": "Other", "value": "a business", "line": "Tell us what you sell and we show it to you working.", "with": "Free assessment",
             "how": ["We visit your store for 30 minutes", "Demo with your products in under 48 hours", "Decide later, no strings attached"], "cta": "I want a visit"},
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
                ("6", "months", "Support after we install it")],
        "plans_title": "Choose how to start",
        "plans_lead": "The price depends on your business. We send you the quote on WhatsApp the same day.",
        "plans_cta": "Get a quote",
        "plan_nfc": {"tag": "Our main product", "name": "SAVA NFC", "fit": "The chip with your business page, so people pay you, message you and follow you.",
                     "items": ["A web page with your logo and colors", "Bre-B payments from any Colombian bank", "Your WhatsApp and social media in one tap"], "cta": "I want my NFC chip"},
        "plans_inv": "Inventory and sales software",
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
            ("How it works", "How does the NFC chip work?", "You place it on your counter, your tables or your window. Your customer brings the phone close and your page opens: there they copy your Bre-B key, message you or see your social media."),
            ("Which phones", "Does it work with any phone?", "It works with phones that have NFC, without downloading any app. For the rest, you share your page link on WhatsApp."),
            ("The price", "How much does it cost?", "It depends on the size of your business and what you need. Message us and we send you the quote on WhatsApp the same day, no strings attached."),
            ("Paying all at once", "Can I pay in installments?", "Yes. The SAVA Stock subscription can be paid in 2 installments and the license in up to 3."),
            ("It may not fit", "What if it is not what I need?", "That is why you first see a demo with your own products, in under 48 hours. If it doesn't convince you, you don't buy."),
            ("My team is not techy", "What if my team is not good with computers?", "We train them in person, at your store and with your products. They keep a manual and WhatsApp support."),
            ("I already e-invoice", "Does SAVA replace my e-invoicing tool?", "No. SAVA manages your inventory, sales and reports, and works alongside Alegra, Siigo or the tool you already use. It does not issue DIAN invoices."),
            ("My data", "What happens to my business data?", "It is yours and it is private. We make backups and never show one client's data to another."),
        ],
        "cta_title": "Start today with SAVA",
        "cta_lead": "Tap your business, WhatsApp opens and you book your free 30-minute assessment.",
        "biz_wa": "Hi SAVA, I would like my free 30-minute assessment. I have {biz}. My city: ",
        "cta_wa": "I want my NFC chip",
        "cta_ig": "Instagram",
        "cta_hours": "Visits from 9:00 to 12:00 and 2:00 to 4:00 p.m. We confirm the time on WhatsApp.",
        "cta_call": "Call",
        "cta_mail": "Email",
        "cta_more": "You can also",
        "bar_cta": "I want my NFC chip",
        "footer_tag": "SAVA Brings Technology To Your Business To Help It Grow",
        "foot_cols": ["Products", "SAVA", "Contact"],
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "privacy_title": "Personal data policy",
        "privacy": "SAVA Software, represented by Joseph Javier Sánchez Acuña, uses the data you share with us on WhatsApp or Instagram (name, contact details and business information) only to answer your request, in accordance with Colombian Law 1581 of 2012. You can access, update, correct or request deletion of your data by writing to " + EMAIL + ".",
    },
}
