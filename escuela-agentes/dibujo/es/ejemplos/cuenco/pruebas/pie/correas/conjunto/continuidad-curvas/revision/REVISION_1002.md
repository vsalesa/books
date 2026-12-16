# Diez correcciones de cara juntas 1002

Diez cambios distintos en una sola salida, 1.101 píxeles desde 999, sin solapes. D5 reduce el difuminado superficial sin mover el núcleo; A5 separa mejor la pestaña. C2 oscurece demasiado y C3 no recupera la cara continua. 1002 descartada; 999 candidata anterior, 992 retenida, 982 base, máster 452 intacto. 49 cotejos.

[Pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1002_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1002_RECORTES.jpg) · [Plan CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/plan_1002.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1002.csv) · [C3 CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_c3_1002.csv) · [D5 CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_d5_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_caras_1002.py)

Se revisaron los 18 puntos antes de ejecutar; el plan registra alcance e inclusión. En **A1** se añade una intervención distinta del desplazamiento de 1001: en x925–950, cinco estaciones de referencia por encima del labio (x925–945) tenían una pared oscura a 4–9 px del máximo local; en x930–940 la media de esa banda era ≈103–108 en la referencia y 149–165 en 999. Se recupera parte de la cara oscura, sin volver a mover el labio ni adoptar el pico como borde. El rojo se calcula sólo contra 999. No se repintó una segunda variante.

### Resultado por punto

- [ ] (corrección) **A1** · La pared gana volumen; el contorno aún se separa del original. Parcial.
- [ ] (corrección) **A2** · No entra: la cuña clara cruza las bandas y no se separan los materiales.
- [ ] (corrección) **A3** · La cara recupera luz, pero x1067/y347 se pasa (142→167 frente a 88); no conservar.
- [ ] (corrección) **A4** · Se atenúa el surco (95→115 frente a 122 en y358); seguir comprobando que no se lea como banda.
- [ ] (corrección) **A5** · El remate se lee mejor, aún claro en el centro (178→153 frente a 85).
- [ ] (corrección) **B1** · La junta se oscurece; se pasa en las tres sondas y deja marca de parche.
- [ ] (corrección) **B2** · No entra: arco central y anchura quedan como controles.
- [ ] (corrección) **B3** · No entra: tramo homólogo demasiado corto; se protege el flanco contiguo a B1.
- [ ] (corrección) **B4** · No entra: extremo no homologado y giros reservados fallidos.
- [ ] (corrección) **C1** · El paso al tobillo se suaviza localmente; comprobar que no añade una aureola.
- [ ] (corrección) **C2** · Se pasa de oscuro a lo largo del giro; en x1209 cae de 118 a 83 frente a 152. No conservar.
- [ ] (corrección) **C3** · Gana luz en tres puntos, pero conserva sólo 1/13 filas con contraste suficiente a ambos lados, igual que 999 (original 13/13). No se recupera el frente.
- [ ] (corrección) **C4** · No entra: el giro reservado falla y hay que conservar la vuelta distinguible.
- [ ] (corrección) **D1** · No entra: resultado parcial anterior; no hay ancla homologada del cabo.
- [ ] (corrección) **D2** · No entra: el arco bajo es control y falta el empalme superior.
- [ ] (corrección) **D3** · No entra: el pliegue de piel no se separa aún del cuero en toda la junta.
- [ ] (corrección) **D4** · Se lee mejor la cara de apoyo local (146→165 frente a 173 en x1259); no demuestra ajuste del canto completo.
- [ ] (corrección) **D5** · Alcance de 11–13 a 6–10 px (original 7–8), mismos seis mínimos de la 999. Mejora parcial; demasiado corto a dos alturas.

Los controles de plantilla A5 (y≥398 en su ventana), el retorno C3 (x≥1241), las cercanías de B3 y el núcleo/lado de cuero D5 (x≥1270) se conservaron píxel a píxel en sus ventanas. C3 y D5 se midieron con los scripts de sus diagnósticos; su etiqueta de salida histórica se ha actualizado a 1002 en los CSV. Las demás cifras son medianas de 3 × 3, no posiciones de borde, similitud global ni aceptación. Rúbrica nominal: F1b (1,10) en A1; L5c (0,59) en A3/A4/C1/C2/D5; P5a (0,40) en A5/D4 y P3c (0,50) en B1/C3. No se cambian puntuaciones.

**Decisión:** conservar evidencia local, no retener la 1002 como base ni integrar. El siguiente enfoque debe separar la geometría del frente C3 del control tonal, y evitar oscurecer con una misma receta las bandas del giro. Las diez intervenciones ya ensayadas no se vuelven a contar.
