# Fase 3 — Hallazgos presupuestales y nota técnica

**Fecha:** 2026-12-09 · **Entregable:** nota técnica en PDF (1 página, 3 hallazgos) · **Tag:** `fase-3`

## Objetivo
Elegir tres hallazgos presupuestales respaldados por cifras y redactarlos en una nota de una página.

## Instrucciones de Andrés (HUMANO)
- Eligió los hallazgos entre los candidatos que propuso Claude (ver Decisiones).

## Acciones de Claude (IA)
1. Calculó las cifras candidatas con la base limpia: saldos por girar y sin comprometer por tipo de gasto
   y por entidad, y modificaciones (disponible frente a inicial) por entidad.
2. Propuso 4 candidatos. Andrés eligió los 4; Claude señaló que la convocatoria pide exactamente tres y
   propuso unir inversión e IDU.
3. Verificó las cifras de detalle (deuda por entidad, rubros de Hacienda, inversión del IDU).
4. Redactó `reports/nota_tecnica.html` y generó `reports/nota_tecnica.pdf` con Chrome headless.
   La primera versión salió en 2 páginas; Claude redujo márgenes y tipografía y quitó una frase. Verificó con
   `pypdf` que queda en 1 página y revisó una captura.

## Cifras de respaldo (pesos corrientes)
| Hallazgo | Cifras clave |
|---|---|
| 1. Rezago de pagos en inversión, concentrado en el IDU | Inversión: 96,7 % comprometido, 81,4 % girado; $3,35 billones por girar = 96 % de $3,49 billones. IDU: 45,2 % girado en inversión (47,1 % total), $1,11 billones por girar (32 %), $317 mm sin comprometer |
| 2. Reducciones concentradas en Hacienda | Disponible − inicial = −$1,05 billones; SDH −$894 mm (85 %): transferencias −10,9 % (−$644 mm), funcionamiento −29,2 % (−$244 mm). Universidad Distrital +$132 mm (+16,2 %) |
| 3. Deuda con la menor ejecución y sin ajuste en el año | 90,0 % comprometido; $201 mm sin comprometer = 18 % del saldo total sin comprometer, con un 5 % del disponible. SDH $178 mm (90,3 %), apropiación sin cambio frente a la inicial; FONCEP $24 mm (86,8 %) |

## Opciones propuestas por Claude
| Tema | Opciones | Elección de Andrés |
|------|----------|--------------------|
| Hallazgos | Rezago de giros en inversión / concentración en el IDU / reducciones en Hacienda / deuda con menor ejecución | **Los cuatro** |
| Reducir a tres | Unir inversión + IDU (recomendada por Claude) / quitar la deuda / dejar cuatro | **Unir inversión + IDU** |

## Decisiones tomadas por Andrés (y justificación)
| # | Decisión | Opción elegida | Razón dada por Andrés |
|---|----------|----------------|-----------------------|
| 1 | Hallazgos de la nota | Inversión + IDU, reducciones en Hacienda, deuda con menor ejecución | — |

> Decisiones tomadas por Claude por defecto, **pendientes de revisión de Andrés**:
> - Redacción completa de la nota, incluidas las implicaciones de cada hallazgo y la tabla resumen por tipo de gasto.
> - Formato: HTML → PDF con Chrome headless, tamaño carta.
> - Pie con el enlace al tablero, la nota de calidad de datos y la declaración breve de uso de IA.

## Código revisado por Andrés
Andrés revisa los diffs de cada commit `[IA]`.

## Evidencia
- Commit: `[IA] Fase 3: hallazgos y nota técnica (borrador)`
