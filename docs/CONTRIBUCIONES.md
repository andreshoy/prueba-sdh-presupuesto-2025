# Matriz de contribuciones: Humano vs IA

| Fase | Entregable | Andrés (HUMANO) | Claude (IA) |
|------|------------|-----------------|-------------|
| 0 | Setup y trazabilidad | Pidió entorno virtual, repo en GitHub y un log transparente con la estructura de la prueba de Wizeline; eligió Google Apps Script + clasp para el tablero, porque la oferta pide BigQuery y Looker Studio y GAS se integra con esas herramientas; pidió que el correo lo explique | Leyó la estructura del Excel; propuso el plan; implementó el entorno uv, el hook de auditoría, la documentación y el repo privado |
| 1 | Comprensión y calidad de datos | Aclaró que el Excel era el único insumo; pidió no revisar su correo; eligió conservar las filas en $0 con % = n.a. | Revisó el interior del .xlsx y los adjuntos del correo (antes de que Andrés pidiera no hacerlo); implementó `data.py` y `validate_data.py`; encontró 10 filas en $0, un % guardado como texto y la errata «Centrral»; verificó que los % cuadran en las 94 filas restantes |
| 2 | Tablero en Apps Script | Eligió las cuatro vistas (KPIs + embudo, ranking, dispersión, tabla con modificaciones), los datos en JSON embebido con la explicación de BigQuery en tiempo real y el estilo neutro analítico | Propuso opciones; implementó el proyecto clasp (`Code.gs`, `index.html`, `Styles.html`, `App.html`), `build_data.py` y `preview.py`; validó la paleta con la guía de visualización; desplegó y verificó el enlace público |
| 3 | Hallazgos presupuestales | Eligió los hallazgos (los 4 candidatos) y aceptó unir inversión + IDU para dejar tres; revisa la redacción | Calculó y propuso 4 candidatos con cifras; advirtió que se piden tres; verificó el detalle; redactó la nota y generó el PDF de 1 página |
| 4 | Despliegue (enlace operativo) | Probó el enlace y reportó que no abría en su navegador; detectó que el proyecto estaba en su cuenta institucional y pidió moverlo a la personal; completó el inicio de sesión | Diagnosticó el problema de varias cuentas (`/u/1/`), verificó el acceso anónimo; recreó y redesplegó el tablero en la cuenta personal (error propio: no verificó la cuenta de clasp en la Fase 0) y actualizó los enlaces |
| 5 | Entrega (ZIP, PDF, instrucciones, correo) | Ordenó hacer público el repo y generar el borrador; revisa y envía el correo | Hizo público el repo, completó el README, generó y probó el ZIP y creó el borrador de Gmail (solo al remitente) con los adjuntos |

Fuentes verificables: `git log` (prefijos `[IA]`/`[HUMANO]`), `docs/audit/audit_log.jsonl`
y `docs/sesiones/`.
