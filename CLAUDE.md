# Reglas para Claude Code en este proyecto

Proyecto: prueba técnica de la Subdirección de Gestión de la Información Presupuestal (SDH, Bogotá)
de Andrés Hoyos. Es un tablero interactivo de la ejecución del Presupuesto Anual 2025, hecho en
Google Apps Script con clasp y con asistencia de IA de forma **transparente y auditable**.

## 1. Datos
- La base (`data/raw/Base_Ejecucion_Bogota_2025.xlsx`) proviene del Consolidado Histórico de
  Ejecuciones de la SDH, que es **público**. Claude puede leerla directamente para validar cifras
  (ver `docs/PROTOCOLO_DATOS.md`).
- No se modifica el archivo crudo: toda limpieza va en código (`src/sdh_presupuesto/`) y su salida en `data/processed/`.
- Credenciales (`~/.clasprc.json`, tokens de Google): Claude nunca las lee, imprime ni versiona.
- Claude no modifica `.claude/` ni `docs/audit/`: eso es exclusivo de Andrés.

## 2. División de roles
- **Andrés (HUMANO)** toma todas las decisiones relevantes de la prueba: diseño y vistas del tablero,
  indicadores, tratamiento de los datos, los tres hallazgos y su redacción, y el contenido de la entrega.
- **Claude (IA)** propone opciones con pros y contras, implementa lo que Andrés decida, ejecuta, valida
  y documenta. Nunca elige por su cuenta ni presenta una decisión como tomada.

## 3. Trazabilidad
- Cada fase tiene su log en `docs/sesiones/fase_N.md` (usar `docs/sesiones/_plantilla.md`).
- La sección "Decisiones tomadas por Andrés" la llena Claude: la opción que Andrés eligió y su razón
  solo si él la expresó (citada fielmente); si no la dio, poner "—". Nunca inventar justificaciones.
  Las decisiones que Claude tome por defecto se marcan aparte como "decisión de Claude".
- Commits de Claude: prefijo `[IA]` + trailer `Co-Authored-By`. Commits de Andrés: prefijo `[HUMANO]`.
- `docs/audit/audit_log.jsonl` se genera automáticamente por hooks; no editarlo a mano.
- Actualizar `docs/CONTRIBUCIONES.md` y `docs/DECLARACION_IA.md` al cerrar cada fase.

## 4. Entrega
- El correo se redacta como **borrador**; Claude nunca lo envía.
- En el correo se explica que el tablero se hizo en Google Apps Script porque se integra con las
  herramientas de Google que maneja la Subdirección (instrucción de Andrés).
