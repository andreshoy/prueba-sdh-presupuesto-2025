# Fase 5 — Entrega

**Fecha:** 2026-12-09 · **Entregable:** ZIP, PDF, instrucciones, correo · **Tag:** `v1.0`

## Objetivo
Empaquetar los entregables, publicar el repositorio y dejar listo el borrador del correo de respuesta.

## Instrucciones de Andrés (HUMANO)
- "Cámbialo a público y genera el borrador."
- En el correo, decir que el tablero se hizo en GAS porque se integra con las herramientas que la Subdirección
  ya maneja (instrucción de la Fase 0).

## Acciones de Claude (IA)
1. Cambió el repositorio `andreshoy/prueba-sdh-presupuesto-2025` a público (`gh repo edit --visibility public`).
2. Completó el README (enlaces, instrucciones, nota técnica, aviso de varias cuentas de Google).
3. Generó el ZIP del código con `git archive` desde el tag `v1.0` y lo probó en una carpeta limpia:
   `uv sync --frozen`, `validate_data.py` y `build_data.py`. Comprobó que el `Data.html` regenerado es idéntico
   al versionado.
4. Creó en Gmail un **borrador** de respuesta, dirigido solo al remitente de la convocatoria (no a todos los
   destinatarios), con el ZIP y el PDF adjuntos. Claude no envía el correo.

## Decisiones tomadas por Andrés (y justificación)
| # | Decisión | Opción elegida | Razón dada por Andrés |
|---|----------|----------------|-----------------------|
| 1 | Repositorio | Público | — |
| 2 | Correo | Borrador en Gmail, con la explicación de GAS | — |

> Decisiones tomadas por Claude por defecto:
> - Responder solo al remitente (`jgrillo@shd.gov.co`): la convocatoria se envió a muchos aspirantes y «responder a todos» expondría la entrega.
> - Redactar que la Subdirección maneja esas herramientas «según la convocatoria» (no se verificó qué usa realmente).
> - Asunto con «Andrés Hoyos»; Andrés debe completarlo con su nombre completo si es distinto.

## Pendientes de Andrés
- Revisar la redacción de la nota técnica y del correo, y enviarlo.

## Evidencia
- Commit: `[IA] Fases 4 y 5: verificación del enlace y entrega` · tag `v1.0`
