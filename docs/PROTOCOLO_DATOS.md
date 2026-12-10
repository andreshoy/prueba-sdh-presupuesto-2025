# Protocolo de datos y trazabilidad

**Objetivo:** que la IA (Claude Code) ayude en la prueba con transparencia, que cada aporte humano
y de la IA quede registrado y que las credenciales de Google nunca salgan del equipo.

## Naturaleza de los datos
`Base_Ejecucion_Bogota_2025.xlsx` es un extracto del **Consolidado Histórico de Ejecuciones**, que la
Secretaría Distrital de Hacienda publica. Tiene el cierre de 2025, en pesos corrientes: 104 filas
(entidad × tipo de gasto), 45 entidades y 17 sectores. Como es información pública, no se replican
las restricciones de solo agregados que se usaron en la prueba de Wizeline:
- Claude **puede leer el archivo directamente** para validar totales, porcentajes y la calidad de los datos.
- El archivo se **versiona** en el repositorio, porque el ZIP y el despliegue deben ser reproducibles.

## Capas de protección
| # | Capa | Mecanismo | Archivo |
|---|------|-----------|---------|
| 1 | Credenciales fuera de Git | `.clasprc.json`, `.env` y `client_secret*` ignorados | `.gitignore` |
| 2 | Permisos de Claude Code | `deny` para leer `~/.clasprc.json` y para editar `.claude/` y `docs/audit/` | `.claude/settings.json` |
| 3 | Auditoría | Cada prompt de Andrés y cada acción de Claude se registra con timestamp (sin el contenido de los archivos ni la salida de los comandos) | `.claude/hooks/audit_log.py` → `docs/audit/audit_log.jsonl` |
| 4 | Revisión humana | Andrés revisa los diffs de cada commit `[IA]` | historial de Git |

## Qué ve la IA (declaración honesta)
- El contenido completo del Excel público, los resultados de los scripts y el código del tablero.
  Esta información **sí** viaja a Anthropic como parte de la conversación.
- Lo que nunca viaja: los tokens de Google (`~/.clasprc.json`).

## Limitaciones conocidas
- Los hooks dependen de que Claude Code cargue `.claude/settings.json`. Las acciones previas a su
  activación (Fase 0) están reconstruidas en `docs/sesiones/fase_0.md`.
- Los comandos que Andrés ejecuta con `!` o en su terminal no pasan por los hooks (son acciones humanas).
