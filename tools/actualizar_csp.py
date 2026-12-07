"""Recalcula la Content-Security-Policy de las páginas de pago estáticas.

Uso:  python tools/actualizar_csp.py static/pagar-<cliente>.html [...]

La CSP solo deja correr los <script> en línea cuyo hash sha256 coincide.
Hay que correr esto cada vez que se edite un <script> de la página.
"""
import base64
import hashlib
import re
import sys

BASE = ("default-src 'none'; script-src {hashes}; style-src 'unsafe-inline'; img-src {img}; "
        "base-uri 'none'; form-action 'none'; object-src 'none'; connect-src 'none'; "
        "manifest-src 'none'; worker-src 'none'; upgrade-insecure-requests; "
        "require-trusted-types-for 'script'; trusted-types 'none'")
META = re.compile(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">|<!--CSP-->')


def csp_para(html: str) -> str:
    sin_comentarios = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    scripts = re.findall(r"<script>(.*?)</script>", sin_comentarios, re.S)
    hashes = " ".join("'sha256-%s'" % base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
                      for s in scripts)
    # Las imágenes incrustadas (data:image/...) solo se permiten en la página que las usa.
    img = "'self' data:" if re.search(r'src="data:image/', sin_comentarios) else "'self'"
    return BASE.format(hashes=hashes, img=img)


def actualizar(ruta: str) -> None:
    html = open(ruta, encoding="utf-8").read()
    if not META.search(html):
        sys.exit(f"{ruta}: falta <!--CSP--> o la etiqueta CSP")
    nuevo = META.sub('<meta http-equiv="Content-Security-Policy" content="%s">' % csp_para(html), html, count=1)
    open(ruta, "w", encoding="utf-8").write(nuevo)
    print("CSP actualizada:", ruta)


if __name__ == "__main__":
    for r in sys.argv[1:]:
        actualizar(r)
