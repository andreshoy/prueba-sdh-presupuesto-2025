"""Arma una vista previa local del tablero (dist/preview.html) sin desplegar en Apps Script.

Reemplaza las inclusiones del template (<?!= include('X'); ?>) por el contenido de cada archivo,
tal como lo hace Code.gs en el servidor.

Uso: uv run python scripts/preview.py   →   abrir dist/preview.html en el navegador
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "apps_script"
OUT = ROOT / "dist" / "preview.html"

html = (SRC / "index.html").read_text(encoding="utf-8")
html = re.sub(
    r"<\?!=\s*include\('(\w+)'\);?\s*\?>",
    lambda m: (SRC / f"{m.group(1)}.html").read_text(encoding="utf-8"),
    html,
)
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(OUT.relative_to(ROOT))
