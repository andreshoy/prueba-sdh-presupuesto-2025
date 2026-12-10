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

## Trazabilidad
Matriz humano/IA en [`CONTRIBUCIONES.md`](CONTRIBUCIONES.md), un log por fase en [`sesiones/`](sesiones/)
y el registro automático de prompts y acciones en [`audit/audit_log.jsonl`](audit/audit_log.jsonl).
