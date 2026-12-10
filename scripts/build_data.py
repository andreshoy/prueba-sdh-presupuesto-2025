"""Genera apps_script/Data.html: la base limpia embebida como JSON para el tablero.

Uso: uv run python scripts/build_data.py

El tablero no lee el Excel en tiempo de ejecución: este script es el único paso que convierte la base
(data/raw → limpieza y validación → JSON). Con acceso a BigQuery, Code.gs podría consultar una tabla
actualizada y este paso dejaría de ser necesario (ver README).
"""

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sdh_presupuesto.data import MONEY, RAW_XLSX, ROOT, clean, load_raw, tidy  # noqa: E402

OUT = ROOT / "apps_script" / "Data.html"

df = tidy(clean(load_raw()))
cols = ["Codigo Entidad", "Nombre Entidad", "Sector", "Tipo de Centro Gestor", "Tipo de Gasto", *MONEY]
rows = [
    [r["Codigo Entidad"], r["Nombre Entidad"], r["Sector"], r["Tipo de Centro Gestor"], r["Tipo de Gasto"],
     *[int(r[c]) for c in MONEY]]
    for _, r in df.iterrows()
]
meta = {
    "fuente": "Consolidado Histórico de Ejecuciones (SDH). Base_Ejecucion_Bogota_2025.xlsx, hoja Datos_2025",
    "vigencia": 2025,
    "precios": "Pesos corrientes",
    "filas": len(rows),
    "sha256_excel": hashlib.sha256(RAW_XLSX.read_bytes()).hexdigest()[:16],
    "totales": {c: int(df[c].sum()) for c in MONEY},
}
payload = json.dumps({"meta": meta, "cols": cols, "rows": rows}, ensure_ascii=False, separators=(",", ":"))
# "</" escapado para que el JSON no pueda cerrar la etiqueta <script>.
payload = payload.replace("</", "<\\/")
OUT.write_text(
    "<!-- Archivo generado por scripts/build_data.py. No editar a mano. -->\n"
    f"<script>window.SDH_DATA = {payload};</script>\n",
    encoding="utf-8",
)
print(f"{OUT.relative_to(ROOT)}: {len(rows)} filas, {OUT.stat().st_size / 1024:.1f} KB")
for c in MONEY:
    print(f"  {c}: {meta['totales'][c]:,}")
