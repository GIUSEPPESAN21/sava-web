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
        "page_title": "SAVA Software | Inventario y ventas para negocios de Buga, Tuluá y Cali",
        "nav": [("servicios", "Productos"), ("como", "Cómo trabajamos"), ("planes", "Planes"),
                ("faq", "Preguntas"), ("clientes", "Clientes")],
        "nav_cta": "Agendar diagnóstico",
        "menu": "Menú",
        "wa_default": "Hola SAVA, quiero mi diagnóstico gratis de 30 min. Mi negocio y ciudad: ",
        "mail_subject": "Diagnóstico gratis · SAVA Software",
        "mail_body": "Hola SAVA, quiero mi diagnóstico gratis de 30 min.\n\nMi negocio y ciudad: \nTeléfono: ",
        # Portada
        "hero_lema": "SAVA lleva la tecnología a tu negocio para hacerlo crecer",
        "hero_title": "Tu negocio,<br><em>bajo control.</em>",
        "hero_lead": "Inventario, ventas y pagos con la marca de tu negocio. Lo instalamos en tu local y capacitamos a tu equipo.",
        "hero_wa": "Agendar diagnóstico gratis",
        "hero_ig": "Instagram",
        "hero_note": "30 minutos, en tu negocio y sin compromiso. Buga, Tuluá y Cali.",
        "promo": {
            "off": "de descuento", "title": "en programas de inventario", "until": "Solo hasta el 31 de diciembre", "clock": ["días", "horas", "min", "seg"],
            "cta": "Aprovechar", "plan_cta": "Quiero el descuento", "wa_add": "con el 15 % de descuento",
            "wa": "Hola SAVA, quiero aprovechar el 15 % de descuento en programas de inventario. Mi negocio y ciudad: ",
            "terms": "15 % sobre el valor del programa: SAVA Basic y SAVA Stock (suscripción o licencia). No incluye SAVA Care, SAVA Setup ni SAVA NFC. Aplica a compras confirmadas hasta el 31 de diciembre de 2026 y no se suma a otros descuentos.",
        },
        # Portada interactiva: el visitante toca su negocio (mismo orden que la primera pregunta de "quiz")
        "biz_title": "¿Qué negocio tienes?", "biz_hint": "Tócalo y mira qué haría SAVA por ti.",
        "biz": [
            {"icon": "tool", "label": "Ferretería", "line": "Que no se te vaya una venta por un tornillo agotado.", "with": "SAVA Stock",
             "how": ["Vendes por unidad o por paquete", "Te avisa qué pedir antes de que se agote", "El cuadre de caja sale del programa"], "cta": "Lo quiero en mi ferretería"},
            {"icon": "drug", "label": "Droguería", "line": "Encuentra, vende y repón sin abrir el cuaderno.", "with": "SAVA Stock",
             "how": ["Vendes con lector de códigos de barras", "Te avisa qué pedir antes de que se agote", "Ves qué producto se vende más"], "cta": "Lo quiero en mi droguería"},
            {"icon": "phone", "label": "Celulares", "line": "Accesorios contados y pagos con un toque.", "with": "SAVA Stock + SAVA NFC",
             "how": ["Cada venta descuenta el inventario sola", "Sabes qué accesorio se vende más", "Te pagan con Bre-B al acercar el celular"], "cta": "Lo quiero en mi negocio"},
            {"icon": "shirt", "label": "Ropa o calzado", "line": "Sabe qué se vende y qué se queda colgado.", "with": "SAVA Stock",
             "how": ["Un programa con tu logo y tus colores", "Reportes de lo que más se vende", "Ventas en efectivo, Nequi, Daviplata o datáfono"], "cta": "Lo quiero en mi tienda"},
            {"icon": "cup", "label": "Restaurante", "line": "Tu página y tu pago, a un toque de la mesa.", "with": "SAVA NFC",
             "how": ["Página web con tu logo y tus colores", "Te pagan con Bre-B desde cualquier banco", "Abre tu WhatsApp y tus redes"], "cta": "Lo quiero en mi restaurante"},
            {"icon": "shop", "label": "Otro", "line": "Cuéntanos qué vendes y te lo mostramos funcionando.", "with": "Diagnóstico gratis",
             "how": ["Te visitamos 30 minutos en tu local", "Demo con tus productos en menos de 48 horas", "Decides después, sin compromiso"], "cta": "Quiero que me visiten"},
        ],
        # Clientes
        "clients_title": "Negocios del Valle que ya trabajan con SAVA",
        # Hoy / Con SAVA: un interruptor cambia toda la sección
        "swap_title": "Mira cómo cambia tu día", "swap_off": "Hoy", "swap_on": "Con SAVA", "swap_cta": "Quiero este cambio",
        "swap_wa": "Hola SAVA, quiero tener mi negocio bajo control. Mi negocio y ciudad: ",
        "swap": [("stock", "Inventario", "Está en un cuaderno o en tu cabeza.", "Cada venta lo descuenta sola."),
                 ("bell", "Pedidos", "Sabes que se acabó cuando un cliente lo pide.", "Te avisa qué pedir antes de que se agote."),
                 ("cash", "Caja", "Cuentas de noche y la plata no cuadra.", "El cuadre del día sale del programa."),
                 ("nfc", "Pagos", "Dictas tu llave una y otra vez.", "Tu cliente acerca el celular y te paga.")],
        # Productos: se tocan y cambian en el mismo lugar
        "svc_title": "Toca cada uno y pruébalo",
        "svc_wa": ("Preguntar", "por"),
        "services": [
            {"key": "stock", "icon": "stock", "name": "Stock", "tag": "Inventario y ventas",
             "line": "Vendes y el inventario se actualiza solo.",
             "how": ["Te avisa qué pedir antes de que se agote", "Cuadre de caja, reportes y resúmenes con IA",
                     "Con tu logo, en el computador y el celular"],
             "wa": "Hola SAVA, quiero saber cómo funciona SAVA Stock para mi negocio. Mi negocio y ciudad: "},
            {"key": "nfc", "icon": "nfc", "name": "NFC", "tag": "Tu página con pago",
             "line": "Un toque y tu cliente ya está en tu página.",
             "how": ["Una página web con el logo y los colores de tu negocio", "Te pagan con Bre-B desde cualquier banco",
                     "Abre tu WhatsApp y tus redes, sin descargar nada"],
             "wa": "Hola SAVA, quiero saber cómo funciona SAVA NFC, la etiqueta con mi página web y pago. Mi negocio y ciudad: "},
            {"key": "setup", "icon": "tool", "name": "Setup", "tag": "Instalación",
             "line": "No te mandamos un enlace y ya. Vamos.",
             "how": ["Lo instalamos y probamos en tu local", "Cargamos tu inventario inicial",
                     "Capacitamos en persona hasta a 10 personas"],
             "wa": "Hola SAVA, quiero saber cómo funciona la instalación SAVA Setup. Mi negocio y ciudad: "},
            {"key": "care", "icon": "chat", "name": "Care", "tag": "Soporte",
             "line": "Si algo falla, nos escribes y lo resolvemos.",
             "how": ["Soporte directo por WhatsApp", "Copias de seguridad de tu información",
                     "Fallas corregidas y mejoras durante 6 meses"],
             "wa": "Hola SAVA, quiero saber cómo funciona el soporte SAVA Care. Mi negocio y ciudad: "},
        ],
        # Ejemplo que se puede tocar: (producto, unidades, avisa al llegar a, pedir)
        "sell": {"title": "Vende algo", "hint": "Toca «Vender» y mira el inventario", "btn": "Vender", "units": "und.",
                 "rows": [("Bombillo LED 9 W", 8, 6, 24), ("Pintura blanca, galón", 5, 3, 8), ("Cinta aislante negra", 14, 10, 20)],
                 "alert": "Quedan {n} de {p}", "alert_sub": "Pide {o} hoy para no quedarte sin vender", "ok": "Todo en orden", "ok_sub": "El aviso sale cuando algo se esté agotando",
                 "note": "Ejemplo con datos ficticios."},
        "nfc_mock": {"tag": "Toca la etiqueta", "wait": "Acerca el celular", "biz": "Tu negocio", "pay": "Paga con Bre-B", "key": "@tunegocio", "copy": "Copiar llave", "copied": "Llave copiada",
                     "wa": "Enviar comprobante", "ig": "Ver Instagram"},
        "setup_mock": ["Programa instalado", "Inventario cargado", "Lector de códigos probado", "Equipo capacitado, con manual"],
        "care_mock": {"tag": "Ejemplo", "chat": ["Hola, el lector no me está leyendo un producto.", "Hola. Lo revisamos contigo por aquí. ¿Nos mandas una foto del código?", "Listo, ya quedó."]},
        "svc_note": "SAVA trabaja junto a tu facturador electrónico (Alegra, Siigo u otro). No lo reemplaza ni emite factura ante la DIAN.",
        # Cómo trabajamos: tres cifras
        "how_title": "Primero lo ves con tus productos. Después decides.",
        "how": [("30", "minutos", "Diagnóstico gratis en tu negocio"),
                ("48", "horas", "Demo con tus productos, en menos de dos días"),
                ("6", "meses", "Soporte después de instalar y capacitar a tu equipo")],
        # Planes (sin precios)
        "plans_title": "Elige cómo empezar",
        "plans_lead": "El precio depende de tu negocio. Te enviamos la cotización por WhatsApp el mismo día.",
        "plans_cta": "Pedir cotización",
        "plans_ask": "¿Cuál se parece a ti?",
        "plans": [
            {"name": "SAVA Basic", "pick": "Quiero empezar ya", "fit": "Negocios pequeños que quieren empezar ya",
             "items": ["Registro de productos y ventas", "Cuadre de caja y estadísticas del mes", "SAVA Care por 6 meses"],
             "wa": "Hola SAVA, quiero la cotización de SAVA Basic. Mi negocio y ciudad: "},
            {"name": "SAVA Stock, suscripción", "pick": "Somos hasta 10", "fit": "Negocios de hasta 10 personas", "main": "El que más recomendamos",
             "items": ["Con tu logo, tus colores y tu catálogo cargado", "Pedido sugerido, reportes y resúmenes con IA", "SAVA Care por 6 meses"],
             "wa": "Hola SAVA, quiero la cotización de SAVA Stock por suscripción. Mi negocio y ciudad: "},
            {"name": "SAVA Stock, licencia", "pick": "Somos más de 10", "fit": "Empresas de más de 10 personas",
             "items": ["El programa queda de tu empresa, con usuarios por rol", "Instalación y capacitación incluidas", "SAVA Care por 12 meses y 2 etiquetas NFC"],
             "wa": "Hola SAVA, quiero la cotización de la licencia de SAVA Stock. Mi empresa y ciudad: "},
        ],
        # Dudas: (botón, pregunta, respuesta)
        "faq_title": "¿Qué te frena?", "faq_lead": "Toca tu duda y te respondemos aquí mismo.", "faq_cta": "Tengo otra duda",
        "faq_wa": "Hola SAVA, tengo una duda antes de empezar: ",
        "faq": [
            ("El precio", "¿Cuánto cuesta?", "Depende del tamaño de tu negocio y de lo que necesites. Escríbenos y te enviamos la cotización por WhatsApp el mismo día, sin compromiso."),
            ("Pagar todo de una", "¿Puedo pagar en cuotas?", "Sí. La suscripción de SAVA Stock se puede pagar en 2 cuotas y la licencia en hasta 3."),
            ("Que no me sirva", "¿Y si no es lo que necesito?", "Por eso primero ves un demo con tus propios productos, en menos de 48 horas. Si no te convence, no compras."),
            ("Mi equipo no sabe", "¿Y si mi equipo no sabe de computadores?", "Los capacitamos en persona, en tu local y con tus productos. Les queda un manual y soporte por WhatsApp."),
            ("Ya tengo facturador", "¿SAVA reemplaza mi facturador electrónico?", "No. SAVA controla tu inventario, tus ventas y tus reportes, y trabaja junto a Alegra, Siigo o el que ya usas. No emite factura ante la DIAN."),
            ("Mis datos", "¿Qué pasa con la información de mi negocio?", "Es tuya y es reservada. Hacemos copias de seguridad y no mostramos los datos de un cliente a otro."),
        ],
        # Contacto: arma tu mensaje
        "cta_title": "Agenda tu diagnóstico gratis",
        "cta_lead": "Cuatro toques y tu mensaje queda escrito.",
        "quiz": {
            "q": [
                ("biz", "¿Qué negocio tienes?", [("Ferretería", "una ferretería"), ("Droguería", "una droguería"), ("Celulares y accesorios", "un negocio de celulares y accesorios"),
                                                 ("Ropa o calzado", "un negocio de ropa o calzado"), ("Restaurante o café", "un restaurante o café"), ("Otro", "un negocio")]),
                ("city", "¿En qué ciudad?", [("Buga", "Buga"), ("Tuluá", "Tuluá"), ("Cali", "Cali")]),
                ("need", "¿Qué quieres resolver primero?", [("Inventario", "ordenar mi inventario"), ("Cuadre de caja", "que la caja me cuadre"),
                                                             ("Saber qué se vende", "saber qué se vende más"), ("Recibir pagos y pedidos", "una página para recibir pagos y pedidos")]),
                ("day", "¿Qué día te visitamos?", [("Lunes", "el lunes"), ("Miércoles", "el miércoles"), ("Viernes", "el viernes")]),
            ],
            "hello": "Hola SAVA, quiero mi diagnóstico gratis de 30 minutos.",
            "p_biz": "Tengo {biz}{city}.", "p_biz_city": " en {city}", "p_city": "Estoy en {city}.",
            "p_need": "Quiero {need}.", "p_day": "Me sirve la visita {day}.",
            "back": "Atrás", "done": "Listo. Solo falta enviarlo.",
        },
        "cta_preview": "Tu mensaje",
        "cta_wa": "Enviar por WhatsApp",
        "cta_ig": "Escribir por Instagram",
        "cta_hours": "Visitas de 9:00 a 12:00 y de 2:00 a 4:00 p. m. Confirmamos la hora por WhatsApp.",
        "cta_call": "Llamar",
        "cta_mail": "Correo",
        "cta_more": "También puedes",
        "bar_cta": "Agendar gratis",
        # Pie de página
        "footer_tag": "SAVA lleva la tecnología a tu negocio para hacerlo crecer",
        "foot_cols": ["Productos", "SAVA", "Contacto"],
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "privacy_title": "Tratamiento de datos personales",
        "privacy": "SAVA Software, representada por Joseph Javier Sánchez Acuña, usa los datos que nos compartes por WhatsApp o Instagram (nombre, contacto y datos de tu negocio) solo para responder tu solicitud, conforme a la Ley 1581 de 2012. Puedes conocer, actualizar, rectificar o pedir la eliminación de tus datos escribiendo a " + EMAIL + ".",
    },
    "en": {
        "page_title": "SAVA Software | Inventory and sales for businesses in Buga, Tuluá and Cali",
        "nav": [("servicios", "Products"), ("como", "How we work"), ("planes", "Plans"),
                ("faq", "FAQ"), ("clientes", "Clients")],
        "nav_cta": "Book an assessment",
        "menu": "Menu",
        "wa_default": "Hi SAVA, I would like my free 30-min assessment. My business and city: ",
        "mail_subject": "Free assessment · SAVA Software",
        "mail_body": "Hi SAVA, I would like my free 30-min assessment.\n\nMy business and city: \nPhone: ",
        "hero_lema": "SAVA brings technology to your business to help it grow",
        "hero_title": "Your business,<br><em>under control.</em>",
        "hero_lead": "Inventory, sales and payments with your own brand. We install it at your store and train your team.",
        "hero_wa": "Book a free assessment",
        "hero_ig": "Instagram",
        "hero_note": "30 minutes, at your business, no strings attached. Buga, Tuluá and Cali, Colombia.",
        "promo": {
            "off": "off", "title": "inventory software", "until": "Only until December 31", "clock": ["days", "hours", "min", "sec"],
            "cta": "Get it", "plan_cta": "I want the discount", "wa_add": "with the 15% discount",
            "wa": "Hi SAVA, I would like the 15% discount on inventory software. My business and city: ",
            "terms": "15% off the software price: SAVA Basic and SAVA Stock (subscription or license). SAVA Care, SAVA Setup and SAVA NFC are not included. Applies to purchases confirmed by December 31, 2026 and cannot be combined with other discounts.",
        },
        "biz_title": "What business do you have?", "biz_hint": "Tap it and see what SAVA would do for you.",
        "biz": [
            {"icon": "tool", "label": "Hardware", "line": "Don't lose a sale over a screw that ran out.", "with": "SAVA Stock",
             "how": ["Sell by unit or by pack", "It tells you what to order before it runs out", "The cash count comes from the software"], "cta": "I want it in my store"},
            {"icon": "drug", "label": "Drugstore", "line": "Find, sell and restock without the notebook.", "with": "SAVA Stock",
             "how": ["Sell with a barcode scanner", "It tells you what to order before it runs out", "See which product sells the most"], "cta": "I want it in my drugstore"},
            {"icon": "phone", "label": "Phones", "line": "Accessories counted and payments in one tap.", "with": "SAVA Stock + SAVA NFC",
             "how": ["Every sale updates your inventory", "Know which accessory sells the most", "Get paid with Bre-B when they tap their phone"], "cta": "I want it in my store"},
            {"icon": "shirt", "label": "Clothing", "line": "Know what sells and what stays on the rack.", "with": "SAVA Stock",
             "how": ["Software with your logo and colors", "Reports on what sells the most", "Sales in cash, Nequi, Daviplata or card"], "cta": "I want it in my store"},
            {"icon": "cup", "label": "Restaurant", "line": "Your page and your payments, one tap from the table.", "with": "SAVA NFC",
             "how": ["A web page with your logo and colors", "Get paid with Bre-B from any Colombian bank", "Opens your WhatsApp and social media"], "cta": "I want it in my restaurant"},
            {"icon": "shop", "label": "Other", "line": "Tell us what you sell and we show it to you working.", "with": "Free assessment",
             "how": ["We visit your store for 30 minutes", "Demo with your products in under 48 hours", "Decide later, no strings attached"], "cta": "I want a visit"},
        ],
        "clients_title": "Local businesses already working with SAVA",
        "swap_title": "See how your day changes", "swap_off": "Today", "swap_on": "With SAVA", "swap_cta": "I want this change",
        "swap_wa": "Hi SAVA, I want my business under control. My business and city: ",
        "swap": [("stock", "Inventory", "It lives in a notebook or in your head.", "Every sale updates it on its own."),
                 ("bell", "Orders", "You learn it ran out when a customer asks.", "It tells you what to order in time."),
                 ("cash", "Cash", "You count it at night and it doesn't add up.", "The daily count comes from the software."),
                 ("nfc", "Payments", "You spell out your key over and over.", "Your customer taps their phone and pays.")],
        "svc_title": "Tap each one and try it",
        "svc_wa": ("Ask us", "about"),
        "services": [
            {"key": "stock", "icon": "stock", "name": "Stock", "tag": "Inventory and sales",
             "line": "You sell and the inventory updates itself.",
             "how": ["It tells you what to order before it runs out", "Cash count, reports and AI summaries",
                     "With your logo, on your computer and phone"],
             "wa": "Hi SAVA, I would like to know how SAVA Stock works for my business. My business and city: "},
            {"key": "nfc", "icon": "nfc", "name": "NFC", "tag": "Your page with payments",
             "line": "One tap and your customer is on your page.",
             "how": ["A web page with your logo and colors", "Customers pay you with Bre-B from any Colombian bank",
                     "Opens your WhatsApp and social media, no download"],
             "wa": "Hi SAVA, I would like to know how SAVA NFC works, the tag with my web page and payments. My business and city: "},
            {"key": "setup", "icon": "tool", "name": "Setup", "tag": "Installation",
             "line": "We don't just send a link. We show up.",
             "how": ["We install and test it at your store", "We load your starting inventory",
                     "We train up to 10 people in person"],
             "wa": "Hi SAVA, I would like to know how SAVA Setup installation works. My business and city: "},
            {"key": "care", "icon": "chat", "name": "Care", "tag": "Support",
             "line": "If something fails, message us and we fix it.",
             "how": ["Direct support on WhatsApp", "Backups of your data",
                     "Fixes and upgrades for 6 months"],
             "wa": "Hi SAVA, I would like to know how SAVA Care support works. My business and city: "},
        ],
        "sell": {"title": "Sell something", "hint": "Tap “Sell” and watch the inventory", "btn": "Sell", "units": "units",
                 "rows": [("LED bulb 9 W", 8, 6, 24), ("White paint, gallon", 5, 3, 8), ("Black electrical tape", 14, 10, 20)],
                 "alert": "{n} left: {p}", "alert_sub": "Order {o} today so you don't miss a sale", "ok": "All good", "ok_sub": "You get an alert when something is running out",
                 "note": "Sample with made-up data."},
        "nfc_mock": {"tag": "Tap the tag", "wait": "Bring the phone close", "biz": "Your business", "pay": "Pay with Bre-B", "key": "@yourbusiness", "copy": "Copy key", "copied": "Key copied",
                     "wa": "Send receipt", "ig": "See Instagram"},
        "setup_mock": ["Software installed", "Inventory loaded", "Barcode scanner tested", "Team trained, with a manual"],
        "care_mock": {"tag": "Sample", "chat": ["Hi, the scanner is not reading one product.", "Hi. Let's check it together here. Can you send a photo of the code?", "Done, it works now."]},
        "svc_note": "SAVA works alongside your e-invoicing tool (Alegra, Siigo or other). It does not replace it or issue DIAN invoices.",
        "how_title": "See it with your products first. Then decide.",
        "how": [("30", "minutes", "Free assessment at your business"),
                ("48", "hours", "Demo with your products, in under two days"),
                ("6", "months", "Support after we install it and train your team")],
        "plans_title": "Choose how to start",
        "plans_lead": "The price depends on your business. We send you the quote on WhatsApp the same day.",
        "plans_cta": "Get a quote",
        "plans_ask": "Which one sounds like you?",
        "plans": [
            {"name": "SAVA Basic", "pick": "I want to start now", "fit": "Small businesses that want to start now",
             "items": ["Product and sales records", "Cash count and monthly statistics", "SAVA Care for 6 months"],
             "wa": "Hi SAVA, I would like a quote for SAVA Basic. My business and city: "},
            {"name": "SAVA Stock, subscription", "pick": "Up to 10 of us", "fit": "Businesses with up to 10 people", "main": "The one we recommend most",
             "items": ["Your logo, your colors and your catalog loaded", "Suggested orders, reports and AI summaries", "SAVA Care for 6 months"],
             "wa": "Hi SAVA, I would like a quote for the SAVA Stock subscription. My business and city: "},
            {"name": "SAVA Stock, license", "pick": "More than 10", "fit": "Companies with more than 10 people",
             "items": ["The software belongs to your company, with users by role", "Installation and training included", "SAVA Care for 12 months and 2 NFC tags"],
             "wa": "Hi SAVA, I would like a quote for the SAVA Stock license. My company and city: "},
        ],
        "faq_title": "What is holding you back?", "faq_lead": "Tap your question and get the answer right here.", "faq_cta": "I have another question",
        "faq_wa": "Hi SAVA, I have a question before starting: ",
        "faq": [
            ("The price", "How much does it cost?", "It depends on the size of your business and what you need. Message us and we send you the quote on WhatsApp the same day, no strings attached."),
            ("Paying all at once", "Can I pay in installments?", "Yes. The SAVA Stock subscription can be paid in 2 installments and the license in up to 3."),
            ("It may not fit", "What if it is not what I need?", "That is why you first see a demo with your own products, in under 48 hours. If it doesn't convince you, you don't buy."),
            ("My team is not techy", "What if my team is not good with computers?", "We train them in person, at your store and with your products. They keep a manual and WhatsApp support."),
            ("I already e-invoice", "Does SAVA replace my e-invoicing tool?", "No. SAVA manages your inventory, sales and reports, and works alongside Alegra, Siigo or the tool you already use. It does not issue DIAN invoices."),
            ("My data", "What happens to my business data?", "It is yours and it is private. We make backups and never show one client's data to another."),
        ],
        "cta_title": "Book your free assessment",
        "cta_lead": "Four taps and your message is written.",
        "quiz": {
            "q": [
                ("biz", "What business do you have?", [("Hardware store", "a hardware store"), ("Drugstore", "a drugstore"), ("Phones and accessories", "a phone and accessories store"),
                                                        ("Clothing or shoes", "a clothing or shoe store"), ("Restaurant or café", "a restaurant or café"), ("Other", "a business")]),
                ("city", "Which city?", [("Buga", "Buga"), ("Tuluá", "Tuluá"), ("Cali", "Cali")]),
                ("need", "What do you want to fix first?", [("Inventory", "to organize my inventory"), ("Cash count", "my cash count to add up"),
                                                             ("Know what sells", "to know what sells the most"), ("Get payments and orders", "a page to get payments and orders")]),
                ("day", "Which day should we visit?", [("Monday", "Monday"), ("Wednesday", "Wednesday"), ("Friday", "Friday")]),
            ],
            "hello": "Hi SAVA, I would like my free 30-minute assessment.",
            "p_biz": "I have {biz}{city}.", "p_biz_city": " in {city}", "p_city": "I am in {city}.",
            "p_need": "I want {need}.", "p_day": "{day} works for the visit.",
            "back": "Back", "done": "Done. You just need to send it.",
        },
        "cta_preview": "Your message",
        "cta_wa": "Send on WhatsApp",
        "cta_ig": "Message on Instagram",
        "cta_hours": "Visits from 9:00 to 12:00 and 2:00 to 4:00 p.m. We confirm the time on WhatsApp.",
        "cta_call": "Call",
        "cta_mail": "Email",
        "cta_more": "You can also",
        "bar_cta": "Book for free",
        "footer_tag": "SAVA brings technology to your business to help it grow",
        "foot_cols": ["Products", "SAVA", "Contact"],
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "privacy_title": "Personal data policy",
        "privacy": "SAVA Software, represented by Joseph Javier Sánchez Acuña, uses the data you share with us on WhatsApp or Instagram (name, contact details and business information) only to answer your request, in accordance with Colombian Law 1581 of 2012. You can access, update, correct or request deletion of your data by writing to " + EMAIL + ".",
    },
}
