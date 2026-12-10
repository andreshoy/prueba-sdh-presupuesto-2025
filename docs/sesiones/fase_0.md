# Fase 0 — Entorno, repositorio y trazabilidad

**Fecha:** 2026-12-09 · **Entregable:** preparación · **Tag:** `fase-0`

## Objetivo
Dejar listo un proyecto reproducible (uv + Git + repo en GitHub + clasp) con un registro que separe
el aporte humano del de la IA, con la misma estructura que la prueba de Wizeline ML.

## Instrucciones de Andrés (HUMANO)
- Hacer la prueba en esta carpeta, con ayuda de Claude y con transparencia.
- Crear un entorno virtual, un repo en GitHub y un log, con una estructura similar a la de la carpeta
  "Wizeline ML", y registrar los resultados separados por proceso personal y ayuda de la IA.
- Generar el repo para que las personas lo puedan consultar.
- Hacer el tablero en Google Apps Script con clasp (ver Decisiones).
- En el correo, decir que el tablero se hizo en GAS porque se integra con las herramientas que la
  Subdirección ya maneja.

## Acciones de Claude (IA)
1. Revisó la estructura de `~/Documents/Wizeline ML` (CLAUDE.md, docs, hooks) para replicarla.
2. Leyó el Excel (solo lectura): una hoja `Datos_2025`, título en la fila 2, encabezado en la fila 5,
   104 filas × 13 columnas, 45 entidades, 17 sectores, 4 tipos de centro gestor y 4 tipos de gasto,
   todo en pesos corrientes. Totales: inicial 38,43 billones; disponible 37,38 billones;
   compromisos 36,26 billones; giros 32,77 billones. Detectó la errata "Administración Centrral".
3. Propuso un plan (modo plan); Andrés lo aprobó tras cambiar el stack a Google Apps Script.
4. Verificó las herramientas: uv, gh (sesión iniciada como `andreshoy`), node 26 y clasp 3.4.0
   (con sesión iniciada; no leyó `~/.clasprc.json`). gcloud/bq no están instalados.
5. `git init`, estructura de carpetas, movió el Excel a `data/raw/`.
6. `uv init --package` (Python 3.12) con `pandas` y `openpyxl`; dev: `ipykernel`.
7. Hook de auditoría (copiado y simplificado de Wizeline, sin guardián de datos ni aprobación por hash)
   y `.claude/settings.json`. Probó el hook con un evento manual (primera línea del audit log).
8. Documentación: `CLAUDE.md`, `README.md`, `PROTOCOLO_DATOS.md`, `CONTRIBUCIONES.md`,
   `DECLARACION_IA.md` y la plantilla de sesión.
9. Creó el repo privado `andreshoy/prueba-sdh-presupuesto-2025` y subió el código.

> Las acciones 1–8 ocurrieron antes de que el hook estuviera activo; están reconstruidas desde la
> conversación. Desde que Claude Code recargue `.claude/settings.json`, todo queda en `docs/audit/audit_log.jsonl`.

## Opciones propuestas por Claude
| Tema | Opciones | Elección de Andrés |
|------|----------|--------------------|
| Tecnología del tablero | Streamlit + Community Cloud (recomendada por Claude) / Dash + Render / HTML estático en GitHub Pages / decidir en Fase 1 | **Google Apps Script + clasp** (propuesta de Andrés) |

## Decisiones tomadas por Andrés (y justificación)
| # | Decisión | Opción elegida | Razón dada por Andrés |
|---|----------|----------------|-----------------------|
| 1 | Estructura del proyecto | Similar a la de la prueba de Wizeline ML | — |
| 2 | Tecnología del tablero | Google Apps Script con clasp | La oferta pide BigQuery y Looker Studio, "por lo que seguramente trabajan con google"; GAS "se integra de manera adecuada con las herramientas de google que piden y por medio de clasp podriamos armar facilmente el tablero" |
| 3 | Mensaje del correo | Explicar que el tablero se hizo en GAS por su integración con las herramientas de la Subdirección | — |

> Decisiones tomadas por Claude por defecto, pendientes de confirmar por Andrés:
> - Lectura directa del Excel (datos públicos), sin la puerta de solo agregados de Wizeline.
> - Versionar el Excel en el repo (necesario para la reproducibilidad).
> - Repo **privado** durante el trabajo y público en la entrega; nombre `prueba-sdh-presupuesto-2025`.
> - Excluir de Git `docs/enunciado/` (el documento de la convocatoria).
> - En el borrador del correo, redactar que la Subdirección maneja esas herramientas "según la
>   convocatoria", porque no se ha verificado qué herramientas usa realmente.

## Pendientes
- Andrés guarda el documento con el detalle y los criterios de evaluación en `docs/enunciado/`.
- Recargar Claude Code (o abrir `/hooks`) para que el hook de auditoría quede activo.

## Código revisado por Andrés
Andrés revisa los diffs de cada commit `[IA]`.

## Evidencia
- Commits: `[IA] Fase 0: entorno uv, auditoría, documentación y estructura`
- Audit log: primera línea (prueba manual del hook).
