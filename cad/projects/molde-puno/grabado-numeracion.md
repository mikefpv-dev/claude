# Grabado de numeración de placas (molde puño) - hallazgos de Jaime, 2026-11-23

Origen: lectura de los Part Studio `parteBotado` (elemento 364e8fea4b800e8b08b938bf) y `parteInyec` (elemento 072da05525e14031423a162c) del documento 78a3a2088fa25f573c3b0bdd, rama Claude-cambios. Solo lectura.

## Método
- Feature personalizada **Surface Text** (no croquis con texto ni DXF): escribe sobre una cara y corta (`letterType = CUTOUT`).
- Tipografía OpenSans, alineación CENTER, espaciado 0, offset de línea base 0 in, profundidad (`thickness`) **0.01 in**, texto en `textLiteral`. Sin variables, configuraciones ni FeatureScript propio. Cada número es una feature copiada y editada a mano; la línea base es una arista de croquis y la superficie la cara de la placa.

## Numeración
| N.º | Pieza | Altura | Part Studio |
|---|---|---|---|
| 1 | placa platina fija | 1 in | parteInyec |
| 2 | placa cavidades fija | 1 in | parteInyec |
| 3 | Mold StockBotado | 1 in | parteBotado |
| 4 | placa de respaldo | 1 in | parteBotado |
| 5 | paralela 2 | 1 in | parteBotado |
| 5 (feature "number 5-2") | paralela 1 | 1 in | parteBotado |
| 6 | "plscs de botadores 2" (nombre mal escrito; debe ser placa de botadores 2) | 0.6 in | parteBotado |
| 7 | placa botadores 1 | 0.6 in | parteBotado |
| 8 | placa platina_botado | 1 in | parteBotado |
Además: "IN Out" (entrada y salida de agua), 0.3 in, en Mold StockBotado (x1 grupo de 3) y placa cavidades fija (x3).

## Dudas para Mike
- El 5 repetido en las paralelas: ¿intencional (pareja simétrica)? Se replica igual en escoba y queda señalado.
- Orden físico exacto de la pila: no está documentado; se infiere de los nombres.

## Replicar en escoba (documento abf5ed98a0d6f59ccb7a9f5f)
Misma convención, solo en la rama Claude-cambios y solo agregando grabados. Coordinar con la sesión "molde escoba" (un solo dueño a la vez).
