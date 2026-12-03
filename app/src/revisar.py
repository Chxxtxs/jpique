"""Revisa la app ya armada antes de publicarla (GitHub la corre después de construir.py).

Falla si el código de la app o del service worker tiene errores de sintaxis,
o si el service worker pide un archivo que no existe (la app sin señal quedaría rota).
Necesita Node.js (GitHub ya lo trae).  Uso:  python app/src/revisar.py
"""
import json, os, re, subprocess, sys, tempfile

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
errores = []

html = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
scripts = re.findall(r"<script(?![^>]*(?:src|json))[^>]*>(.*?)</script>", html, re.S)
if not scripts:
    errores.append("index.html no tiene el código de la app")
for i, js in enumerate(scripts):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(js)
    r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
    os.unlink(f.name)
    if r.returncode:
        errores.append(f"error de sintaxis en el código de index.html (bloque {i + 1}):\n{r.stderr.strip()}")

r = subprocess.run(["node", "--check", os.path.join(RAIZ, "sw.js")], capture_output=True, text=True)
if r.returncode:
    errores.append("error de sintaxis en sw.js:\n" + r.stderr.strip())

sw = open(os.path.join(RAIZ, "sw.js"), encoding="utf-8").read()
m = re.search(r"const ARCHIVOS = (\[.*?\]);", sw, re.S)
if not m:
    errores.append("sw.js no tiene la lista de archivos")
else:
    faltan = [a for a in json.loads(m.group(1)) if a != "./" and not os.path.exists(os.path.join(RAIZ, a))]
    if faltan:
        errores.append("sw.js pide archivos que no existen: " + ", ".join(faltan))

for clave in ("version.json", "archivos.json"):
    try:
        json.load(open(os.path.join(RAIZ, clave), encoding="utf-8"))
    except Exception as e:
        errores.append(f"{clave} no es un JSON válido: {e}")

if errores:
    print("La app tiene problemas y no se publica:\n- " + "\n- ".join(errores))
    sys.exit(1)
print("Revisión OK: código sin errores de sintaxis y todos los archivos del modo sin señal existen.")
