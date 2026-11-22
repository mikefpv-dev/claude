# Placa de identificación del molde (molde puño)

Pedido de Mike (2026-11-22): placa a un costado del molde, atornillada a la paralela, creada en un **Part Studio nuevo** del documento "molde 0075 PUÑO PP-C 1\"" para revisarla después. Responsable: Jaime. Supervisa: Jarvis.

## Logotipo
- `logo-sixmen.dxf`: vectorizado de la imagen de Mike (29 contornos cerrados, polilíneas, unidades **pulgadas**, ancho 3.600, origen en la esquina inferior izquierda). Capas: `LOGO_EMBLEMA` (emblema) y `LOGO_TEXTO` (MANUFACTURA SIXMEN). Los contornos interiores (contraformas de letras) están incluidos.
- sha256: `b819865bd87192ea9975b5fc4cd8416cd45d0f007c8c79ea03df08022a2b3bde`
- Vista previa: `logo-sixmen-preview.png`. Script: `vectorizar-logo.py`.
- Nota: Mike escribió "X-Men"; el logotipo dice **SIXMEN**. Se usa el logotipo tal cual.

## Datos que lleva la placa (en este orden)
| Campo | Valor | Origen |
|---|---|---|
| NO. DE MOLDE | 0075 | nombre del documento |
| PIEZA INYECTADA | PUÑO PP-C 1" | nombre del documento |
| MATERIAL INYECTADO | PP-C | **confirmar con Mike** |
| PESO PIEZA + COLADA | __ g | calcular del modelo o confirmar |
| PESO COLADA SOLA | __ g | calcular del modelo o confirmar |
| PESO MOLDE (TOTAL) | __ kg | propiedades de masa del ensamble |
| PESO PARTE BOTADO | __ kg | propiedades de masa, subensamble parte botado |
| PESO PARTE INYECCIÓN | __ kg | propiedades de masa, subensamble parte inyección |
| FECHA DE FABRICACIÓN | __ / 2026 | **Mike la define** |
| FABRICANTE | MANUFACTURA SIXMEN | logotipo |
Los pesos del molde dependen de que todas las piezas tengan material asignado. Si faltan, avisar; no inventar valores.

## Diseño propuesto (parámetros editables con variables de Onshape)
- Placa 6.000 x 4.000 x 0.0625 (1/16"), acero inoxidable 304 (propuesta; ajustar si Mike prefiere aluminio). Esquinas R0.125.
- 4 barrenos Ø0.201 (tornillo #10) a 0.375 de cada borde (separación 5.250 x 3.250), para atornillar a la paralela con #10-32.
- Logotipo arriba al centro (ancho 3.600, dentro de la placa); datos en bloque debajo. Grabado: corte de 0.005 de profundidad (propuesta).
- Texto con la herramienta de texto de Onshape, tipografía sans en negritas, altura de letra ~0.14, interlineado ~0.19.
- Documentar el montaje: cara de la paralela donde va y posición de los 4 barrenos roscados (usar Anotación del taladro/rosca en el plano).

## Entregable (revisión con Mike)
Part Studio nuevo "placa de identificacion" con la placa, el logotipo importado (Insertar DXF en un croquis) y el texto. Sin modificar piezas existentes. Después: plano de fabricación y barrenos de montaje en la paralela, si Mike lo aprueba.
