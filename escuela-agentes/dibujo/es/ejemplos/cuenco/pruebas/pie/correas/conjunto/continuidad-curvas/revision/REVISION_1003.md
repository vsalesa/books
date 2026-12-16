# Diez formas juntas 1003

**16 dic., 20:00 Madrid.** Una salida, diez correcciones y 1.840 píxeles desde 999, sin solapes. C3 recupera dos flancos en 10/13 cortes y A5 separa mejor la pestaña. A2 queda despegada, A3 dobla el canto y C4 deja un escalón. 1003 descartada, 992 retenida, máster intacto. 1 cotejo desde la 1002 mostrada a las 19:45 (50 desde la lámina 953).

[![1003](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_RECORTES.jpg) · [Mapa de decisiones previo / Prior decision map](REVISION_1002.md#retorno-a3-d4)

La forma se construyó con secciones continuas, pigmentos de la paleta del estudio y una máscara independiente por punto. La ejecución comprueba que las diez máscaras no se pisan y que el resto de la imagen queda idéntico a 999. El original sólo se usa para la medición y el cotejo. El rojo identifica píxeles cambiados frente a 999, no mejoras.

- [ ] **A1** · Excluida: no separar pliegue de piel y arco inferior sin otra referencia.
- [ ] (corrección) **A2** · La cresta superior domina en 12/27 (base 0, referencia 26); aparece un arco suelto. Fallida.
- [ ] (corrección) **A3** · Valle a x1066 en y346 (base 1062, referencia 1067); quedan dos cantos en el pie entero. Fallida.
- [ ] **A4** · Excluida: no repetir el parche tonal; falta separar el giro del asiento.
- [ ] (corrección) **A5** · Contraste de −13,51 a +41,57 (referencia +54,04); la pestaña cierra mejor, aún cuadrada. Parcial.
- [ ] (corrección) **B1** · La subida pasa de y316 a 318 (referencia 318); el giro queda como un bloque aislado. Fallida.
- [ ] **B2** · Excluida: protegidos ancho y curva central ya medidos.
- [ ] **B3** · Excluida: no extender la sombra de borde sobre una pendiente ambigua.
- [ ] (corrección) **B4** · Desaparece la inversión tras el asiento en 21/36 (base 0, referencia 36); queda un corte recto. Parcial.
- [ ] **C1** · Excluida: no desplazar ni volver a suavizar el borde alto que ya coincide.
- [ ] (corrección) **C2** · Subida de y233 a 239 (referencia 235): se pasa y añade un recorte duro. Fallida.
- [ ] (corrección) **C3** · Dos flancos en 10/13 (base 1, referencia 13); el frente aún termina con un corte horizontal. Parcial.
- [ ] (corrección) **C4** · Borde x1269→1277 en y216 (referencia 1277); el retorno nuevo forma un escalón visible. Fallida.
- [ ] **D1** · Excluida: el cabo se confunde con otra rama del contorno.
- [ ] **D2** · Excluida: arco inferior de control; sin empalme superior homologado.
- [ ] (corrección) **D3** · El flanco interior sube de +4,42 a +7,13 (referencia +16,45); no recupera volumen continuo. Parcial.
- [ ] (corrección) **D4** · Subida de +4,28 a +11,38 (referencia +15,24); se lee mejor cerca del centro, no en toda la unión. Parcial.
- [ ] **D5** · Excluida: conservar la evidencia parcial anterior; no repetir aclarado del borrón.

Rúbrica nominal: F1b (1,10) A2/A3/C2/C4; L5c (0,59) A3/C2/D3; P3c (0,50) B1/C3; P5a (0,40) A5/B4/D4. No se modifican notas ni pesos.

**Decisión: no adoptar 1003.** Los mejores puntos numéricos no compensan los quiebros. No repetir el mismo perfil sintético recortado en un rectángulo. La siguiente hipótesis debe unir las caras existentes con máscaras que lleguen a una junta real, sin dejar un contorno paralelo. Priorizar el empalme de la cresta A2, los flancos C3 y el límite C4. No usar ninguna de estas correcciones como aprobada. 999 candidata anterior, 992 estudio retenido, 982 base de pintura y 452 máster intacto.

[Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1003.csv) · [Cotejo / Comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1003.csv) · [Python estudio / Study](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_formas_1003.py) · [Python cotejo / Metrics](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_formas_1003.py)

<a id="costuras-a2-c4"></a>

## Por qué se separan A2 y C4 en la 1003 · 20:30 Madrid

Se compararon los recortes limpios y la superposición de 1003. Las sondas verticales en original, 999 y 1003 se repiten con desplazamientos laterales −1/0/+1 px y σ 0,7/1,0/1,4. Los gradientes describen cambios de valor dentro de las caras, no una anchura medida.

- **A2:** en x1062–1071 la subida que separa las dos ramas mide +14,20 a +30,27 en las 36 sondas de 1003, frente a +0,12 a +11,53 en las correspondientes del original. La caída inferior se mantiene en las mismas coordenadas que en 999 y los máximos cambios de su gradiente no llegan a 0,02. En x1068 son dos transiciones de distinto signo: subida y262–263, caída y269–272. La nueva cresta no sustituyó el límite anterior; añadió una segunda pieza por encima.
- (corrección) **A2:** sustituir el contorno viejo y el claro intermedio como **una sola cara conectada** al cuero actual. En x1062–1071 la máscara debe atravesar la caída vieja (hasta y278 en las secciones más bajas) y terminar dentro de cuero, donde no queden dos límites aparentes. Entrar y salir del área por juntas visibles, no por una caja estrecha. Conservar piel por encima, ancho no confirmado y x≥1083. Verificar que se atenúa el claro sin crear otro borde al llegar al cuero ni variar B. F1b (1,10 nominal).
- **C4:** en x1270 el máximo de salida de 999 cae en y216; 1003 lo concentra en y220 (+21,99 a +35,31, original +1,92 a +4,99 en la misma ventana). En x1270 y x1273 también aparece una subida temprana en y206. El límite nuevo coincide con el extremo de la máscara, no con una junta del nudo. No queda delimitada otra solución: identificar primero el límite inferior visible de la vuelta frente al nudo, no volver a desplazar el escalón ni forzar una tangente. F1b (1,10 nominal).

Una propuesta nueva para la próxima pasada, no se vuelven a contar las diez de 1003. Sin cambio de nota o pesos efectivos. Siguiente: verificar dónde acaba el frente de C3 y si comparte o no el salto inferior de C4.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/costuras_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/costuras_1003.py)

<a id="empalme-c3-a5"></a>

## Empalme al cordón C3 y cuello de A5 · 21:00 Madrid

Recorte limpio y superposición al 50 %. Sondas horizontales con desplazamiento de altura −1/0/+1 px y σ 0,7/1,0/1,4. Las dos caras en torno al máximo de C3 o el mínimo de A5 se analizan por separado. Los extremos de gradiente no se leen como ancho del material.

- **C3:** a y238 el frente de 1003 coincide con el original en x1233–1234. A y246–250 el original ya cae en x1230–1231 en las 27 lecturas; tanto 999 como 1003 se quedan en x1233. En y242–244 la sonda del original alterna con otra rama: no usar el máximo aislado para inferir la ruta. El resultado pasa el objetivo superior sin construir su salida.
- (corrección) **C3:** conservar el estudio superior de y228–240 como evidencia, no como aprobado. Reconstruir en y238–249 el empalme visible del frente con el cordón, como una sola sección que gira y se mezcla con la hebra existente, no como un parche claro que termina en y242. Proteger x≥1241, el retorno C4 y el cordón desde y250. Exigir dos flancos cuando sean homologables y una salida continua en los recortes limpios y en el pie entero. P3c (0,50 nominal).
- **A5:** en y392–394 el flanco izquierdo de 1003 se fija en x1065 en 18/18 lecturas; el original varía x1061–1066. En y392 la caída izquierda en 1003 es −34,21 a −15,68 frente a −17,37 a −6,77 en el original. En la derecha, el original aguanta una transición marcada en x1072 en y394. La pestaña de 1003 parece cuadrada por el borde izquierdo añadido, no porque haya que volver a oscurecer el centro.
- (corrección) **A5:** conservar como referencia la junta derecha cerca de x1072 y reconstruir sólo el hombro izquierdo del remate, en x1061–1070/y389–396. Hacer que pierda definición al bajar hacia la plantilla en lugar de recortarlo por x1065. No tocar el dedo, la plantilla desde y397 ni volver a dibujar el centro oscuro. Verificar los dos lados de la pestaña y el apoyo a escala final. P5a (0,40 nominal).

A2, A5 y C3 quedan preparadas como tres hipótesis nuevas y compatibles. No se repinta con menos de diez. No cambian notas ni pesos efectivos; C4 sigue pendiente de separar su vuelta del cabo.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/salidas_c3_a5_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/salidas_c3_a5_1003.py)

<a id="empalmes-b1-b4"></a>

## Cara de entrada B1 y empalme lateral B4 · 21:30 Madrid

Recorte limpio y superposición al 50 %. Sondas verticales en torno al giro y gradiente horizontal en su flanco, con desviación lateral −1/0/+1 px y escalas σ 0,7/1,0/1,4. Las transiciones corresponden a cambios de valor dentro de las caras visibles, no a dimensiones físicas.

- **B1:** en x1125 la subida hacia la piel de 1003 coincide con el original en y317–318. En el flanco superior, la caída queda en y311–312 (−11,17 a −7,84) frente a y308–309 (−27,23 a −14,54) en el original. En la copia el bloque no resuelve la cara de cuero entre esa caída y la salida hacia la piel. Tampoco se corrige el flanco con volver a desplazar el punto claro.
- (corrección) **B1:** construir sólo el hombro del lado de cuero, hacia x1121–1133, y306–314, usando la continuación ya visible de B como empalme. Unirlo con el giro y dejar como controles la salida hacia la piel en y317–319, A y x≥1136. No añadir una raya oscura ni reconstruir por debajo de A. Exigir que ambos flancos se distingan a tamaño de pie entero. P3c (0,50 nominal).
- **B4:** el máximo ascendente en x1209 ya coincide en y347–348, pero en x1203 1003 introduce un gradiente cruzado de +7,57 a +19,75 frente a +0,96 a +4,61 en 999 y +1,92 a +10,13 en el original. En el recorte coincide con la entrada recta del parche. No es evidencia de que haya que mover el borde inferior o alargar el remate.
- (corrección) **B4:** rehacer únicamente la unión lateral de la plantilla con la entrada del remate, x1199–1207/y343–351, siguiendo la continuidad del plano claro hasta el centro ya medido; no repetir la reconstrucción completa de la franja. Evitar el salto en x1203 y proteger desde y352, x≥1208 y el final de B. Cotejar continuidad y que el valor no vuelva a caer delante del canto. P5a (0,40 nominal).

Cinco propuestas preparadas: A2, A5, B1, B4 y C3. No se repinta con menos de diez. No cambian notas ni pesos efectivos.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_b_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/empalmes_b_1003.py)

<a id="conexion-d4-d5"></a>

## Entrada de D4 y pendiente de piel en D5 · 22:00 Madrid

Recortes limpios y superposición de 1003 al 50 %. Se miden diferencias horizontales en dos tramos por altura con tres desplazamientos (−1/0/+1 px) y escalas σ 0,7/1,0/1,4. Los contrastes no miden anchura ni convierten un mínimo de valor en borde.

- **D4:** en y330 el tramo x1254→1258 aclara en el original en las nueve lecturas (+8,83 a +25,37); 999, 1002 y 1003 oscurecen en las nueve. La 1003 va de −14,26 a −2,30 en la entrada, aunque sí aclara de x1258 hacia x1263. El problema no está en la misma parte que el parche central. A y334 hay cambio de signo y no se extrapola.
- (corrección) **D4:** unir el plano que llega por x1254–1259 al asiento central sin moverlo ni aclararlo entero. Limitar a y329–332; desvanecer la llegada siguiendo el contacto real, sin dibujar un canto nuevo ni suprimir la sombra al pie del talón. Proteger x≥1260 en esta pasada y el canto inferior. P5a (0,40 nominal).
- **D5:** de x1255 a x1262, el original no pierde luz en ninguna de las 27 lecturas de y268/270/272. La 1003 y la 999 oscurecen en las 27 (hasta +20,67 de caída). La 1002 acorta la mancha, pero no recupera la dirección del gradiente. Al mismo tiempo la caída contigua de x1262 a x1269 es más intensa en el original. No conviene aplanar ambas caras como si todo fuese el borrón.
- (corrección) **D5:** prolongar la pendiente suave de piel hasta el arranque de la sombra, usando x1254–1256 como ancla estable. Recomponer sólo el plano de piel x1257–1265/y266–271 e incorporarlo a la pendiente existente antes de x1269, no blanquear una mancha aislada ni repetir la reducción de ancho por umbral. Mantener el núcleo de sombra y cuero desde x1269 y las alturas y≥272. Comprobar la dirección de la pendiente y la conservación del contacto, además del alcance anterior. L5c (0,59 nominal).

Siete propuestas: A2, A5, B1, B4, C3, D4 y D5. No se repinta con menos de diez. Sin cambio de nota o pesos efectivos.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/conexion_talon_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/conexion_talon_1003.py)

<a id="salidas-a3-c2-c4"></a>

## Un solo borde en A3, labio en C2 y salida de C4 · 22:30 Madrid

Recorte limpio y comparación al 50 %. Sondas sobre los dos lados de cada unión con desplazamiento −1/0/+1 px y escalas σ 0,7/1,0/1,4. Los picos describen transiciones, no anchos físicos.

- **A3:** en y346 y y350 aparece una subida en x1058 en las 18 sondas de 1003, de +3,18 a +11,02. En el original la primera subida más débil queda en x1055–1057 y no supera +4,74. 1003 acerca el valle correcto, pero añade un reborde hacia el dedo. (corrección) Reconstruir un único arco de contacto en y342–351, x1055–1069, suavizando el falso reborde sin desplazar el dedo ni alargar la correa. El frente de cuero y la piel se encuentran en una sola transición; no dibujar un segundo valle. F1b (1,10 nominal).
- **C2:** en x1207 y x1210 el original tiene primero un labio oscuro a y229–232 y luego la salida hacia la piel en y233–236. En 1003 la salida ya cae en y238–241 y el primer flanco no supera −6,29 en magnitud, frente a −22,19 a −11,00 en el original. (corrección) Recuperar la cara del labio de cuero en x1205–1212/y227–236 y empalmarla con la transición que aún existe, sin extender el parche hacia y238–241 ni cambiar la piel desde y244. No rehacer el perfil completo. L5c (0,59 nominal).
- **C4:** en y222–226, la caída interior próxima a x1259–1261 coincide aproximadamente entre original y copia. El borde de fondo del original se sigue en x1273–1274 en las 27 sondas; la 1003 vuelve a x1264–1268 justo después de y220. El defecto comprobable es la salida hacia el fondo, separada del cordón interior. (corrección) Construir el contorno extremo como una sola salida continua hasta y226, sin modificar la caída interior x≤1261. Mantener el cordón y el nudo originales; no crear un escalón en y221 ni forzar una unión más abajo sin validarla. Comprobar la conexión distal antes de repintar: y227–229 no se usa como ancla si cambia de rama. F1b (1,10 nominal).

### Mapa completo antes de ejecutar

Validar primero que las diez máscaras respetan los controles y llegan a juntas reales. Recorrer la lámina numerada 986 ya enlazada; siguen las mismas zonas. Aplicar una vez en una sola salida, sin traer píxeles de la referencia. Revisar a igual escala, original encima al 50 %, recortes por punto y pie entero. Si una corrección cae en el control previo, no ejecutar con menos de diez.

- [ ] **A1** · No: no hay nueva separación entre el arco inferior y el pliegue de piel.
- [ ] (corrección) **A2** · Sí: fundir el borde previo y el claro intermedio en la misma cara.
- [ ] (corrección) **A3** · Sí: quitar el doble contacto junto al dedo gordo.
- [ ] **A4** · No: el giro y el apoyo siguen sin ancla común.
- [ ] (corrección) **A5** · Sí: devolver continuidad al hombro izquierdo de la pestaña.
- [ ] (corrección) **B1** · Sí: reconstruir el hombro visible de cuero sin mover la salida.
- [ ] **B2** · No: preservar la curva y el ancho medidos.
- [ ] **B3** · No: no se separa el canto de la sombra en un tramo suficiente.
- [ ] (corrección) **B4** · Sí: unir lateralmente la plantilla con el remate.
- [ ] **C1** · No: preservar el borde alto que ya coincide.
- [ ] (corrección) **C2** · Sí: recuperar el labio, no volver a extender el recorte sobre la piel.
- [ ] (corrección) **C3** · Sí: empalmar el frente con el cordón existente.
- [ ] (corrección) **C4** · Sí: reconstruir la salida de la vuelta hasta y226, con control distal previo.
- [ ] **D1** · No: la transición del cabo sigue cambiando de rama.
- [ ] **D2** · No: el arco inferior se conserva; no inferir el superior.
- [ ] **D3** · No: el volumen parcial de 1003 no justifica volver a retocar la misma zona.
- [ ] (corrección) **D4** · Sí: conectar el lado de entrada con el asiento central.
- [ ] (corrección) **D5** · Sí: restituir la pendiente de piel sin tocar sombra de contacto ni cuero.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/salidas_a3_c2_c4_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/salidas_a3_c2_c4_1003.py)
