"""Valida la base cruda, muestra totales y exporta la base limpia que carga el tablero.

Uso: uv run python scripts/validate_data.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402

from sdh_presupuesto.data import MONEY, PROCESSED_CSV, clean, load_raw, tidy, validate  # noqa: E402

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 20)

raw = load_raw()
df = clean(raw)
print(f"Filas: {len(df)} · Entidades: {df['Entidad'].nunique()} · Sectores: {df['Sector'].nunique()}")
print("\n== Chequeos de calidad ==")
print(validate(df).to_string(index=False))

bad = df[df["% Compromisos"].isna() | df["% Giros"].isna()]
if len(bad):
    print("\nFilas con % no numérico en el original:")
    print(bad[["Entidad", "Tipo de Gasto", "Presupuesto Disponible", "% Compromisos", "% Giros"]].to_string())
    print("Valores crudos:", raw.loc[bad.index, ["% Compromisos", "% Giros"]].to_dict("records"))

print("\n== Totales (billones de pesos corrientes) ==")
tot = df[MONEY].sum() / 1e12
print(tot.round(3).to_string())
print(f"Ejecución (compromisos/disponible): {df['Compromisos'].sum() / df['Presupuesto Disponible'].sum():.4f}")
print(f"Giros/disponible: {df['Giros'].sum() / df['Presupuesto Disponible'].sum():.4f}")

for dim in ["Tipo de Gasto", "Tipo de Centro Gestor", "Sector"]:
    g = df.groupby(dim)[MONEY].sum()
    g["% Comp"] = g["Compromisos"] / g["Presupuesto Disponible"]
    g["% Giros"] = g["Giros"] / g["Presupuesto Disponible"]
    g["Var disp/ini"] = g["Presupuesto Disponible"] / g["Presupuesto Inicial"] - 1
    g[MONEY] = g[MONEY] / 1e9
    print(f"\n== Por {dim} (miles de millones) ==")
    print(g.sort_values("Presupuesto Disponible", ascending=False).round(3).to_string())

out = tidy(df)
PROCESSED_CSV.parent.mkdir(parents=True, exist_ok=True)
out.to_csv(PROCESSED_CSV, index=False, encoding="utf-8")
print(f"\nExportado: {PROCESSED_CSV.relative_to(PROCESSED_CSV.parents[2])} ({len(out)} filas)")
