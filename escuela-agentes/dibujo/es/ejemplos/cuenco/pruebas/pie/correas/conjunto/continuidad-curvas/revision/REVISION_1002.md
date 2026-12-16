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


<a id="limites-receptor-a5-c2"></a>

## Límites de plantilla A5 y giro C2 · 17:30 Madrid

Tres medianas de 3 × 3 a cada x, con desplazamiento común de −1/0/+1 px y suavizado en tres escalas (σ 0,6/1,0/1,4). Recortes limpios y superposición al 50 %. Las diferencias identifican cambios relativos en caras visibles; no determinan por sí mismas un borde, ancho ni material.

- **A5:** en x=1066/1068/1070/1072 el original aclara desde la pestaña hacia la plantilla en las 36 secciones (y393 a y397, con tolerancia). La 999 tiene rango −34 a +19, y la 1002, −8 a +24, frente a +21 a +87 en el original. En la lectura nominal (σ=1,0), x1066/1068/1070 conservan el orden invertido en 1002: −5,08/−2,37/−0,60. La forma aún se disuelve antes del apoyo pese a la mejora de tono.
- (corrección) **A5:** dibujar el límite visible de la pestaña hacia la plantilla entre x1066–1072 como cierre de forma con una curva propia, sin cambiar y≥397 en esa ventana ni arrastrar el dedo izquierdo. No volver a empastar toda la cara. La franja y392–394 queda del lado de cuero, la franja bajo ella conserva el receptor. Comprobar orden de valores, terminación visible sin escalón y plantilla protegida. P5a (0,40 nominal).
- **C2:** en la piel por debajo de la correa, la diferencia y249−y244 es negativa en las nueve lecturas de x1213 y positiva en las nueve de x1216, en el original, 999 y 1002. Es un anclaje del plano receptor, no el final físico del cuero. A partir de x1219 la salida de sombra es más brusca en las copias; dejarla como control por ahora. El anclaje proximal de la subida de borde se conserva cerca de x1203 (véase diagnóstico de B1/C2).
- (corrección) **C2:** probar un perfil de salida entre el ancla proximal x1203 y el cambio del plano receptor x1213–1216, separado del giro oscuro interno. Rehacer sólo la transición de cobertura al receptor, no oscurecer otra banda ni mover el receptor o el ancho central. No prolongar hacia C3. Antes de aceptar exigir continuidad de la curva y que mantenga los controles de piel. F1b (1,10 nominal) y L5c (0,59 nominal), sin nuevos pesos efectivos ni nota.

A5/B1/C2/C3 preparadas para el próximo lote, ninguna ejecutada. Son propuestas diferentes de los parches de 1002; no se cuentan sus resultados parciales como nuevas correcciones.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/limites_receptor_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/limites_receptor_1002.py)

<a id="salida-b4"></a>

## Salida de B4 contra la plantilla · 18:00 Madrid

Recorte B4 de las tres imágenes limpias registradas. En cada vertical se compara la subida máxima y339–348 con el mínimo posterior hasta y350 y la recuperación hasta y355. Cuatro estaciones x1204/1207/1210/1213 × tres desplazamientos laterales (−1/0/+1 px) × tres escalas (σ 0,7/1,0/1,3). Son transiciones de valor relativas al plano visible de la plantilla, no dos bordes físicos de cuero ni una medida del largo.

- El original mantiene pendiente positiva después de la subida principal en **36/36** sondeos (mínimo posterior +1,32 a +14,44). En 999 y 1002 hay una inversión en **36/36** (−17,60 a −2,44) y otra subida en y352–353. La subida inicial en x1210 llega en y343–344 en las copias frente a y346–347 en el original; no son puntos homólogos del cuero. El original y las dos copias no tienen la misma secuencia de planos. Por eso ajustar el máximo aislado o simular brillo de plantilla no resolvería la unión.
- (corrección) **B4:** dar forma al contacto visible en x1204–1213, con una única transición hacia la plantilla en y343–350 en vez de un labio oscuro intermedio que separa ambas superficies. Tomar como control la plantilla por debajo de y351 y la entrada del remate antes de x1204. No mover el canto inferior, alargar o acortar B, ni completar lo que quede oculto. Validar que desaparece el valle añadido a las tres escalas sin un escalón nuevo en la diagonal, con superposición al 50 % y pie entero. P5a (0,40 nominal), sin peso efectivo confirmado ni cambio de nota.

Esta hipótesis cambia el límite de contacto, no vuelve a pintar la franja receptora ensayada en 1000 ni mueve sus extremos como 1001. La zona sigue abierta. Van cinco cambios delimitados para una sola pasada futura: A5, B1, B4, C2 y C3. No se repinta hasta reunir un mínimo de diez.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/salida_b4_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/salida_b4_1002.py)

<a id="vuelta-c4-d3"></a>

## Vuelta de C4 y cara interior de D3 · 19:00 Madrid

Se compararon el recorte limpio y la superposición al 50 %. Sondas horizontales a tres escalas (σ 0,7/1,0/1,4) y alturas desplazadas −1/0/+1 px. El máximo positivo asociado al fondo sólo se usa como referencia de contorno donde sigue la misma rama. Los pares interiores de D3 son transiciones de valor: no se interpretan como ancho.

- **C4:** en y205 coinciden las bandas del borde de fondo (original x1275–1277; 999 y 1002 x1276–1277). Hacia y216 el original retiene la panza entre x1276–1277 y la copia se repliega a x1267–1270. En y218 sigue la separación: x1275–1276 frente a x1265–1267. No es un desplazamiento uniforme y el salto al cordón por debajo queda fuera.
- (corrección) **C4:** reconstruir el contorno visible de la vuelta entre y207–219 como una panza continua que vira al nudo, conservando el arranque en y202–205, el nudo desde y221 y el frente C3. Dibujar un contorno propio ligado a la cara del retorno, no desplazar toda la forma ni forzar una curva por los extremos. Verificar el giro en alturas intermedias no usadas y a pie entero. F1b (1,10 nominal).
- **D3:** en y304 el surco interior sigue cerca de su posición de referencia (original x1275–1276; 999 y 1002 x1274–1275), pero la subida inmediata hacia el cuero mide +10,07 a +23,48 en el original y +1,73 a +8,37 en las copias. El contorno de fondo alrededor de x1292–1293 coincide dentro de 1 px en esa altura. Corregir sólo la posición del surco no recupera la cara.
- (corrección) **D3:** reconstruir la cara curva de cuero a la derecha del surco en y301–311, desde su cara visible hasta x1285 como máximo. Fijar el surco, la piel a su izquierda, el borde exterior y las secciones y298/313. No retocar el borrón D5 ni aplicar un brillo en raya. Comprobar la recuperación en varias alturas y que el ancho aparente no cambie. L5c (0,59 nominal), sin nuevos pesos efectivos ni notas.
- **D1:** sin cambio preparado. En y257 se alternan dos ramas del original (x1280–1288) según la escala y la altura; una sola sonda no delimita ni el cabo ni el borde de cuero. No repetir el desplazamiento de 1001.

Ocho propuestas distintas y compatibles: A2, A5, B1, B4, C2, C3, C4 y D3. No se repinta con menos de diez.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/vuelta_talon_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/vuelta_talon_1002.py)

<a id="retorno-a3-d4"></a>

## Retorno de A3 y asiento D4 · 19:30 Madrid

Recorte limpio y superposición al 50 %. Sondas a σ 0,7/1,0/1,4, con desplazamientos −1/0/+1 px. En A3, seguir el valle y sus dos flancos en horizontal; en D4, medir la subida de la cara receptora en vertical, sin usar el canto como sustituto. Los valores no dan un ancho físico.

- **A3:** en y346, el fondo del valle original cae en x1067; en 1002 cae en x1062. El flanco que recupera luz en el cuero cae en x1068–1069 en el original y x1065 en 1002. En y334/338/342/350 también se desplaza el valle hacia la piel en la copia. La 1002 refuerza el brillo local sin corregir la colocación del retorno. El recorte no justifica mover toda la correa.
- (corrección) **A3:** reconstruir una curva estrecha de retorno y su flanco del lado de cuero, usando las dos caras como límites y no el valle como único objetivo. Trabajar en y331–352 y sólo junto al giro (x1054–1072); conservar el dedo, los extremos visibles y el giro inferior A4. No deformar la piel ni aclarar de nuevo la cara derecha con un parche. F1b (1,10 nominal), L5c (0,59 nominal).
- **D4:** la subida del plano receptor en x1259 y x1264 ocupa respectivamente y329–330 y y328–329 en el original, y sube con +10,80 a +16,04 y +13,84 a +17,20. La 1002 da +4,12 a +10,25 y +3,57 a +10,29. En x1254 se pierde casi por completo (+0,22 a +3,43 frente a +13,01 a +22,89); no extrapolar esa estación sin nuevo examen.
- (corrección) **D4:** construir la entrada del asiento del cuero hacia la plantilla en x1258–1267, y324–335, con un límite curvo conectado a la cara superior, no sólo aclarar la franja. Conservar el canto inferior, x≥1269 y el pliegue interior D3. P5a (0,40 nominal). Sin pesos efectivos nuevos ni cambio de nota.

### Preselección de la siguiente ejecución: mapa completo (sin repintar)

Usar la misma lámina numerada: no cambia ningún ID ni se añade ninguna zona. 999 es el control técnico coherente con las medidas; 992 es el estudio retenido. La nueva salida será sólo estudio. Las geometrías deben unir los extremos con continuidad, sin copiar píxeles de la referencia. Comprobar regiones no solapadas, píxeles de control intactos, originales superpuestos al 50 %, recortes por ID y pie entero antes de aceptar. Ni trama, ni hilos, ni máster.

- [ ] **A1** · No entra: el pliegue de piel y arco inferior no se separan de forma continua.
- [ ] (corrección) **A2** · Entra: reconstruir la cresta del cruce sin medir el ancho.
- [ ] (corrección) **A3** · Entra: dar forma al retorno estrecho entre piel y cuero.
- [ ] **A4** · No entra: el surco local ya mejoró de tono; sigue sin apoyo seguido y no se repite.
- [ ] (corrección) **A5** · Entra: cerrar la pestaña contra la plantilla.
- [ ] (corrección) **B1** · Entra: reconstruir el giro visible de B bajo A.
- [ ] **B2** · No entra: conservar el ancho y la curva central medidos.
- [ ] **B3** · No entra: la sombra y el cambio de pendiente se confunden fuera del tramo corto.
- [ ] (corrección) **B4** · Entra: unir el remate con la plantilla sin cambiar el largo.
- [ ] **C1** · No entra: el contorno alto medido ya coincide localmente; no repetir la transición tonal.
- [ ] (corrección) **C2** · Entra: reconstruir el perfil de salida sobre la piel.
- [ ] (corrección) **C3** · Entra: reconstruir el frente visible del nudo.
- [ ] (corrección) **C4** · Entra: recuperar la panza de la vuelta, sin tocar C3.
- [ ] **D1** · No entra: la rama del cabo no se homologa con el contorno.
- [ ] **D2** · No entra: conservar el arco inferior y no inventar el empalme superior.
- [ ] (corrección) **D3** · Entra: recuperar la cara interna del cuero junto al surco.
- [ ] (corrección) **D4** · Entra: construir el asiento sin mover el canto.
- [ ] **D5** · No entra: se conserva la evidencia parcial de 1002; sin alternativa nueva para el borrón y la sombra juntos.

Las diez son propuestas, no cambios ya aplicados. Si alguna no supera los controles antes de dibujar, no ejecutar una versión por debajo de diez.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/retorno_asiento_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/retorno_asiento_1002.py)
