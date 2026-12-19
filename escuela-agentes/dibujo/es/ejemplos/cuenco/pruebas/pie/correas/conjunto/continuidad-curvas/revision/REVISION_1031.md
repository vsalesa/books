# 1031 · 19 dic., 22:00 Madrid · Diez uniones 1031 · 29 cotejos desde la 1002 mostrada a las 19:45 (78 desde la lámina 953).

A1 pierde gran parte del segundo borde y A5 ya no deja una mancha aislada. A4 forma un saliente romo y C2 aún parece pegada. No se adopta: 992 retenida, máster intacto.

[Plan A1–D5](PLAN_1031.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/UNIONES_1031_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/UNIONES_1031_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_uniones_1031.py)

Una sola ejecución: 2168 píxeles, diez huellas sin solape, controles intactos. El borde nuevo gana 6/7, 7/7 y 7/7 en A1 y 7/7 a las tres escalas en A4 (σ 0,6/1/1,4). La pendiente no valida la silueta. No se cierra ninguna comprobación y el archivado queda en 24/100.

- (corrección) A1: el segundo borde casi desaparece; queda una sombra oscura arriba.
- (corrección) A2: cruce más acotado, todavía sin cara continua.
- (corrección) A4: sale un escalón romo hacia la piel.
- (corrección) A5: vuelve la continuidad del apoyo sin mancha aislada.
- (corrección) B3: contacto más claro, falta ligar el extremo.
- (corrección) B4: luz más adelantada, transición corta.
- (corrección) C2: persiste el aspecto recortado al acabar la correa.
- (corrección) C4: pliegue interior más visible, exterior intacto.
- (corrección) D2: valle legible sin desplazar el contorno.
- (corrección) D5: corrección suave; sombra central protegida.

## Dos fallos que el control de pendiente no detectaba · 19 dic., 22:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/uniones_pos1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_uniones_pos1031.py)

- **A4 (corrección):** el borde nuevo gana dentro de su ventana, pero se queda marcado al salir. En y350 la 1031 mantiene un cruce en x1120,29 (nivel 180) que no aparece en el original, y el resalte es +9,33 frente a +3,18. En y344 el contraste resulta insuficiente (+22,51 vs +32,15). Mantener intensidad donde la curva apoya y desvanecerla progresivamente de y347 a y351; no trasladar todo el contorno.
- **C2 (corrección):** la salida hacia el nudo falla en sentido longitudinal. En y237 el máximo sube en x1225,5 (+10,89) en vez de x1230,5 (+30,30 en el original). En y243 aparece una caída previa en x1227,5 (−17,68 frente a un mínimo de −2,85 en esa ventana). Suprimir esa caída prematura y orientar la cara hacia el contacto sin repintar el nudo.

Control adicional para la siguiente tanda: medir también la continuidad al final de cada unión, no solo el borde dentro de su ventana. Sin dibujo nuevo. 992 retenida, máster intacto, archivado 24/100.

## Dos anclajes nuevos fuera de los retoques de 1031 · 19 dic., 23:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_c4_d4_pos1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_anclajes_c4_d4_pos1031.py)

- **C4 (corrección):** en la entrada alta del giro, y189–198, la caída interior debe ir más a la derecha. En y192 cae en x1263,5 (−37,2), no x1261,5 (−24,4); en y195 la separación sigue siendo 2 px. Rehacer el pliegue interior y volver al anclaje en y201, sin mover el borde exterior. Es un tramo distinto del pliegue inferior y235–237.
- **D4 (corrección):** el apoyo empieza más adelante, x1234–1246. En x1242 el original sube en y334,5 (+25,1), cae en y343,5 (−21,3) y 992 concentra la subida en y348,5. Rehacer la sección completa hasta la caída, sin sumar otra franja debajo. No repetir el retoque del talón x1254–1270 ni extender al fondo.

Cuatro correcciones medidas contando A4 y C2. Sin dibujo nuevo. 992 retenida, máster intacto, archivado 24/100.

## Cuatro secciones fuera de la huella de 1031 · 19 dic., 23:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cuatro_tramos_pos1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_cuatro_tramos_pos1031.py)

- **A3 (corrección):** en y320 la cara interior cae en x1057,5 (−12,1) y sube en x1060,5 (+27,3), pero en 992 la subida no llega a +4. Reconstruir el valle y la subida en y320–326, sin tocar el borde anterior x≤1054 ni el tramo más bajo de 1029.
- **B1 (corrección):** continuar el valle más allá del tramo x1116–1146. En x1151 el original cae en y322,5 (−20,2) antes de subir en y330,5; 992 no tiene esa caída y recupera antes en y328,5. Limitar a x1149–1155, lejos del pliegue B3.
- **C1 (corrección):** recobrar el escalón suave en el tramo x1172–1187. En x1178 el original cae −22,4 en y218,5 y recupera +20,1 en y221,5; 992 cae apenas −5,1 antes y sube demasiado pronto y fuerte (y220,5, +26,0). Conservar el tramo anterior x≤1170.
- **D1 (corrección):** restaurar la media sombra **interior** en y243–248. En y244 la caída coincide aproximadamente con x1268,5 en el original (−22,3) y es casi plana en 992. Conservar x≥1273; las subidas exteriores no son un contorno inequívoco.

Ocho correcciones medidas contando A4, C2, C4 y D4. Sin dibujo nuevo. 992 retenida, máster intacto, archivado 24/100.

## Tanda 1032: diez cambios en una ejecución · 20 Dec, 00:00 Madrid

[Plan 1032](PLAN_1032.md) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/b2_d3_pos1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_b2_d3_pos1031.py)
