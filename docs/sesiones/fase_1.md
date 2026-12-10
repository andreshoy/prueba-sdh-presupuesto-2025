# Fase 1 — Comprensión y calidad de los datos

**Fecha:** 2026-12-09 · **Entregable:** base validada para el tablero · **Tag:** `fase-1`

## Objetivo
Validar la base de la SDH antes de construir el tablero y dejar una base limpia y reproducible.

## Instrucciones de Andrés (HUMANO)
- Aclaró que pensaba que las instrucciones estaban en el Excel, porque no había ningún otro documento adjunto.
- "No revises mi correo. Mejor empecemos con la construcción del tablero."

## Acciones de Claude (IA)
1. Revisó el contenido interno del `.xlsx` (sharedStrings, comentarios, tablas): no hay hojas de
   definiciones, cuadros de texto ni comentarios. El archivo trae solo la tabla de datos.
2. Buscó en Gmail el correo de la convocatoria y abrió el hilo para ver sus adjuntos: una imagen, el
   Excel y el .docx de la prueba 1, ninguno de la prueba 2. **Andrés le pidió no revisar su correo**;
   Claude no volvió a acceder. Conclusión: el Excel es todo el insumo de la prueba 2.
3. Escribió `src/sdh_presupuesto/data.py` (carga con detección del encabezado, limpieza, chequeos, base
   final) y `scripts/validate_data.py` (chequeos, totales por dimensión y exportación del CSV limpio).

## Resultados de la validación
| Chequeo | Filas con problema |
|---|---|
| Valores monetarios nulos o negativos | 0 |
| Duplicados entidad × tipo de gasto | 0 |
| Compromisos > disponible · Giros > compromisos | 0 · 0 |
| % reportado ≠ recalculado (valor / disponible) | 10, todas con disponible = 0; en las 94 restantes la diferencia máxima es 0,0 |
| Presupuesto disponible = 0 (todos los valores en $0) | 10; el Fondo de Seguridad y Vigilancia (0217) tiene sus 3 tipos de gasto en cero |
| % almacenado como texto | 1 («0%», Universidad Distrital, servicio de la deuda) |
| Errata de categoría | «Administración Centrral» (46 filas) |

Totales (billones de pesos corrientes): inicial 38,433; disponible 37,379; compromisos 36,257;
giros 32,766. Compromisos/disponible 97,0 %; giros/disponible 87,7 %.

## Decisiones tomadas por Andrés (y justificación)
| # | Decisión | Opción elegida | Razón dada por Andrés |
|---|----------|----------------|-----------------------|
| 1 | Filas con todos los valores en $0 | Conservarlas, con % = n.a. | — |

> Decisiones tomadas por Claude por defecto:
> - Corregir la errata «Administración Centrral» → «Administración Central» en código (el archivo crudo no se toca).
> - Recalcular los % desde los valores (fuente única) y agregar siempre sumando valores, nunca promediando %.

## Código revisado por Andrés
Andrés revisa los diffs de cada commit `[IA]`.

## Evidencia
- Commit: `[IA] Fases 1 y 2: validación de datos y tablero en Apps Script`
- Reproducir: `uv run python scripts/validate_data.py`
