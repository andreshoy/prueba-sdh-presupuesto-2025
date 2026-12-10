# Fase 4 — Despliegue y verificación del enlace operativo

**Fecha:** 2026-12-09 · **Entregable:** enlace operativo · **Tag:** `fase-4`

## Objetivo
Asegurar que el enlace del tablero abre para cualquier evaluador.

## Instrucciones de Andrés (HUMANO)
- Reportó, con una captura, que el tablero no abría en su navegador ("No se pudo abrir el archivo en este momento")
  y pidió revisar por qué.

## Acciones de Claude (IA)
1. Identificó en la captura que la URL tenía `/macros/u/1/s/…`. Google la reescribe así cuando el navegador
   tiene varias cuentas de Google abiertas, y `u/1` apunta a la segunda cuenta, que no es la dueña del script.
2. Verificó sin sesión: el enlace canónico `/macros/s/…/exec` responde HTTP 200 con el tablero; la variante
   `/macros/u/1/s/…/exec` responde 404. Ya lo había verificado antes con una captura en Chrome incógnito.
3. Documentó la recomendación en el README y en el correo: compartir siempre el enlace canónico y, si hay
   varias cuentas abiertas, abrirlo en una ventana de incógnito.

## Enlace operativo
https://script.google.com/macros/s/AKfycbxEZdd3P6n9DjJY61Ibc3fTzP5QS842IppTVN4uzcpswJKpInJc_VIUD7gQgt2bHmb7/exec
(despliegue versión 1; acceso anónimo; se ejecuta como el propietario).

## Decisiones tomadas por Andrés (y justificación)
| # | Decisión | Opción elegida | Razón dada por Andrés |
|---|----------|----------------|-----------------------|
| 1 | Visibilidad del repositorio | Público | — |

## Evidencia
- Commit: `[IA] Fases 4 y 5: verificación del enlace y entrega`
