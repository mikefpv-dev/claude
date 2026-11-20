# Lista de auditoría de planos (fabricabilidad)

Se aplica a cada hoja del dibujo. Una hoja solo se **aprueba** si cumple todo lo que le aplica. Si falla algo, se **rechaza** con feedback concreto y Jaime corrige; se repite hasta aprobar (sin límite de rondas).

## A. Cotas suficientes para fabricar
1. Dimensiones generales de la pieza (largo, ancho, espesor) presentes y legibles.
2. Posición de cada elemento (barrenos, cajeados, ranuras, ventanas) referida a bordes o a un datum claro; sin cadenas ambiguas.
3. **Barrenos roscados**: con "Anotación del taladro/rosca" (rosca, profundidad de rosca, profundidad del barreno). Nunca con cota de diámetro.
4. Barrenos lisos: Ø y profundidad (o pasante indicado). Cajeados y avellanados con Ø y profundidad.
5. Radios y chaflanes acotados (incluidas las esquinas).
6. Ranuras y oblongos: ancho, largo, posición.
7. Tolerancias: las generales del cajetín; tolerancias especiales donde haya ajuste (machos, pasadores, guías).
8. Material, espesor y acabado/tratamiento si aplica, coherentes con la tabla.
9. Vistas suficientes (cortes, detalles) para ver todo lo que se acota; ninguna medida inferida.

## B. Calidad de las cotas
10. Sin cotas falsas o inventadas (valores escritos a mano que no vienen de la geometría).
11. Sin cotas duplicadas o contradictorias; sin sobre-acotado innecesario.
12. Unidades y decimales consistentes (pulgadas, según el cajetín).

## C. Orden y legibilidad
13. Sin textos ni líneas guía encimados; cotas no cruzan otras cotas ni la pieza sin necesidad.
14. Escala legible; ningún círculo o detalle tan pequeño que no se pueda leer (usar vista de detalle).
15. Disposición ordenada: cotas agrupadas y alineadas, vistas bien repartidas en la hoja.

## D. Hojas de ensamble
16. Globos: uno por cada número de la tabla (BOM), numeración coincide con su fila.
17. Tabla completa y sin modificar fuera de lo pedido.

## E. Cajetín
18. Título, proyecto, dibujado por y fecha llenos y correctos.

## Resultado por hoja
- **Aprobada**: cumple todo. Se anota ronda y fecha.
- **Rechazada (ronda N)**: lista numerada de lo que falta o está mal, con el punto del checklist, para que Jaime lo corrija y vuelva a presentarla.
