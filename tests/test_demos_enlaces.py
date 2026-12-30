"""Demos de página de enlaces (redes, ubicación y reseñas de Google): sin pago y sin datos personales del local."""
import re
from pathlib import Path

import content

RAIZ = Path(__file__).resolve().parents[1]


def test_enlaces_logo_y_registro():
    for demo in content.LINK_DEMOS:  # hoy no hay ninguna publicada
        html = (RAIZ / "static" / demo["slug"]).read_text(encoding="utf-8")
        assert demo["url"].endswith("/" + demo["slug"]) and demo["name"] in html
        assert f'src="{demo["logo"]}"' in html and (RAIZ / "static" / demo["logo"]).exists()
        assert f'href="{demo["instagram"]}"' in html
        assert re.search(r'id="resena" href="https://search\.google\.com/local/writereview\?placeid=ChIJ[\w-]{23}"', html)
        assert demo["name"] not in {client["name"] for client in content.CLIENTS}


def test_no_cobra_y_el_whatsapp_es_el_registrado():
    for demo in content.LINK_DEMOS:  # hoy no hay ninguna publicada
        html = (RAIZ / "static" / demo["slug"]).read_text(encoding="utf-8")
        assert "data-llave" not in html and "Bre-B" not in html
        assert set(re.findall(r"wa\.me/(\d+)", html)) == {"573222074527", demo["whatsapp"]}  # SAVA (tarjeta) y el negocio
        assert "Demo de SAVA Software" in html and "no procesa pagos" in html
