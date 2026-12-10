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

## Corrección: el proyecto se creó en la cuenta institucional
**Instrucción de Andrés:** "generaste el tablero desde mi cuenta institucional de cali, necesito que lo generes desde mi
cuenta personal andreshoyosmartin@gmail.com y que sea publico para aquel que tenga el enlace".

- **Causa (error de Claude):** en la Fase 0 Claude verificó que clasp tenía una sesión abierta, pero no revisó
  **con qué cuenta**. Era la institucional (`andres.hoyos.ma@cali.gov.co`). Claude debió ejecutar
  `clasp show-authorized-user` antes de crear el proyecto.
- **Corrección:**
  1. `clasp login --user personal`: perfil aparte, sin tocar la sesión institucional. Andrés completó el inicio de sesión en el navegador.
  2. `clasp show-authorized-user` confirmó andreshoyosmartin@gmail.com.
  3. Proyecto nuevo, `push` y despliegue con `--user personal`.
  4. Verificación sin sesión: HTTP 200 y captura en incógnito.
- Se reemplazó el enlace en el README, los logs y la nota técnica (PDF regenerado; el enlace del PDF se verificó con `pypdf`).
  El borrador del correo se rehízo con los adjuntos nuevos. La entrega corregida lleva el tag `v1.1`
  (los tags anteriores no se movieron).
- El proyecto viejo sigue en la cuenta institucional hasta que Andrés decida si se elimina. Su configuración
  está guardada fuera del repo.

## Enlace operativo
https://script.google.com/macros/s/AKfycbwXTLrOvgPA4ytUPjhP6INfw9kdJNWRVraP46QOdjr_Fx2LtaUoIpwSkTiH8kozG6BhJQ/exec
(despliegue versión 1 en la cuenta personal de Andrés; acceso anónimo para cualquiera que tenga el enlace; se ejecuta como el propietario).

## Decisiones tomadas por Andrés (y justificación)
| # | Decisión | Opción elegida | Razón dada por Andrés |
|---|----------|----------------|-----------------------|
| 1 | Visibilidad del repositorio | Público | — |
| 2 | Cuenta del tablero | Cuenta personal, pública para cualquiera con el enlace | — (pidió que no quedara en la cuenta institucional) |

## Evidencia
- Commit: `[IA] Fases 4 y 5: verificación del enlace y entrega`
