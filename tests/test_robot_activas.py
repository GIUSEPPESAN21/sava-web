"""El robot que mantiene activas las apps debe vigilar TODAS las páginas de pago."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ROBOT = (RAIZ / "tools" / "despertar_apps.py").read_text(encoding="utf-8")
FLUJO = (RAIZ / ".github" / "workflows" / "mantener-activas.yml").read_text(encoding="utf-8")


def test_cada_pagina_de_pago_esta_en_el_robot():
    for pagina in sorted((RAIZ / "static").glob("pagar*.html")):
        url = f"https://savasoftware.streamlit.app/~/+/app/static/{pagina.name}"
        assert url in ROBOT, f"agrega {url} a PAGINAS_DE_PAGO en tools/despertar_apps.py"


def test_cada_demo_esta_en_el_robot_y_en_el_registro():
    import sys
    sys.path.insert(0, str(RAIZ))
    import content

    for demo in content.LOCAL_DEMOS + content.LINK_DEMOS:
        assert demo["url"] in ROBOT, f"agrega {demo['url']} a PAGINAS_DEMO en tools/despertar_apps.py"
        assert demo["slug"] in ROBOT
        assert f'"{demo["url"]}", "{demo["name"]}"' in ROBOT


def test_robot_verifica_el_nombre_de_la_pagina(monkeypatch):
    import importlib.util
    import sys
    import types

    sync_api = types.ModuleType("playwright.sync_api")
    sync_api.TimeoutError = TimeoutError
    sync_api.sync_playwright = lambda: None
    package = types.ModuleType("playwright")
    package.sync_api = sync_api
    monkeypatch.setitem(sys.modules, "playwright", package)
    monkeypatch.setitem(sys.modules, "playwright.sync_api", sync_api)
    spec = importlib.util.spec_from_file_location("despertar_apps_test", RAIZ / "tools" / "despertar_apps.py")
    robot = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(robot)

    class Response:
        status = 200

    class Page:
        def __init__(self, html):
            self.html = html

        def goto(self, url, wait_until, timeout):
            return Response()

        def content(self):
            return self.html

        def wait_for_timeout(self, _milliseconds):
            pass

    ok, _ = robot.pagina_ok(Page("<title>Red Wings</title>"), "https://example.test", "Red Wings")
    assert ok
    ok, motivo = robot.pagina_ok(Page("<title>otra ruta</title>"), "https://example.test", "Red Wings")
    assert not ok and "Red Wings" in motivo

    class Locator:
        def __init__(self, visible_count):
            self.visible_count = visible_count

        def count(self):
            return self.visible_count

    class Frame:
        def get_by_role(self, *_args, **_kwargs):
            return Locator(0)

        def locator(self, _selector):
            return Locator(1)

    awake_page = Page("<title>app lista</title>")
    awake_page.frames = [Frame()]
    assert robot.despertar(awake_page, "https://example.test")


def test_vigila_las_dos_apps():
    assert '"https://olatata.streamlit.app/"' in ROBOT
    assert '"https://savasoftware.streamlit.app/"' in ROBOT


def test_corre_al_menos_cada_hora():
    """Streamlit duerme las apps a las 12 h; GitHub puede saltarse corridas, así que va cada hora."""
    m = re.search(r'cron: "(\d+) (\S+) \* \* \*"', FLUJO)
    assert m and m.group(2) == "*"


def test_robot_vigila_las_comandas_de_humo_grill():
    """La página de comandas se usa a diario en el local: si la app se duerme, no imprimen pedidos."""
    url = "https://savasoftware.streamlit.app/~/+/app/static/humogrill-comandas.html"
    assert (RAIZ / "static" / "humogrill-comandas.html").exists()
    assert f'"{url}", "Comandas"' in ROBOT
    assert "Comandas" in (RAIZ / "static" / "humogrill-comandas.html").read_text(encoding="utf-8")


def test_robot_se_puede_disparar_desde_afuera():
    """cron-job.org dispara el robot por la API de GitHub: necesita workflow_dispatch."""
    assert "workflow_dispatch" in FLUJO


def test_robot_cubre_las_demos_de_los_planes():
    for app in ("sava-basic", "sava-stock", "sava-stock-licencia"):
        assert f'"https://{app}.streamlit.app/"' in ROBOT, app


def _cargar_robot(monkeypatch):
    import importlib.util
    import sys
    import types

    sync_api = types.ModuleType("playwright.sync_api")
    sync_api.TimeoutError = TimeoutError
    sync_api.sync_playwright = lambda: None
    package = types.ModuleType("playwright")
    package.sync_api = sync_api
    monkeypatch.setitem(sys.modules, "playwright", package)
    monkeypatch.setitem(sys.modules, "playwright.sync_api", sync_api)
    spec = importlib.util.spec_from_file_location("despertar_apps_reintento", RAIZ / "tools" / "despertar_apps.py")
    robot = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(robot)
    return robot


def test_app_lenta_se_reintenta_y_no_cuenta_como_falla(monkeypatch):
    """LaQuinta tardó más de 240 s el 10 dic 2026: un segundo intento evita la falsa alarma."""
    robot = _cargar_robot(monkeypatch)
    intentos = {}

    def falso_despertar(_page, url):
        intentos[url] = intentos.get(url, 0) + 1
        return url != "lenta" or intentos[url] >= 2

    assert robot.despertar_todas(None, ["rapida", "lenta"], falso_despertar) == []
    assert intentos == {"rapida": 1, "lenta": 2}


def test_app_que_no_arranca_dos_veces_si_es_falla(monkeypatch):
    robot = _cargar_robot(monkeypatch)
    assert robot.despertar_todas(None, ["ok", "caida"], lambda _p, u: u == "ok") == ["caida"]


def test_robot_se_reactiva_para_que_github_no_lo_desactive():
    """GitHub desactiva los flujos programados tras 60 días sin commits."""
    assert "actions: write" in FLUJO
    assert "actions/workflows/mantener-activas.yml/enable" in FLUJO
    paso = FLUJO.split("Evitar que GitHub desactive este robot", 1)[1]
    assert "if: always()" in paso


def test_relevo_encadena_el_robot_sin_depender_del_cron():
    """El cron de GitHub dejó huecos de hasta 17 h (dic 2026); el relevo relanza el robot cada ~3 h."""
    texto = (RAIZ / ".github" / "workflows" / "mantener-activas.yml").read_text(encoding="utf-8")
    despertar, relevo = texto.split("\n  relevo:\n", 1)
    assert "needs: despertar" in relevo and "if: always()" in relevo
    assert "sleep 10800" in relevo and "timeout-minutes: 200" in relevo
    assert "mantener-activas.yml/dispatches" in relevo
    assert "select(.id > $MIA" in relevo, "sin esto se multiplicarían las cadenas"
    # El relevo no puede estar en el grupo de concurrencia, o dejaría en cola las corridas programadas
    assert "concurrency" not in relevo and "\nconcurrency" not in despertar
    assert "    concurrency:\n      group: mantener-activas" in despertar

def test_flujos_con_permisos_minimos():
    for ruta in (RAIZ / ".github" / "workflows").glob("*.yml"):
        assert "\npermissions:" in ruta.read_text(encoding="utf-8"), ruta.name


def test_robot_cubre_la_app_de_fidelizacion():
    assert '"https://sava-fidelizacion.streamlit.app/"' in ROBOT


def test_pagina_que_tropieza_una_vez_se_reintenta(monkeypatch):
    """Un tropiezo pasajero de Streamlit no debe contar como falla."""
    robot = _cargar_robot(monkeypatch)
    intentos = {}

    def falsa_revision(_page, url, _texto):
        intentos[url] = intentos.get(url, 0) + 1
        return (url != "lenta" or intentos[url] >= 2), "ok"

    fallas = robot.revisar_paginas(None, [("rapida", "x"), ("lenta", "x")], falsa_revision)
    assert fallas == [] and intentos == {"rapida": 1, "lenta": 2}
    assert robot.revisar_paginas(None, [("caida", "x")], lambda *_: (False, "HTTP 404")) == [("caida", "HTTP 404")]


def test_en_github_una_falla_no_manda_correo(monkeypatch, tmp_path):
    """Pedido de Joseph (27 dic 2026): sin correos de "Run failed"; la falla queda como aviso en la corrida."""
    robot = _cargar_robot(monkeypatch)
    resumen = tmp_path / "resumen.md"
    entorno = {"GITHUB_ACTIONS": "true", "GITHUB_STEP_SUMMARY": str(resumen)}
    assert robot.reportar([("https://x.test/a.html", "HTTP 404")], entorno) == 0
    assert "https://x.test/a.html" in resumen.read_text(encoding="utf-8")
    assert robot.reportar([], entorno) == 0
    # Fuera de GitHub (a mano) sí termina con error
    assert robot.reportar([("https://x.test/a.html", "HTTP 404")], {}) == 1


def test_pasos_del_robot_no_ponen_la_corrida_en_rojo():
    for paso in ("Instalar navegador", "Despertar apps y verificar páginas de pago",
                 "Lanzar la siguiente corrida (si nadie más lo hizo)"):
        bloque = FLUJO.split(f"- name: {paso}\n", 1)[1].split("\n      - name:", 1)[0]
        assert "continue-on-error: true" in bloque, paso


def test_robot_cubre_sava_master():
    """SAVA Master se dormía porque no estaba en la lista (27 dic 2026)."""
    assert '"https://sava-master.streamlit.app/"' in ROBOT
