# Diez empalmes juntos 1004

**16 dic., 23:00 Madrid.** Diez correcciones en una salida: 1.239 píxeles desde el control 1003, sin solapes. Se reduce el claro de A2 y el borrón D5. Siguen el doble borde A3 y el quiebro C4. 1004 descartada, 992 retenida, máster intacto. 2 cotejos desde la 1002 mostrada a las 19:45 (51 desde la lámina 953).

[![1004](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_PIE.jpg)

[Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_RECORTES.jpg) · [Mapa de decisiones previo / Prior decision map](REVISION_1003.md#salidas-a3-c2-c4)

Se usó 1003 sólo como control técnico, no como estudio retenido. Nueve empalmes se construyeron por campos suaves de pigmento que caen a cero antes de los controles; C4 se reconstruyó usando material de la copia 999 en la misma altura, no el original. La comprobación previa de C4 sigue el borde exterior en y222–228 y confirma que se acerca a la rama existente en y234–235; no usa la rama que cambia más abajo. El rojo muestra sólo cambios frente a 1003.

- [ ] **A1** · Excluida: no hay nueva separación entre el arco inferior y el pliegue de piel.
- [ ] (corrección) **A2** · Claro entre ramas +21,68→+5,18 (referencia +6,00); el arco superior aún parece añadido. Parcial.
- [ ] (corrección) **A3** · El reborde secundario sube de +7,50 a +8,08 (referencia +2,60). Fallida.
- [ ] **A4** · Excluida: el giro y el apoyo siguen sin ancla común.
- [ ] (corrección) **A5** · Caída izquierda −27,15→−24,30 (referencia −12,44); el encaje de la pestaña sigue rígido. Parcial.
- [ ] (corrección) **B1** · Flanco de cuero −9,69→−15,14 (referencia −18,00); se distingue mejor, pero no se une toda la salida. Parcial.
- [ ] **B2** · Excluida: preservar la curva y el ancho medidos.
- [ ] **B3** · Excluida: no se separa el canto de la sombra en un tramo suficiente.
- [ ] (corrección) **B4** · Gradiente transversal +14,36→+13,22 (referencia +4,20); el corte lateral sigue visible. Parcial.
- [ ] **C1** · Excluida: preservar el borde alto que ya coincide.
- [ ] (corrección) **C2** · Caída del labio −4,29→−12,67 (referencia −16,50); la forma aún no tiene continuidad. Parcial.
- [ ] (corrección) **C3** · El empalme suaviza el corte inferior en el recorte, sin validar todo el nudo. Parcial.
- [ ] (corrección) **C4** · Borde exterior x1267→1274 en y224 (referencia x1273); se introduce un corte en el interior. Fallida.
- [ ] **D1** · Excluida: la transición del cabo sigue cambiando de rama.
- [ ] **D2** · Excluida: se conserva el arco inferior; no inferir el superior.
- [ ] **D3** · Excluida: el parcial de volumen no justifica volver a retocar la misma zona.
- [ ] (corrección) **D4** · Entrada −10,32→−8,30 (referencia +19,80), sigue invertida. Fallida.
- [ ] (corrección) **D5** · Caída anticipada en la piel +17,82→+4,47 (referencia −2,29); conservados núcleo y contacto, queda un resto. Parcial.

Rúbrica nominal: F1b (1,10) A2/A3/C4; L5c (0,59) C2/D5; P3c (0,50) B1/C3; P5a (0,40) A5/B4/D4. No se modifican notas ni pesos.

**Decisión: no adoptar 1004.** Los empalmes medidos mejoran por zonas, pero el pie entero aún muestra líneas añadidas en A y una vuelta rígida en C. Conservar evidencia parcial; no iterar con los mismos campos ni repetir warp, recorte rectangular o aclarado de D5. Siguiente hipótesis: trazar primero la cara visible completa y sus uniones como una sola forma conectada, comprobando que no conserve un borde antiguo debajo. 999 candidata anterior, 992 estudio retenido, 982 base de pintura y 452 máster intacto.

[Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1004.csv) · [Control C4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preflight_c4_1004.csv) · [Cotejo / Comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1004.csv) · [Python estudio / Study](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1004.py) · [Python cotejo / Metrics](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_empalmes_1004.py)

<a id="caras-conectadas-a3-c4"></a>

## Separar las uniones falsas de A3 y C4 · 23:30 Madrid

Recortes limpios y original superpuesto al 50 %. En A3, suma de subidas por píxel dentro de la transición que debería bajar de piel a cuero; en C4, subida dominante en vertical a cada x del interior de la vuelta y control en el borde exterior. Tres desplazamientos de ±1 px y escalas σ 0,7/1,0/1,4. Las medidas no identifican anchuras.

- **A3:** en y346 y y350, la suma de subidas entre x1055 y x1061 en 1004 es +9,55 a +29,33; en el original, 0 a +6,46. La subida adicional cae en x1058 en 18/18 cortes de 1004. En 999 ese tramo apenas sube (0 a +0,22); la versión reconstruida introdujo el perfil doble, no lo heredó del dedo.
- (corrección) **A3:** partir de la piel intacta de 999 en ese flanco. Diseñar una transición de piel a cuero con una única caída hasta el surco, uniendo las dos superficies antes de colorearlas, en x1055–1071/y342–354. No retocar el reborde sobre 1004 ni pintar una tercera banda. Conservar el dedo y el retorno A4. Validar que la suma de subidas del flanco de piel no supere la banda original, además de conservar un único surco. F1b (1,10 nominal).
- **C4:** en el interior x1265/1268/1271, ninguna de las tres columnas del original tiene una subida dominante fuerte en la misma altura en los 27 cortes. 1003 y 1004 dan 27/27 subidas de ≥7 en la franja y217–220, acotadas a y218–219 en 1004. En x1274, en cambio, el original sí aclara ahí en las nueve sondas: es control del borde exterior y no se debe borrar. El escalón persistente ya no es sólo la posición del borde exterior.
- (corrección) **C4:** reconstruir una sola cara interior de la vuelta entre x1264–1272/y216–225, continua a ambos lados de y219. Proteger x≤1261 (cordón/nudo) y x≥1274 (salida exterior), y no volver a desplazar el contorno completo. Comparar por separado la pérdida de la junta interna y la continuidad del perfil externo. F1b (1,10 nominal).

Dos hipótesis nuevas para agrupar; no sumar como correcciones los ajustes de 1004. Sin repintar ni cambiar notas o pesos efectivos.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_conectadas_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_conectadas_1004.py)

<a id="anclas-a2-b4"></a>

## Anclas de la cresta A2 y del asiento B4 · 17 dic., 00:00 Madrid

Recortes limpios y original superpuesto al 50 %. Sondas verticales en torno a las transiciones, con desplazamientos laterales −1/0/+1 px y escalas σ 0,7/1,0/1,4. Las medianas de bandas describen caras bajo la sonda, no límites físicos ni un cambio de anchura.

- **A2:** antes del arco ya probado, en x1050/1054 el original muestra una caída superior en y240–242, con pendiente −17,03 a −8,84; 1004 conserva el perfil de 999, con sólo −4,90 a −1,61 y el máximo repartido entre y240 y y248. En x1058 queda clara en exceso la cara que recibe el giro (diferencia posterior +9,17 a +44,79 frente a −5,82 a +10,38). Cerrar el claro de x1068 no conectó la cresta a su arranque.
- (corrección) **A2:** prolongar la cara superior hasta su arranque visible de x1049–1060/y239–260, conectándola con el cuero ya presente por debajo. Definir la unión con la piel por un límite común, antes de asignar tono, y comprobar en x1058 que ya no quede una franja clara separada. No rehacer el parche de x1068 ni mover el canto opuesto o B. F1b (1,10 nominal).
- **B4:** antes del remate, en x1196 la plantilla aclara después del giro +5,45 a +10,14 en el original y +28,10 a +37,51 en 1004. Más adelante, en x1208, el original aún aclara (+4,46 a +18,70), pero 1004 oscurece (−15,09 a −6,11). La subida principal de x1208 ya coincide en y347–348. El fallo cambia de signo dentro de la misma cara y no se corrige con otro parche lateral.
- (corrección) **B4:** construir una sola cara receptora estrecha desde x1195 hasta x1213, enlazada con el remate y el apoyo que ya está visible en ambos extremos. Controlar el orden de valores después del giro tanto antes como después de x1204, en lugar de iluminar otro punto. Mantener el final de la diagonal y el canto inferior; no dibujar bajo la oclusión. P5a (0,40 nominal).

A2, A3, B4 y C4 delimitadas para la próxima salida conjunta. No volver a contar los retoques de 1004. No se repinta con menos de diez. Sin cambio de notas ni de pesos efectivos.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_a2_b4_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_a2_b4_1004.py)

<a id="raices-a5-b1-c2"></a>

## Arranques visibles de A5, B1 y C2 · 17 dic., 00:30 Madrid

Recortes limpios y original superpuesto al 50 %. Sondas verticales con desplazamiento lateral −1/0/+1 px y escalas σ 0,7/1,0/1,4. Se distinguen caída inicial, cara que gira y plano receptor. Las posiciones son señales tonales, no medidas de ancho ni pruebas de bordes ocultos.

- **A5:** en x1070 el original pasa a sombra en y385 en nueve de nueve lecturas, mientras que 1004 lo hace en y389–390. La diferencia entre raíz y sombra es +27,80 a +43,38 en la referencia frente a +10,27 a +14,95 en 1004. El problema no está sólo en lo cuadrado del pie de la pestaña; falta conectarla al cuero por arriba.
- (corrección) **A5:** llevar la cara visible de A hacia la pestaña en x1067–1072/y381–391, uniendo la raíz y el centro existente sin añadir un límite al llegar a la plantilla. Dejar intactos el dedo, lo que queda por debajo de y395 y el canto. No repetir el recorte lateral probado en 1003/1004. F1b (1,10 nominal).
- **B1:** en x1113/1117, donde no llegó la mayor parte del último parche, el original cae entre y306–308, con pendiente −28,43 a −8,14; 1004 cae en y308–309 con −9,18 a −4,66. La diferencia desde la cara superior a la sombra sigue en −0,01 a +13,50 en 1004, frente a +28,42 a +70,23 en el original. La mejora central no construye la entrada.
- (corrección) **B1:** formar la entrada visible del cuero entre x1110–1122/y302–314 y unirla al tramo que ya gira en x1121. Conservar la silueta de A y la salida al plano de piel desde y315. No completar lo tapado ni repetir el sombreado de x1125. P3c (0,50 nominal).
- **C2:** en x1202 la diferencia entre cara y sombra es +26,84 a +37,46 en el original; en 1004, −1,99 a +16,46. En x1210 se recupera parte de la caída, sin resolver el empalme proximal. En x1194/1198 las lecturas del original dan otro régimen; no aplicar un desplazamiento uniforme.
- (corrección) **C2:** conectar el inicio del labio en x1198–1206/y222–233 con el plano de cuero que continúa a la derecha, sin volver a prolongarlo sobre la piel. Resolver como límite compartido, con x1194 como control exterior, x≥1207 y y≥237 intactos. L5c (0,59 nominal).

A2, A3, A5, B1, B4, C2 y C4 delimitadas como siete cambios nuevos. Sin repintar ni cambiar peso o nota. No aplicar una salida por debajo de diez.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/raices_a5_b1_c2_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/raices_a5_b1_c2_1004.py)

### Apoyos C3 y D4 · 17 dic., 01:00 Madrid

Original registrado, controles 999/1004, recortes limpios y cotejo al 50 %. Sondas de tono con tres radios y tres alturas por estación; la cresta no mide el ancho.

- (corrección) **C3:** conectar la cresta corta del ramal frontal al cordón, sin tocar la vuelta de C4. En y241 la cresta de 1004 coincide con el original en x1232–1233, pero en y247–250 sigue en x1233 frente a x1230–1231. En y247, la diferencia x1231−x1236 es +8,78 a +23,51 en 1004 y +26,71 a +59,47 en el original. Empalmar x1228–1238/y242–251 como una cara continua, alineada con y241; proteger x≥1241. F1b (1,10 nominal).
- (corrección) **D4:** reconstruir el plano receptor desde la entrada x1253–1259/y326–332 hasta la cara central, sin mover el canto. En y330 el salto x1254→1258 sigue negativo en las nueve sondas de 1004 (−12,38 a −0,53); en el original es positivo (+8,83 a +25,37). En y334, por el contrario, 1004 ya se excede (+4,66 a +11,33 frente a −10,58 a +1,36). Usar el apoyo inferior desde y334 como control, no extender el aclarado. P5a (0,40 nominal).
- **D5:** el borrón se reduce, pero el gradiente de piel y272–274 sigue invertido respecto del original. No se cuenta otra corrección hasta localizar un límite reproducible entre piel y sombra de contacto.

Nueve cambios preparados: A2, A3, A5, B1, B4, C2, C3, C4 y D4. Sin repintar. Falta un cambio independiente antes de ejecutar la tanda; 1004 no se adopta, 992 retenida, máster intacto.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/receptores_c3_d4_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/receptores_c3_d4_1004.py)

<a id="flanco-inferior-d5"></a>

### Flanco inferior del borrón D5 · 17 dic., 01:30 Madrid

En x1255→1260/y272–274, los nueve cortes crudos del original suben (+6 a +22); 1004 sube sólo en uno (−6 a +3). A tres escalas, original 27/27 subidas (+6,26 a +16,66), 1004 0/27 (−6,49 a −1,77). Los píxeles de 999/1004 son idénticos en x1252–1272/y272–277 (la huella D5 de 1004 acaba en y271). La caída fuerte sigue a la derecha: delimitar el flanco receptor de piel x1255–1263/y272–276 entre el empalme superior y la piel inferior. Mantener intactos el núcleo x≥1267 y el tramo superior y≤271. L5c (0,59 nominal). No repetir el aclarado de 1004.

- **A1** · Fuera: arco bajo y pliegue sin separar.
- (corrección) **A2** · Unir la cresta alta a su raíz.
- (corrección) **A3** · Quitar el doble labio con una transición piel–cuero.
- **A4** · Fuera: sin ancla común entre giro y apoyo.
- (corrección) **A5** · Conectar la pestaña con el cuero superior.
- (corrección) **B1** · Completar la entrada visible sin mover A.
- **B2** · Fuera: mantener ancho y curva medidos.
- **B3** · Fuera: canto y sombra aún ambiguos.
- (corrección) **B4** · Unir la salida con la plantilla, sin acortar.
- **C1** · Fuera: conservar el borde alto alineado.
- (corrección) **C2** · Conectar el inicio del labio, no extenderlo sobre piel.
- (corrección) **C3** · Conectar el nudo frontal con el cordón.
- (corrección) **C4** · Quitar la junta interior conservando el contorno exterior.
- **D1** · Fuera: el cabo aún cambia de rama en el cotejo.
- **D2** · Fuera: preservar el arco inferior sin inferir el superior.
- **D3** · Fuera: sin contorno nuevo que justifique otro retoque.
- (corrección) **D4** · Reconstruir el arranque del apoyo sin mover el canto.
- (corrección) **D5** · Recuperar el flanco inferior de piel sin pintar el núcleo de la sombra.

Diez correcciones delimitadas y revisados los 18 puntos. Aún no ejecutadas; 992 retenida, máster intacto.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/flanco_d5_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/flanco_d5_1004.py)
