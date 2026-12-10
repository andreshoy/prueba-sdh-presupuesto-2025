"""Carga, limpieza y validación de la base de ejecución presupuestal de Bogotá 2025."""

from __future__ import annotations

import unicodedata
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW_XLSX = ROOT / "data" / "raw" / "Base_Ejecucion_Bogota_2025.xlsx"
PROCESSED_CSV = ROOT / "data" / "processed" / "ejecucion_2025.csv"

SHEET = "Datos_2025"
MONEY = ["Presupuesto Inicial", "Presupuesto Disponible", "Compromisos", "Giros"]
PCT = ["% Compromisos", "% Giros"]
TEXT = ["Plan de Gobierno", "Entidad", "Sector", "Tipo de Centro Gestor", "Tipo de Gasto", "Valor Precios"]

# Correcciones de erratas en categorías (el archivo crudo no se modifica).
FIXES = {"Tipo de Centro Gestor": {"Administración Centrral": "Administración Central"}}


def _find_header(raw: pd.DataFrame) -> int:
    for i, row in raw.iterrows():
        if "Vigencia" in row.values:
            return int(i)
    raise ValueError("No se encontró la fila de encabezado ('Vigencia').")


def load_raw(path: Path = RAW_XLSX) -> pd.DataFrame:
    """Lee la hoja tal cual: detecta el encabezado y descarta columnas y filas vacías."""
    raw = pd.read_excel(path, sheet_name=SHEET, header=None)
    h = _find_header(raw)
    df = raw.iloc[h + 1 :].copy()
    df.columns = raw.iloc[h]
    df = df.loc[:, df.columns.notna()].dropna(how="all").reset_index(drop=True)
    df.columns = [str(c).strip() for c in df.columns]
    return df


def _to_number(s: pd.Series) -> pd.Series:
    if s.dtype == object:
        s = s.astype(str).str.strip().str.replace("%", "", regex=False).replace({"": None, "nan": None})
        num = pd.to_numeric(s, errors="coerce")
        return num
    return pd.to_numeric(s, errors="coerce")


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Tipos, recorte de espacios, corrección de erratas y columnas derivadas."""
    out = df.copy()
    for c in TEXT:
        out[c] = out[c].astype(str).str.strip()
    for c, mapping in FIXES.items():
        out[c] = out[c].replace(mapping)
    out["Vigencia"] = pd.to_numeric(out["Vigencia"], errors="raise").astype(int)
    for c in MONEY:
        out[c] = _to_number(out[c])
    for c in PCT:
        out[c] = _to_number(out[c])
    code = out["Entidad"].str.extract(r"^(\d{3,4})-(.*)$")
    out["Codigo Entidad"] = code[0]
    out["Nombre Entidad"] = code[1].str.strip()
    return out


def validate(df: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla de chequeos: nombre, filas que fallan y detalle."""
    checks = []

    def add(name: str, mask: pd.Series, detail: str = "") -> None:
        checks.append({"chequeo": name, "filas_con_problema": int(mask.sum()), "detalle": detail})

    add("Valores monetarios nulos", df[MONEY].isna().any(axis=1))
    add("Valores monetarios negativos", (df[MONEY] < 0).any(axis=1))
    add("Duplicados entidad × tipo de gasto", df.duplicated(["Entidad", "Tipo de Gasto"], keep=False))
    add("Compromisos > Presupuesto disponible", df["Compromisos"] > df["Presupuesto Disponible"] + 0.5)
    add("Giros > Compromisos", df["Giros"] > df["Compromisos"] + 0.5)
    disp = df["Presupuesto Disponible"].where(df["Presupuesto Disponible"] != 0)
    for pct, num in (("% Compromisos", "Compromisos"), ("% Giros", "Giros")):
        rec = df[num] / disp
        both_na = rec.isna() & df[pct].isna()
        diff = (rec - df[pct]).abs()
        add(f"{pct} reportado ≠ recalculado (|dif| > 1e-6)", ~both_na & ~(diff <= 1e-6),
            "recalculado = valor / Presupuesto Disponible")
    add("% nulo o no numérico en el original", df[PCT].isna().any(axis=1))
    add("Presupuesto disponible = 0", df["Presupuesto Disponible"] == 0)
    add("Vigencia ≠ 2025", df["Vigencia"] != 2025)
    add("Valor Precios ≠ Corrientes", df["Valor Precios"] != "Corrientes")
    return pd.DataFrame(checks)


def tidy(df: pd.DataFrame) -> pd.DataFrame:
    """Base final para el tablero: % recalculados desde los valores (fuente única de verdad)."""
    out = df.copy()
    disp = out["Presupuesto Disponible"].where(out["Presupuesto Disponible"] != 0)
    out["% Compromisos"] = (out["Compromisos"] / disp).round(6)
    out["% Giros"] = (out["Giros"] / disp).round(6)
    cols = ["Vigencia", "Codigo Entidad", "Nombre Entidad", "Entidad", "Sector", "Tipo de Centro Gestor",
            "Tipo de Gasto", "Presupuesto Inicial", "Presupuesto Disponible", "Compromisos", "Giros",
            "% Compromisos", "% Giros"]
    return out[cols]


def strip_accents(s: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFD", s) if unicodedata.category(ch) != "Mn")
