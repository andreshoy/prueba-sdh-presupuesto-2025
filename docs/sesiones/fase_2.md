# Fase 2 — Tablero interactivo en Google Apps Script

**Fecha:** 2026-12-09 · **Entregable:** herramienta visual interactiva · **Tag:** `fase-2`

## Objetivo
Construir y desplegar el tablero con las vistas, la fuente de datos y el estilo que eligió Andrés.

## Instrucciones de Andrés (HUMANO)
- Construir el tablero en Google Apps Script con clasp (decisión de la Fase 0).
- Respuestas al cuestionario de diseño (ver Decisiones).

## Acciones de Claude (IA)
1. Leyó la guía de visualización (skill `dataviz`) y usó su paleta de referencia validada: azul y naranja
   para las dos series y un solo tono en la dispersión, porque más de 3 colores no son seguros para
   daltonismo en ese tipo de gráfico. Implementó modo claro y oscuro.
2. `clasp create-script --type webapp` (proyecto «Tablero Ejecución Presupuestal Bogotá 2025»). clasp 3.4
   dejó el manifiesto en una carpeta anidada; Claude lo corrigió y configuró `appsscript.json`
   (zona horaria America/Bogota, web app que se ejecuta como el propietario, acceso anónimo).
3. `scripts/build_data.py`: genera `apps_script/Data.html` (JSON de 17 KB con la base limpia, metadatos y
   huella SHA-256 del Excel).
4. Archivos del tablero:
   - `Code.gs`: `doGet` e `include`.
   - `index.html`: estructura.
   - `Styles.html`: estilos.
   - `App.html`: filtros en cascada, KPIs, embudo, dispersión, ranking con clic para filtrar, tabla con descarga CSV, recálculo en el navegador.
5. `scripts/preview.py`: vista previa local (`dist/preview.html`). Claude la revisó con capturas de Chrome
   headless en modo claro y oscuro, y corrigió las etiquetas del embudo y el paginador de la tabla.
6. `clasp push` y `clasp create-deployment` (versión 1). Verificó con `curl` sin sesión (HTTP 200) y con
   una captura en Chrome incógnito que el enlace público carga y muestra los totales correctos.

## Opciones propuestas por Claude
| Tema | Opciones | Elección de Andrés |
|------|----------|--------------------|
| Vistas | KPIs + embudo / Ranking sector-entidad / Mapa de dispersión / Tabla + modificaciones | **Las cuatro** |
| Fuente de datos | Google Sheet creada por `setup.gs` (recomendada por Claude) / datos embebidos | **Datos en JSON**, explicando que con BigQuery se podrían actualizar en tiempo real |
| Filas en $0 | Excluirlas / conservarlas con % = n.a. | **Conservarlas con % = n.a.** |
| Estilo | Institucional Bogotá / neutro analítico | **Neutro analítico** |

## Decisiones tomadas por Andrés (y justificación)
| # | Decisión | Opción elegida | Razón dada por Andrés |
|---|----------|----------------|-----------------------|
| 1 | Vistas del tablero | KPIs + embudo, ranking sector/entidad, dispersión y tabla con modificaciones | — |
| 2 | Fuente de datos | JSON embebido; explicar que con acceso a BigQuery la actualización podría ser en tiempo real | — |
| 3 | Estilo visual | Neutro analítico | — |

> Decisiones tomadas por Claude por defecto:
> - KPIs: inicial, disponible (con variación frente al inicial), compromisos, giros, saldo sin comprometer y compromisos por girar.
> - Tabla en millones de pesos y CSV con `;` y coma decimal (convención de Excel en es-CO).
> - La nota sobre BigQuery va en el pie del tablero, en `Code.gs` y en el README.
> - Nombres de entidades y sectores en tipo título solo para mostrar; los datos conservan el texto original.

## Pendientes
- Andrés prueba la interacción en el enlace (filtros, clic en barras y burbujas, descarga CSV).

## Enlace operativo
https://script.google.com/macros/s/AKfycbwXTLrOvgPA4ytUPjhP6INfw9kdJNWRVraP46QOdjr_Fx2LtaUoIpwSkTiH8kozG6BhJQ/exec

## Código revisado por Andrés
Andrés revisa los diffs de cada commit `[IA]`.

## Evidencia
- Commit: `[IA] Fases 1 y 2: validación de datos y tablero en Apps Script`
- Despliegue: `clasp list-deployments` → versión 1, «Fase 2: primera versión del tablero».
