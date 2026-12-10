# Declaración de uso de IA

La convocatoria pide declarar las herramientas de IA empleadas, su finalidad y las validaciones realizadas.

## Herramientas
| Herramienta | Versión / modelo | Uso |
|---|---|---|
| Claude Code (Anthropic) | Claude Opus 5.5, extensión de VS Code | Asistente de programación y documentación |

## Finalidad
- Proponer opciones (con pros y contras) de diseño, indicadores y hallazgos; las decisiones las tomó Andrés Hoyos.
- Implementar el código (Python para validación y limpieza; Google Apps Script para el tablero).
- Validar cifras y redactar la documentación del proceso.

## Validaciones realizadas
<!-- Se completa al cerrar cada fase. -->
- Fase 0: lectura de la estructura del Excel (104 filas × 13 columnas, 45 entidades, 17 sectores, 4 tipos de gasto, totales).
- Fase 1: chequeos automáticos de calidad (`scripts/validate_data.py`): nulos, negativos, duplicados, compromisos ≤ disponible, giros ≤ compromisos y % reportados frente a recalculados (coinciden exactamente en las 94 filas con disponible > 0).
- Fase 2: los KPIs del tablero desplegado coinciden con los totales calculados en Python (38,43 / 37,38 / 36,26 / 32,77 billones); acceso anónimo al enlace verificado (HTTP 200 y captura en navegador incógnito); revisión visual en modo claro y oscuro.
- Fase 3: cada cifra de la nota técnica se recalculó con la base limpia; el PDF se verificó en 1 página (`pypdf`).
- Fase 5: el ZIP se descomprimió en una carpeta limpia y el flujo (`uv sync --frozen`, validación, generación de datos) reprodujo un `Data.html` idéntico al desplegado.

## Trazabilidad
Matriz humano/IA en [`CONTRIBUCIONES.md`](CONTRIBUCIONES.md), un log por fase en [`sesiones/`](sesiones/)
y el registro automático de prompts y acciones en [`audit/audit_log.jsonl`](audit/audit_log.jsonl).
