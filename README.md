# Ejecución del Presupuesto Anual de Bogotá 2025: tablero interactivo

Prueba técnica de la **Subdirección de Gestión de la Información Presupuestal** (Secretaría Distrital de Hacienda).
Autor: Andrés Hoyos.

**Tablero:** https://script.google.com/macros/s/AKfycbwXTLrOvgPA4ytUPjhP6INfw9kdJNWRVraP46QOdjr_Fx2LtaUoIpwSkTiH8kozG6BhJQ/exec

**Repositorio:** https://github.com/andreshoy/prueba-sdh-presupuesto-2025

> Si el navegador tiene varias cuentas de Google abiertas, Google puede reescribir el enlace como `/macros/u/1/...` y mostrar «No se pudo abrir el archivo». Use el enlace tal cual aparece arriba o ábralo en una ventana de incógnito.

## Entregables
| Entregable | Ubicación |
|---|---|
| Enlace operativo al tablero (Google Apps Script) | [abrir tablero](https://script.google.com/macros/s/AKfycbwXTLrOvgPA4ytUPjhP6INfw9kdJNWRVraP46QOdjr_Fx2LtaUoIpwSkTiH8kozG6BhJQ/exec) |
| Código fuente reproducible | este repositorio; ZIP: `git archive --format=zip --prefix=prueba-sdh-presupuesto-2025/ -o dist/prueba-sdh-presupuesto-2025.zip v1.1` |
| Instrucciones de ejecución | sección "Cómo ejecutar" |
| Nota técnica (PDF, 1 página, 3 hallazgos) | [`reports/nota_tecnica.pdf`](reports/nota_tecnica.pdf) (fuente: `nota_tecnica.html`) |
| Declaración de uso de IA | [`docs/DECLARACION_IA.md`](docs/DECLARACION_IA.md) |

## Datos
`data/raw/Base_Ejecucion_Bogota_2025.xlsx` es un extracto del Consolidado Histórico de Ejecuciones de la SDH:
el cierre de 2025, en pesos corrientes, con 104 registros (entidad × tipo de gasto), 45 entidades y 17 sectores.
Variables: presupuesto inicial, presupuesto disponible, compromisos y giros.

## Cómo ejecutar
Requisitos: [uv](https://docs.astral.sh/uv/), Node.js y [clasp](https://github.com/google/clasp) (`npm i -g @google/clasp`).

```bash
uv sync --frozen                              # entorno Python con las versiones exactas de uv.lock
uv run python scripts/validate_data.py        # chequeos de calidad y totales; escribe data/processed/ejecucion_2025.csv
uv run python scripts/build_data.py           # genera apps_script/Data.html (datos embebidos del tablero)
uv run python scripts/preview.py              # opcional: vista previa local en dist/preview.html
```
Para regenerar el PDF de la nota: abrir `reports/nota_tecnica.html` en Chrome e imprimir a PDF, o
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --print-to-pdf=reports/nota_tecnica.pdf reports/nota_tecnica.html`.

Para publicar el tablero en una cuenta de Google propia:
```bash
clasp login                                   # una sola vez (verificar la cuenta con: clasp show-authorized-user)
rm .clasp.json                                # el scriptId versionado pertenece a la cuenta del autor
clasp create-script --type webapp --title "Tablero Ejecución Bogotá 2025" --rootDir apps_script
git checkout apps_script/appsscript.json      # clasp sobrescribe el manifiesto; restaurar el del repo
clasp push --force
clasp create-deployment --description "v1"    # devuelve el deploymentId
```
El enlace queda en `https://script.google.com/macros/s/<deploymentId>/exec` (acceso anónimo, según `appsscript.json`).
Si clasp deja el manifiesto en `apps_script/apps_script/`, borra esa carpeta antes del `push`.

## Cómo funciona
`Excel (data/raw)` → `validate_data.py` / `build_data.py` (limpieza, validación, JSON) → `apps_script/Data.html`
→ web app de Apps Script (`Code.gs` sirve `index.html`; `App.html` filtra, agrega y dibuja con Google Charts en el navegador).

## Evolución: datos en tiempo real con BigQuery
Hoy los datos van embebidos y se regeneran con `build_data.py`. Con acceso a BigQuery, `Code.gs` podría consultar
con SQL una tabla de ejecución actualizada (servicio avanzado BigQuery de Apps Script) y enviar los agregados al
navegador con `google.script.run`, de modo que las cifras se actualicen en tiempo real sin volver a desplegar.
La misma tabla podría alimentar un informe de Looker Studio.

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
  Los commits llevan el prefijo `[HUMANO]` o `[IA]`, y cada fase tiene su tag (`fase-0` … `fase-4`; `v1.0` y `v1.1` para la entrega, donde `v1.1` es la versión con el tablero en la cuenta personal).
