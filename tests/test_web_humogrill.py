"""Web definitiva de Humo & Grill (cliente de SAVA): carta oficial, WhatsApp del local y llave pendiente."""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
HTML = (RAIZ / "static" / "humogrill.html").read_text(encoding="utf-8")
ROBOT = (RAIZ / "tools" / "despertar_apps.py").read_text(encoding="utf-8")


def carta():
    m = re.search(r"var MENU=(\[.*?\]);\n", HTML, re.DOTALL)
    assert m, "falta la carta"
    return json.loads(m.group(1))


def test_datos_de_pago_dados_por_el_local():
    assert 'data-whatsapp="573178385671"' in HTML
    assert 'data-llave="1115078432"' in HTML
    assert 'data-entidad="Bold"' in HTML
    assert 'data-titular="Cindy Gómez"' in HTML
    assert "317 838 5671" in HTML
    # El WhatsApp de SAVA solo va en el crédito discreto del pie; pedidos y pagos van al local.
    assert HTML.count("573222074527") == 1
    assert '<a class="sava" href="https://wa.me/573222074527"' in HTML


def test_carta_completa_con_precios_de_la_carta_oficial():
    platos = {it["n"]: it["p"] for c in carta() for it in c["items"]}
    esperados = {
        "Papas Volcano": 12000, "Papas Pulled Pork": 18000, "Panceta": 22000,
        "Desgranado Humo Grill": 35000, "Pancook Mixto": 37000, "Pancook Stroganoff": 39000,
        "Ahumada": 26000, "Blue Hell": 35000, "Casanova": 29000, "American Style": 32000,
        "Despelucada": 29000, "Montañera": 29000,
        "Jhonnie Walker": 27000, "El Condenado": 27000, "Perra Sabrosa": 27000,
        "Aplastado de Pollo": 22000, "Sándwich TNT": 25000, "Sándwich Deluxe": 27000, "Sweet Fries": 35000,
        "New York Steak": 80000, "Baby Beef": 40000, "Lomo Caracho": 45000, "Parrillada Humo": 45000,
        "Filete de Ensueño": 36000,
        "Filete de Pollo": 27000, "Bondiola al Barril": 35000, "Costilla Ahumada": 40000,
        "Picada x2": 68000, "Picada x4": 140000,
        "Chispa Burger": 27000, "Rocket Dog": 27000, "Deditos de Pollo": 28000,
        "Maíz": 5000, "Papas": 7000, "Queso americano": 4000, "Tocineta": 5000, "Pollo desmechado": 8000,
        "Carne": 10000,
        "Coca-Cola 400 ml": 5000, "Coca-Cola 1,5 L": 10000, "Jugo Hit personal": 6000, "Agua": 4000,
        "H2O": 5000, "Agua con gas": 4000, "Cerveza": 7000, "Cerveza michelada": 8000,
        "Soda Jamaica": 15000, "Néctar de verano": 15000, "Trilogía de rubí": 15000, "Soda michelada": 8000,
        "Limonada natural": 8000, "Limonada de coco": 15000, "Limonada de cereza": 15000,
    }
    assert platos == esperados


def test_precios_enteros_e_ids_unicos():
    ids = [it["id"] for c in carta() for it in c["items"]]
    assert len(ids) == len(set(ids))
    for c in carta():
        for it in c["items"]:
            assert isinstance(it["p"], int) and it["p"] > 0, it["n"]


def test_pedido_por_whatsapp_sin_cobrar_ni_enviar_datos():
    assert 'id="pedido"' in HTML and 'id="cartbar"' in HTML
    assert "no procesa pagos" in HTML and "no se envía nada a servidores" in HTML
    assert 'method="post"' not in HTML.lower()
    assert "fetch(" not in HTML and "XMLHttpRequest" not in HTML


def test_datos_del_local():
    for dato in ("Cra. 9 con Calle 17 Sur", "antiguo Barco", "Buga, Valle del Cauca", "Domicilio",
                 "instagram.com/humogrill09", "Expertos en ahumados"):
        assert dato in HTML, dato


def test_esta_en_el_robot():
    assert "https://savasoftware.streamlit.app/~/+/app/static/humogrill.html" in ROBOT


def test_logo_hd_existe():
    assert (RAIZ / "static" / "humogrill-logo-hd.webp").exists()


def test_pago_bre_b_visible_y_conectado_al_pedido():
    assert 'id="pagar"' in HTML and 'id="breb" hidden' not in HTML
    for paso in ("Copia la llave", "Abre tu banco y paga", "Envía el comprobante"):
        assert paso in HTML, paso
    assert 'id="go-pay"' in HTML and 'id="valor"' in HTML, "falta ir a pagar desde el pedido o el valor libre"
    assert 'href="#pagar"' in HTML


def test_pagina_liviana():
    assert "<canvas" not in HTML
    assert "backdrop-filter" not in HTML
    assert "filter:blur" not in HTML
    assert len(HTML.encode()) < 70_000


def test_la_demo_vieja_ya_no_existe():
    assert not (RAIZ / "static" / "demo-humo-grill.html").exists()
    assert "demo-humo-grill" not in ROBOT


def test_pedido_a_la_mesa():
    assert "['Recoger en el local','Domicilio','Mesa']" in HTML
    assert 'id="mesa"' in HTML and "Escribe el número de mesa" in HTML
    assert "'Mesa: '+val('mesa')" in HTML


def test_enviar_pedido_por_whatsapp_es_la_opcion_principal():
    pie = HTML.split('<footer>', 1)[1].split('</footer>', 1)[0]
    assert pie.index('id="only-order"') < pie.index('id="go-pay"'), "WhatsApp va primero"
    assert 'class="send" id="only-order"' in pie and 'class="alt" id="go-pay"' in pie
    assert "Enviar pedido por WhatsApp" in pie
