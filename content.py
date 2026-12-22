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


# Negocios que trabajan con SAVA (franja de logos, debajo de la portada).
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
                ("clientes", "Clientes"), ("faq", "Preguntas")],
        "nav_cta": "Agendar diagnóstico",
        "menu": "Menú",
        "wa_default": "Hola SAVA, quiero mi diagnóstico gratis de 30 min. Mi negocio y ciudad: ",
        "mail_subject": "Diagnóstico gratis · SAVA Software",
        "mail_body": "Hola SAVA, quiero mi diagnóstico gratis de 30 min.\n\nMi negocio y ciudad: \nTeléfono: ",
        # Portada
        "hero_lema": "SAVA lleva la tecnología a tu negocio para hacerlo crecer",
        "hero_title": "Tu negocio,<br><em>bajo control.</em>",
        "hero_lead": "Inventario y ventas en un programa con tu marca, en el computador y en el celular. Lo instalamos en tu local y capacitamos a tu equipo.",
        "hero_wa": "Agendar diagnóstico gratis",
        "hero_ig": "Escribir por Instagram",
        "hero_note": "30 minutos, en tu negocio y sin compromiso. Buga, Tuluá y Cali.",
        "promo": {
            "off": "de descuento", "title": "en programas de inventario", "until": "Solo hasta el 31 de diciembre",
            "cta": "Aprovechar", "plan_cta": "Quiero el descuento", "wa_add": "con el 15 % de descuento",
            "wa": "Hola SAVA, quiero aprovechar el 15 % de descuento en programas de inventario. Mi negocio y ciudad: ",
            "terms": "15 % sobre el valor del programa: SAVA Basic y SAVA Stock (suscripción o licencia). No incluye SAVA Care, SAVA Setup ni SAVA NFC. Aplica a compras confirmadas hasta el 31 de diciembre de 2026 y no se suma a otros descuentos.",
        },
        # Ventana del programa (ejemplo con datos ficticios, sin precios)
        "app": {
            "logo": "Tu logo", "menu": ["Vender", "Inventario", "Cuadre de caja", "Reportes"],
            "title": "Nueva venta", "tag": "Ejemplo", "search": "Escanea o busca un producto", "scan": "Bombillo LED 9 W",
            "cart": [("Cinta aislante negra", "2"), ("Tornillo drywall 6 × 1", "50"), ("Bombillo LED 9 W", "4")],
            "pay": ["Efectivo", "Nequi", "Daviplata", "Datáfono"], "charge": "Cobrar 56 unidades",
            "stock": "Inventario", "units": "und.",
            "items": [("Cinta aislante negra", 38, 76), ("Tornillo drywall 6 × 1", 850, 85), ("Bombillo LED 9 W", 6, 12)],
            "alert": "Quedan 6 bombillos LED", "alert_sub": "Pide 24 hoy para no quedarte sin vender",
            "note": "Pantalla de ejemplo con datos ficticios.",
        },
        # Clientes
        "clients_title": "Negocios del Valle que ya trabajan con SAVA",
        # Productos
        "svc_title": "Un programa para vender. Un equipo para que funcione.",
        "svc_wa": "Preguntar", "svc_por": "por",
        "svc_ig": "o por Instagram",
        "services": [
            {"key": "stock", "name": "Stock", "tag": "Inventario y ventas",
             "line": "Inventario y ventas, hechos para tu negocio.",
             "how": ["Cada venta descuenta el inventario sola", "Te avisa qué pedir antes de que se agote",
                     "Cuadre de caja, reportes y resúmenes con IA"],
             "wa": "Hola SAVA, quiero saber cómo funciona SAVA Stock para mi negocio. Mi negocio y ciudad: "},
            {"key": "nfc", "name": "NFC", "tag": "Tu página con pago, en un toque",
             "line": "Un toque y tu cliente ya está en tu página.",
             "how": ["Una página web con el logo y los colores de tu negocio", "Tu cliente te paga con Bre-B desde cualquier banco",
                     "Abre tu WhatsApp y tus redes, sin descargar nada"],
             "wa": "Hola SAVA, quiero saber cómo funciona SAVA NFC, la etiqueta con mi página web y pago. Mi negocio y ciudad: "},
            {"key": "setup", "name": "Setup", "tag": "Instalación y capacitación",
             "line": "No te mandamos un enlace y ya.",
             "how": ["Vamos a tu local y lo dejamos funcionando", "Cargamos tu inventario inicial",
                     "Capacitamos en persona hasta a 10 personas"],
             "wa": "Hola SAVA, quiero saber cómo funciona la instalación SAVA Setup. Mi negocio y ciudad: "},
            {"key": "care", "name": "Care", "tag": "Soporte y mejoras por 6 meses",
             "line": "Si algo falla, nos escribes y lo resolvemos.",
             "how": ["Soporte directo por WhatsApp", "Copias de seguridad de tu información",
                     "Fallas corregidas y mejoras durante 6 meses"],
             "wa": "Hola SAVA, quiero saber cómo funciona el soporte SAVA Care. Mi negocio y ciudad: "},
        ],
        "stock_mock": {"title": "Qué pedir hoy", "cols": ["Producto", "Hay", "Pedir"],
                       "rows": [("Bombillo LED 9 W", "6", "24"), ("Pintura blanca, galón", "2", "8"), ("Brocha de 2 pulgadas", "5", "15")],
                       "ai": "Resumen con IA", "ai_text": "El sábado fue tu mejor día. La pintura blanca se vende el doble los fines de semana: pídela antes del viernes."},
        "nfc_mock": {"tag": "Acerca tu celular", "biz": "Tu negocio", "pay": "Paga con Bre-B", "key": "@tunegocio", "copy": "Copiar llave",
                     "wa": "Enviar comprobante", "ig": "Ver Instagram"},
        "svc_note": "SAVA trabaja junto a tu facturador electrónico (Alegra, Siigo u otro). No lo reemplaza ni emite factura ante la DIAN.",
        # Cómo trabajamos
        "how_title": "Primero lo ves con tus productos. Después decides.",
        "how": [("Diagnóstico gratis", "Vamos a tu negocio 30 minutos y vemos dónde pierdes tiempo o dinero."),
                ("Demo con tus productos", "En menos de 48 horas ves el programa con tu catálogo, antes de comprar."),
                ("Instalación y compañía", "Capacitamos a tu equipo en tu local y seguimos contigo 6 meses.")],
        # Planes (sin precios)
        "plans_title": "Elige cómo empezar",
        "plans_lead": "El precio depende de tu negocio. Te enviamos la cotización por WhatsApp el mismo día.",
        "plans_cta": "Pedir cotización",
        "plans": [
            {"name": "SAVA Basic", "fit": "Negocios pequeños que quieren empezar ya",
             "items": ["Registro de productos y ventas", "Cuadre de caja y estadísticas del mes", "SAVA Care por 6 meses"],
             "wa": "Hola SAVA, quiero la cotización de SAVA Basic. Mi negocio y ciudad: "},
            {"name": "SAVA Stock, suscripción", "fit": "Negocios de hasta 10 personas", "main": "El que más recomendamos",
             "items": ["Con tu logo, tus colores y tu catálogo cargado", "Pedido sugerido, reportes y resúmenes con IA", "SAVA Care por 6 meses"],
             "wa": "Hola SAVA, quiero la cotización de SAVA Stock por suscripción. Mi negocio y ciudad: "},
            {"name": "SAVA Stock, licencia", "fit": "Empresas de más de 10 personas",
             "items": ["El programa queda de tu empresa, con usuarios por rol", "Instalación y capacitación incluidas", "SAVA Care por 12 meses y 2 etiquetas NFC"],
             "wa": "Hola SAVA, quiero la cotización de la licencia de SAVA Stock. Mi empresa y ciudad: "},
        ],
        # Preguntas
        "faq_title": "Antes de escribirnos",
        "faq": [
            ("¿Cuánto cuesta?", "Depende del tamaño de tu negocio y de lo que necesites. Escríbenos por WhatsApp y te enviamos la cotización el mismo día, sin compromiso."),
            ("¿SAVA reemplaza mi facturador electrónico?", "No. SAVA controla tu inventario, tus ventas y tus reportes, y trabaja junto a Alegra, Siigo o el facturador que ya usas. No emite factura ante la DIAN."),
            ("¿Y si mi equipo no sabe de computadores?", "Capacitamos a tu equipo en persona, en tu local y con tus propios productos. También les queda un manual y soporte por WhatsApp."),
            ("¿Qué pasa con la información de mi negocio?", "Es tuya y es reservada. Hacemos copias de seguridad y no mostramos los datos de un cliente a otro."),
        ],
        # Contacto: arma tu mensaje
        "cta_title": "Agenda tu diagnóstico gratis",
        "cta_lead": "Toca tus respuestas y el mensaje se escribe solo. Tú solo lo envías.",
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
        },
        "cta_preview": "Tu mensaje",
        "cta_wa": "Enviar por WhatsApp",
        "cta_ig": "Prefiero Instagram",
        "cta_hours": "Visitas de 9:00 a 12:00 y de 2:00 a 4:00 p. m. Confirmamos la hora por WhatsApp.",
        "cta_call": "Llamar",
        "cta_mail": "Correo",
        "cta_more": "También puedes",
        "bar_cta": "Agendar diagnóstico gratis",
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
                ("clientes", "Clients"), ("faq", "FAQ")],
        "nav_cta": "Book an assessment",
        "menu": "Menu",
        "wa_default": "Hi SAVA, I would like my free 30-min assessment. My business and city: ",
        "mail_subject": "Free assessment · SAVA Software",
        "mail_body": "Hi SAVA, I would like my free 30-min assessment.\n\nMy business and city: \nPhone: ",
        "hero_lema": "SAVA brings technology to your business to help it grow",
        "hero_title": "Your business,<br><em>under control.</em>",
        "hero_lead": "Inventory and sales software with your brand, on your computer and phone. We install it at your store and train your team.",
        "hero_wa": "Book a free assessment",
        "hero_ig": "Message on Instagram",
        "hero_note": "30 minutes, at your business, no strings attached. Buga, Tuluá and Cali, Colombia.",
        "promo": {
            "off": "off", "title": "inventory software", "until": "Only until December 31",
            "cta": "Get it", "plan_cta": "I want the discount", "wa_add": "with the 15% discount",
            "wa": "Hi SAVA, I would like the 15% discount on inventory software. My business and city: ",
            "terms": "15% off the software price: SAVA Basic and SAVA Stock (subscription or license). SAVA Care, SAVA Setup and SAVA NFC are not included. Applies to purchases confirmed by December 31, 2026 and cannot be combined with other discounts.",
        },
        "app": {
            "logo": "Your logo", "menu": ["Sell", "Inventory", "Cash count", "Reports"],
            "title": "New sale", "tag": "Sample", "search": "Scan or search a product", "scan": "LED bulb 9 W",
            "cart": [("Black electrical tape", "2"), ("Drywall screw 6 × 1", "50"), ("LED bulb 9 W", "4")],
            "pay": ["Cash", "Nequi", "Daviplata", "Card"], "charge": "Charge 56 units",
            "stock": "Inventory", "units": "units",
            "items": [("Black electrical tape", 38, 76), ("Drywall screw 6 × 1", 850, 85), ("LED bulb 9 W", 6, 12)],
            "alert": "6 LED bulbs left", "alert_sub": "Order 24 today so you don't miss a sale",
            "note": "Sample screen with made-up data.",
        },
        "clients_title": "Local businesses already working with SAVA",
        "svc_title": "Software to sell. A team to make it work.",
        "svc_wa": "Ask", "svc_por": "about",
        "svc_ig": "or on Instagram",
        "services": [
            {"key": "stock", "name": "Stock", "tag": "Inventory and sales",
             "line": "Inventory and sales, made for your business.",
             "how": ["Every sale updates your inventory on its own", "It tells you what to order before it runs out",
                     "Cash count, reports and AI summaries"],
             "wa": "Hi SAVA, I would like to know how SAVA Stock works for my business. My business and city: "},
            {"key": "nfc", "name": "NFC", "tag": "Your page with payments, one tap away",
             "line": "One tap and your customer is on your page.",
             "how": ["A web page with your logo and colors", "Customers pay you with Bre-B from any Colombian bank",
                     "Opens your WhatsApp and social media, no download"],
             "wa": "Hi SAVA, I would like to know how SAVA NFC works, the tag with my web page and payments. My business and city: "},
            {"key": "setup", "name": "Setup", "tag": "Installation and training",
             "line": "We don't just send you a link.",
             "how": ["We visit your store and leave it running", "We load your starting inventory",
                     "We train up to 10 people in person"],
             "wa": "Hi SAVA, I would like to know how SAVA Setup installation works. My business and city: "},
            {"key": "care", "name": "Care", "tag": "Support and upgrades for 6 months",
             "line": "If something fails, message us and we fix it.",
             "how": ["Direct support on WhatsApp", "Backups of your data",
                     "Fixes and upgrades for 6 months"],
             "wa": "Hi SAVA, I would like to know how SAVA Care support works. My business and city: "},
        ],
        "stock_mock": {"title": "What to order today", "cols": ["Product", "Left", "Order"],
                       "rows": [("LED bulb 9 W", "6", "24"), ("White paint, gallon", "2", "8"), ("2-inch brush", "5", "15")],
                       "ai": "AI summary", "ai_text": "Saturday was your best day. White paint sells twice as much on weekends: order it before Friday."},
        "nfc_mock": {"tag": "Tap your phone", "biz": "Your business", "pay": "Pay with Bre-B", "key": "@yourbusiness", "copy": "Copy key",
                     "wa": "Send receipt", "ig": "See Instagram"},
        "svc_note": "SAVA works alongside your e-invoicing tool (Alegra, Siigo or other). It does not replace it or issue DIAN invoices.",
        "how_title": "See it with your products first. Then decide.",
        "how": [("Free assessment", "We visit you for 30 minutes and find where you lose time and sales."),
                ("Demo with your products", "In under 48 hours you see the software with your catalog, before buying."),
                ("Installation and follow-up", "We train your team at your store and stay with you for 6 months.")],
        "plans_title": "Choose how to start",
        "plans_lead": "The price depends on your business. We send you the quote on WhatsApp the same day.",
        "plans_cta": "Get a quote",
        "plans": [
            {"name": "SAVA Basic", "fit": "Small businesses that want to start now",
             "items": ["Product and sales records", "Cash count and monthly statistics", "SAVA Care for 6 months"],
             "wa": "Hi SAVA, I would like a quote for SAVA Basic. My business and city: "},
            {"name": "SAVA Stock, subscription", "fit": "Businesses with up to 10 people", "main": "The one we recommend most",
             "items": ["Your logo, your colors and your catalog loaded", "Suggested orders, reports and AI summaries", "SAVA Care for 6 months"],
             "wa": "Hi SAVA, I would like a quote for the SAVA Stock subscription. My business and city: "},
            {"name": "SAVA Stock, license", "fit": "Companies with more than 10 people",
             "items": ["The software belongs to your company, with users by role", "Installation and training included", "SAVA Care for 12 months and 2 NFC tags"],
             "wa": "Hi SAVA, I would like a quote for the SAVA Stock license. My company and city: "},
        ],
        "faq_title": "Before you message us",
        "faq": [
            ("How much does it cost?", "It depends on the size of your business and what you need. Message us on WhatsApp and we will send you a quote the same day, no strings attached."),
            ("Does SAVA replace my e-invoicing tool?", "No. SAVA manages your inventory, sales and reports, and works alongside Alegra, Siigo or the tool you already use. It does not issue DIAN invoices."),
            ("What if my team is not good with computers?", "We train your team in person, at your store and with your own products. They also keep a manual and WhatsApp support."),
            ("What happens to my business data?", "It is yours and it is private. We make backups and never show one client's data to another."),
        ],
        "cta_title": "Book your free assessment",
        "cta_lead": "Tap your answers and the message writes itself. You just send it.",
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
        },
        "cta_preview": "Your message",
        "cta_wa": "Send on WhatsApp",
        "cta_ig": "I prefer Instagram",
        "cta_hours": "Visits from 9:00 to 12:00 and 2:00 to 4:00 p.m. We confirm the time on WhatsApp.",
        "cta_call": "Call",
        "cta_mail": "Email",
        "cta_more": "You can also",
        "bar_cta": "Book a free assessment",
        "footer_tag": "SAVA brings technology to your business to help it grow",
        "foot_cols": ["Products", "SAVA", "Contact"],
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "privacy_title": "Personal data policy",
        "privacy": "SAVA Software, represented by Joseph Javier Sánchez Acuña, uses the data you share with us on WhatsApp or Instagram (name, contact details and business information) only to answer your request, in accordance with Colombian Law 1581 of 2012. You can access, update, correct or request deletion of your data by writing to " + EMAIL + ".",
    },
}
