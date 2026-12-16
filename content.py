"""Textos de la página de SAVA Software en español (es) e inglés (en).

Para cambiar un texto, edítalo aquí; app.py solo se encarga del diseño.
Los títulos, botones y etiquetas se muestran con Mayúscula Inicial desde el CSS.

Regla de SAVA (dic-2026): la web NO muestra precios. Cada servicio explica cómo
funciona y ofrece contacto directo por WhatsApp e Instagram; la cotización se
envía por WhatsApp.
"""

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


# Negocios que trabajan con SAVA (carrusel de logos, antes del contacto).
# Regla: solo aparecen los que tengan autorizacion escrita del dueño (autorizado=True).
# Para quitar uno, pon autorizado=False; para agregar uno, suma una línea y su logo en assets/clientes/.
CLIENTS = [
    {"name": "Ola Tata", "logo": "clientes/olatata.jpg", "instagram": "https://www.instagram.com/olatata_1",
     "es": "Bolsos y accesorios · Buga y Tuluá", "en": "Bags and accessories · Buga and Tuluá", "autorizado": True},
    {"name": "Apple CellPro", "logo": "clientes/applecellpro.png", "instagram": "https://www.instagram.com/applecellpro",
     "es": "Celulares y servicio técnico · Buga", "en": "Phones and repairs · Buga", "autorizado": True},
    {"name": "Buga Accesorios", "logo": "clientes/bugaaccesorios.png", "instagram": "https://www.instagram.com/bugaaccesorios",
     "es": "Accesorios y servicio técnico · Buga", "en": "Accessories and repairs · Buga", "autorizado": True},
    {"name": "NuwandaPlay", "logo": "clientes/nuwandaplay.jpg", "instagram": "https://www.instagram.com/nuwandaplay",
     "es": "Figuras y videojuegos · Buga", "en": "Figures and video games · Buga", "autorizado": True},
    {"name": "Forro Motos", "logo": "clientes/forromotos.png", "instagram": "https://www.instagram.com/forro_motos_",
     "es": "Tapizados de motocicleta · Buga", "en": "Motorcycle upholstery · Buga", "autorizado": True},
    {"name": "Humo & Grill", "logo": "clientes/humogrill.png", "instagram": "https://www.instagram.com/humogrill09",
     "es": "Ahumados y parrilla · Buga", "en": "Smokehouse and grill · Buga", "autorizado": True},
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


TEXT = {
    "es": {
        "page_title": "SAVA Software | SAVA lleva la tecnología a tu negocio para hacerlo crecer",
        "nav": [("servicios", "Productos"), ("como", "Cómo funciona"), ("clientes", "Clientes"), ("contacto", "Contacto")],
        "nav_cta": "Escríbenos",
        "wa_default": "Hola SAVA, quiero mi diagnóstico gratis de 30 min. Mi negocio y ciudad: ",
        "mail_subject": "Diagnóstico gratis · SAVA Software",
        "mail_body": "Hola SAVA, quiero mi diagnóstico gratis de 30 min.\n\nMi negocio y ciudad: \nTeléfono: ",
        # Portada
        "hero_eyebrow": "SAVA lleva la tecnología a tu negocio para hacerlo crecer · Buga · Tuluá · Cali",
        "hero_title": "Tu negocio,<br><span class='hl'>bajo control.</span>",
        "hero_lead": "Inventario y ventas en un programa con la marca de tu negocio. Lo instalamos en tu local y capacitamos a tu equipo.",
        "hero_wa": "Hablar por WhatsApp",
        "hero_ig": "Escribir por Instagram",
        "trust": ["Con tu logo y colores", "Instalado en tu local", "Soporte por WhatsApp"],
        # Cómo funciona
        "how_kicker": "Cómo funciona",
        "how_title": "De la primera charla a <span class='hl'>tu negocio en orden</span>",
        "how": [("Diagnóstico gratis", "30 minutos para entender tu negocio y lo que necesitas."),
                ("Demo con tus productos", "En 48 horas ves el programa con tu logo y tus productos."),
                ("Lo instalamos contigo", "Cargamos tu inventario y capacitamos a tu equipo en tu local.")],
        # Servicios
        "svc_kicker": "Productos",
        "svc_title": "Todo lo que tu negocio <span class='hl'>necesita para vender más</span>",
        "svc_wa": "WhatsApp",
        "svc_ig": "Instagram",
        "services": [
            {"key": "stock", "name": "Stock", "tag": "Inventario y ventas",
             "line": "Sabes qué tienes, qué vendiste y qué debes pedir, cada día.",
             "how": ["Vende escaneando o buscando el producto", "Te avisa antes de que algo se agote",
                     "Ventas por tienda, Instagram y WhatsApp", "Cuadre de caja y reportes del mes"],
             "wa": "Hola SAVA, quiero saber cómo funciona SAVA Stock para mi negocio. Mi negocio y ciudad: "},
            {"key": "nfc", "name": "NFC", "tag": "Más seguidores y reseñas",
             "line": "Tus clientes acercan el celular y llegan a tus redes o a dejarte una reseña.",
             "how": ["Una placa para tu mostrador o tus mesas", "Abre tu Instagram, WhatsApp o reseñas de Google",
                     "Funciona sin apps: solo acercar el celular", "La programamos con tu enlace"],
             "wa": "Hola SAVA, quiero saber cómo funcionan las etiquetas SAVA NFC para mi negocio. Mi negocio y ciudad: "},
            {"key": "setup", "name": "Setup", "tag": "Instalación y capacitación",
             "line": "Vamos a tu local, dejamos todo funcionando y enseñamos a tu equipo.",
             "how": ["Configuramos tus computadores y celulares", "Cargamos tu inventario inicial",
                     "Capacitamos a tu equipo con ejercicios reales", "Te dejamos el manual de uso"],
             "wa": "Hola SAVA, quiero saber cómo funciona la instalación SAVA Setup. Mi negocio y ciudad: "},
            {"key": "care", "name": "Care", "tag": "Soporte y mejoras",
             "line": "Tu programa siempre funcionando, con alguien que te responde.",
             "how": ["Soporte directo por WhatsApp", "Copias de seguridad de tu información",
                     "Corrección de fallas", "Mejoras al programa cada mes"],
             "wa": "Hola SAVA, quiero saber cómo funciona el soporte SAVA Care. Mi negocio y ciudad: "},
        ],
        "svc_note": "SAVA trabaja junto a tu facturador electrónico (Alegra, Siigo u otro); no lo reemplaza.",
        # Redes
        # Preguntas
        "faq_kicker": "Preguntas frecuentes",
        "faq_title": "Lo que más nos <span class='hl'>preguntan</span>",
        "faq": [
            ("¿Cuánto cuesta?", "Depende del tamaño de tu negocio y de lo que necesites. Escríbenos por WhatsApp y te enviamos la cotización el mismo día, sin compromiso."),
            ("¿SAVA reemplaza mi facturador electrónico?", "No. SAVA controla tu inventario, tus ventas y tus reportes, y trabaja junto a Alegra, Siigo o el facturador que ya usas. No emite factura ante la DIAN."),
            ("¿Funciona en el celular?", "Sí. Puedes vender, revisar tu inventario y ver tus reportes desde el computador o desde el celular."),
            ("¿Dónde trabajan?", "En Buga, Tuluá y Cali, con instalación y capacitación presencial en tu negocio."),
        ],
        # Clientes
        "clients_kicker": "Clientes",
        "clients_title": "Negocios que ya <span class='hl'>confían en SAVA</span>",
        # Contacto
        "cta_kicker": "Contacto",
        "cta_title": "Agenda tu <span class='hl'>diagnóstico gratis</span>",
        "cta_chips": ["30 minutos", "Gratis", "Sin compromiso"],
        "cta_lead": "Escríbenos por donde prefieras. Respondemos rápido y te enviamos la cotización sin compromiso.",
        "cta_wa": "WhatsApp",
        "cta_wa_sub": "El mensaje ya va escrito",
        "cta_ig": "Instagram",
        "cta_ig_sub": "Escríbenos a @savasoftware",
        "cta_call": "Llamar",
        "cta_mail": "Correo",
        "cta_more": "También estamos en",
        # Pie de página
        "footer_tag": "SAVA lleva la tecnología a tu negocio para hacerlo crecer",
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "follow": "Síguenos",
        "privacy_title": "Tratamiento de datos personales",
        "privacy": "SAVA Software, representada por Joseph Javier Sánchez Acuña, usa los datos que nos compartes por WhatsApp o Instagram (nombre, contacto y datos de tu negocio) solo para responder tu solicitud, conforme a la Ley 1581 de 2012. Puedes conocer, actualizar, rectificar o pedir la eliminación de tus datos escribiendo a " + EMAIL + ".",
    },
    "en": {
        "page_title": "SAVA Software | SAVA brings technology to your business to help it grow",
        "nav": [("servicios", "Products"), ("como", "How it works"), ("clientes", "Clients"), ("contacto", "Contact")],
        "nav_cta": "Message us",
        "wa_default": "Hi SAVA, I would like my free 30-min assessment. My business and city: ",
        "mail_subject": "Free assessment · SAVA Software",
        "mail_body": "Hi SAVA, I would like my free 30-min assessment.\n\nMy business and city: \nPhone: ",
        "hero_eyebrow": "SAVA brings technology to your business to help it grow · Valle del Cauca, Colombia",
        "hero_title": "Your business,<br><span class='hl'>under control.</span>",
        "hero_lead": "Inventory and sales software with your business's brand. We install it on site and train your team.",
        "hero_wa": "Chat on WhatsApp",
        "hero_ig": "Message on Instagram",
        "trust": ["Your logo and colors", "Installed on site", "WhatsApp support"],
        "how_kicker": "How it works",
        "how_title": "From the first chat to <span class='hl'>an organized business</span>",
        "how": [("Free assessment", "30 minutes to understand your business and what you need."),
                ("Demo with your products", "In 48 hours you see the software with your logo and products."),
                ("We install it with you", "We load your inventory and train your team on site.")],
        "svc_kicker": "Products",
        "svc_title": "Everything your business <span class='hl'>needs to sell more</span>",
        "svc_wa": "WhatsApp",
        "svc_ig": "Instagram",
        "services": [
            {"key": "stock", "name": "Stock", "tag": "Inventory and sales",
             "line": "Know what you have, what you sold and what to reorder, every day.",
             "how": ["Sell by scanning or searching the product", "Get alerts before anything runs out",
                     "Sales in store, on Instagram and WhatsApp", "Daily cash count and monthly reports"],
             "wa": "Hi SAVA, I would like to know how SAVA Stock works for my business. My business and city: "},
            {"key": "nfc", "name": "NFC", "tag": "More followers and reviews",
             "line": "Customers tap their phone and land on your social media or leave you a review.",
             "how": ["A tag for your counter or tables", "Opens your Instagram, WhatsApp or Google reviews",
                     "No app needed: just tap the phone", "We program it with your link"],
             "wa": "Hi SAVA, I would like to know how SAVA NFC tags work for my business. My business and city: "},
            {"key": "setup", "name": "Setup", "tag": "Installation and training",
             "line": "We visit your store, leave everything running and train your team.",
             "how": ["We set up your computers and phones", "We load your starting inventory",
                     "We train your team with real exercises", "You get a user manual"],
             "wa": "Hi SAVA, I would like to know how SAVA Setup installation works. My business and city: "},
            {"key": "care", "name": "Care", "tag": "Support and upgrades",
             "line": "Your software always running, with someone who answers.",
             "how": ["Direct support on WhatsApp", "Backups of your data",
                     "Bug fixes", "Software upgrades every month"],
             "wa": "Hi SAVA, I would like to know how SAVA Care support works. My business and city: "},
        ],
        "svc_note": "SAVA works alongside your e-invoicing tool (Alegra, Siigo or other); it does not replace it.",
        "faq_kicker": "FAQ",
        "faq_title": "What people <span class='hl'>ask us</span>",
        "faq": [
            ("How much does it cost?", "It depends on the size of your business and what you need. Message us on WhatsApp and we will send you a quote the same day, no strings attached."),
            ("Does SAVA replace my e-invoicing tool?", "No. SAVA manages your inventory, sales and reports, and works alongside Alegra, Siigo or the tool you already use. It does not issue DIAN invoices."),
            ("Does it work on my phone?", "Yes. You can sell, check your inventory and see your reports from a computer or a phone."),
            ("Where do you work?", "In Buga, Tuluá and Cali (Valle del Cauca, Colombia), with on-site installation and training."),
        ],
        "clients_kicker": "Clients",
        "clients_title": "Businesses that already <span class='hl'>trust SAVA</span>",
        "cta_kicker": "Contact",
        "cta_title": "Book your <span class='hl'>free assessment</span>",
        "cta_chips": ["30 minutes", "Free", "No strings attached"],
        "cta_lead": "Reach us wherever you prefer. We answer fast and send you a quote with no strings attached.",
        "cta_wa": "WhatsApp",
        "cta_wa_sub": "Your message is ready to send",
        "cta_ig": "Instagram",
        "cta_ig_sub": "Message @savasoftware",
        "cta_call": "Call",
        "cta_mail": "Email",
        "cta_more": "Also on",
        "footer_tag": "SAVA brings technology to your business to help it grow",
        "footer_rights": "© 2026 SAVA Software · Buga, Valle del Cauca, Colombia",
        "follow": "Follow us",
        "privacy_title": "Personal data policy",
        "privacy": "SAVA Software, represented by Joseph Javier Sánchez Acuña, uses the data you share with us on WhatsApp or Instagram (name, contact details and business information) only to answer your request, in accordance with Colombian Law 1581 of 2012. You can access, update, correct or request deletion of your data by writing to " + EMAIL + ".",
    },
}
