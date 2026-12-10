# Ejecución del Presupuesto Anual de Bogotá 2025: tablero interactivo

Prueba técnica de la **Subdirección de Gestión de la Información Presupuestal** (Secretaría Distrital de Hacienda).
Autor: Andrés Hoyos.

> 🚧 En construcción. El enlace al tablero, las instrucciones completas y la nota técnica se agregan en las fases 2–5.

## Entregables
| Entregable | Ubicación |
|---|---|
| Enlace operativo al tablero (Google Apps Script) | _pendiente (Fase 4)_ |
| Código fuente reproducible | este repositorio (`apps_script/`, `src/`, `scripts/`) |
| Instrucciones de ejecución | sección "Cómo ejecutar" |
| Nota técnica (PDF, 1 página, 3 hallazgos) | `reports/` _(Fase 5)_ |
| Declaración de uso de IA | [`docs/DECLARACION_IA.md`](docs/DECLARACION_IA.md) |

## Datos
`data/raw/Base_Ejecucion_Bogota_2025.xlsx` es un extracto del Consolidado Histórico de Ejecuciones de la SDH:
el cierre de 2025, en pesos corrientes, con 104 registros (entidad × tipo de gasto), 45 entidades y 17 sectores.
Variables: presupuesto inicial, presupuesto disponible, compromisos y giros.

## Cómo ejecutar
Requisitos: [uv](https://docs.astral.sh/uv/), Node.js y [clasp](https://github.com/google/clasp).
```bash
uv sync --frozen        # entorno Python con las versiones exactas de uv.lock
```
_(Las instrucciones del tablero se completan en la Fase 2.)_

## Estructura
```
data/raw/           base original (pública)
data/processed/     base limpia que carga el tablero
src/sdh_presupuesto/ carga, validación y métricas (Python)
apps_script/        tablero en Google Apps Script (proyecto clasp)
scripts/            validación, exportación y empaquetado
reports/            nota técnica y figuras
docs/               protocolo, matriz humano/IA, logs por fase y audit log
.claude/            configuración del asistente de IA (hook de auditoría)
```

## Transparencia: flujo humano / IA
La prueba se hizo con apoyo de un asistente de IA (Claude Code), y todo el proceso queda registrado aquí:
- **Roles.** Andrés toma todas las decisiones; la IA propone opciones, implementa, valida y documenta.
- **Registros.** [`docs/CONTRIBUCIONES.md`](docs/CONTRIBUCIONES.md) (matriz humano vs IA),
  [`docs/sesiones/`](docs/sesiones/) (un log por fase) y
  [`docs/audit/audit_log.jsonl`](docs/audit/audit_log.jsonl) (registro automático de prompts y acciones).
  Los commits llevan el prefijo `[HUMANO]` o `[IA]`, y cada fase tiene su tag (`fase-0` … `fase-5`).
