# 20 dic., 19:30 Madrid · Diez empalmes interiores 1038 · 36 cotejos desde la 1002 mostrada a las 19:45 (85 desde la lámina 953).

A2 y A3 mejoran localmente. A4 y C4 conservan los giros antiguos. No se adopta: 992 retenida, máster intacto.

[Mapa A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/../imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1038.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1038.py)

[Preparación](PREPARACION_POS1037.md): una ejecución, 10 correcciones disjuntas, 1230 píxeles, sin recorte RGB, ocho controles sin alertas y protecciones adicionales intactas. 0/42 cierres; archivado 31/100. El rojo compara con la 992, no con el original.

A σ1,4, A2 alcanza x1104,5 y +6,74 frente a +18,37 de referencia; A3 pasa de x1059,5 a x1063,5 frente a x1064,5. A4/C4 no desplazan su pico; C3 sigue con pendiente negativa. La menor diferencia de gradiente en el ajuste no equivale a mejora visual global. F1b 1,10 (A1/A3/A4/B4/C4/D3), L5c 0,59 (C3/D2/D5), P3c 0,50 (A2): pesos nominales, sin cambiar puntuación.

- (corrección) A1: baja el salto antiguo; no cambia de sitio.
- (corrección) A2: la inserción recupera una subida reconocible, aún débil.
- (corrección) A3: el valle se acerca al pliegue original; falta profundidad.
- (corrección) A4: se reduce el salto antiguo sin mover la frontera.
- (corrección) B4: suaviza el falso salto; todavía falta el descenso correcto.
- (corrección) C3: no vuelve la subida de luz.
- (corrección) C4: debilita el borde viejo; no desplaza el giro.
- (corrección) D2: aparece una subida interior tenue sin mover el contorno.
- (corrección) D3: la unión interna sigue en el mismo sitio.
- (corrección) D5: acerca la caída a la sombra, pero el cambio de piel es leve.

Siguiente: conservar solo la evidencia local A2/A3. La condición de borde fija reduce el salto, pero no sustituye los bordes dominantes de A4/C4. Diagnosticar por dónde continúa cada cara antes de ampliar nada; no repetir el ajuste de curvatura cambiando solo amplitud.

## 20:00 Madrid · Segunda comprobación: la ganancia de A3 es más robusta que la de A2

Se exige que los dos extremos sean interiores y de signo correcto, con pendiente de al menos 3 y a no más de 1 px de sus homólogos en el original. Escalas σ0,7 y σ1,6, distintas del registro anterior. Es una comprobación de continuidad en recortes registrados, no una evaluación independiente del dibujo ni una medida de anchura.

- **A3:** 1038 mantiene ambos extremos en 15/22 medidas con par válido en el original; 992 y 1037, 0/22. Entre y345 e y350 coincide a ambas escalas. Conservar evidencia de ese recorrido, no el parche entero.
- **A2:** 1038 coincide en 3/10, todas a σ0,7, frente a 0/10 de 992 y 5/10 de 1037. Mejora el punto antes citado respecto a 992, pero no es el mejor candidato para el par completo. No trasladar el ajuste de 1038 a A2 como si hubiera resuelto la inserción.

Sin nuevo dibujo. 1038 no adoptada, 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/pares_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/validar_pares_pos1038.py).

## 20:30 Madrid · Los bordes de color y luz no son lo mismo

El ajuste 1038 conserva exactamente R−B y R−G de la 992 en todo el recorte; no traslada las señales cromáticas. Se midieron máximos locales por separado en 34 filas, a dos escalas. Estas diferencias de canales son apoyo diagnóstico, no separación de materiales por sí solas.

- **A4:** en la 992 el máximo de R−B cae a ≤1 px del salto de luz en 32/32 mediciones; en el original ocurre en 3/32. En y342 y σ1,4, la 1038 conserva el máximo de color en x1112,5 y el salto de luz en x1113,5; el original tiene el salto de luz en x1119,5 y un contraste de color menor. No arrastrar la raya de color con el borde: reconstruir las dos caras y comprobar si esa raya pertenece a la 992 y no al original.
- **C4:** en y194 el original concentra caída de luz y de R−B en x1263,5 a ambas escalas. En 1038 quedan separadas: caída de luz en x1261,5 y máximo de contraste R−B en x1266,5, con signo contrario. Esa evidencia apoya probar una reconstrucción de color y luz de la cara interior en el tramo central, sin tocar el borde exterior. No extrapolar a los extremos, donde no sigue el mismo patrón.

No repetir una corrección solo de luminancia con más fuerza. Sin nuevo dibujo; 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contrastes_rgb_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/contrastes_rgb_pos1038.py).

## 21:00 Madrid · Qué cara debe ocupar la franja intermedia

Medianas de cinco filas y tres ventanas disjuntas, comparadas dentro de cada imagen para no copiar valores absolutos del original. Se recoge luminancia y diferencias R−B/R−G. Las ventanas son zonas de diagnóstico, no máscaras para pintar.

- **A4, y342:** en el original la franja x1113–1116 pertenece al lado oscuro en luminancia (−9,97 respecto a x1105–1109, −68,75 respecto a x1123–1127). En 992 se comporta como la piel (+76,72 respecto al lado oscuro); 1038 reduce la discrepancia pero sigue en +64,51. R−B en esa franja coincide con el lado claro de la 992, no con el lado al que debe volver. El cambio siguiente debe sustituir la cara, no bajar el contraste del borde actual.
- **C4, y194:** x1263–1264 es +50,46 más clara que x1266–1267 en el original, pero −18,53 en 992 y −4,75 en 1038. La 1038 mueve el contraste en la dirección correcta sin invertir la relación. El giro no se arregla oscureciendo uniformemente x1263–1264: hay que conservar la luz relativa de esa franja y entender primero el empalme con el lado oscuro, que ya roza la protección x≥1267. No mover esa protección.

No es evidencia suficiente para pintar los extremos ni para reaplicar el método de 1038. Sin nuevo dibujo; 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_caras_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_caras_pos1038.py).

## 21:30 Madrid · Comprobación RGB: mover el salto entero no basta

Reutilicé el perfil anclado, esta vez por los tres canales con un centro común, usando solo colores de las caras de la 992. Diez secciones factibles sin recortar valores, con los extremos y sus exteriores intactos. Es cálculo de perfiles, sin imagen nueva.

- **A4:** y342 a σ1,4, el salto principal sí se mueve a x1119,5 y la masa de luz de la diana se acerca al original (60,30 frente a 64,92). Pero se comprime en esa diana un contraste R−B de 4,12, frente a 0,54 en el original. Trasladar los tres canales juntos sustituiría un borde viejo por un borde de color demasiado fuerte. El color debe enlazarse a otra escala que la luz, respetando ambos extremos.
- **C4:** y194, la caída queda en x1263,5 a σ0,8, pero en x1262,5 a σ1,4. A esa segunda escala la masa de caída mejora a 31,93 frente a 28,91 de 1038, lejos de 49,58; R−B queda a 0,38 frente a 2,29. Forzar más contraste en un centro único no prueba que exista espacio antes de x1267.

No usar estos perfiles como máscaras. Para A4, comprobar un color de transición más ancho sin arrastrar la raya antigua. Para C4, separar el giro del cambio de cara para no comerse el margen protegido. 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/secciones_rgb_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/secciones_rgb_pos1038.py).

## 22:00 Madrid · Cuánto contraste de color cabe sin cambiar las anclas

Cota necesaria, no un perfil pintado. En la diana se usa la variación total R−B o R−G del original; fuera de ella se limita cada paso al p90 de la pendiente original de esa sección. Los extremos de la 992 se mantienen. Si la diferencia entre extremos excede la suma disponible, no cabe bajo ese criterio; si queda por debajo, aún hay que demostrar un empalme suave.

- **A4, y342, σ1,4, R−B:** las anclas de la 992 difieren 5,03; la sección admite 3,96 con el límite elegido. Es la única de 20 medidas de A4 que no cabe, pero está en pleno tramo central. Ensanchar un poco el paso de color no basta bajo las mismas anclas y el mismo límite. Hay que buscar una muestra estable de la cara oscura, no modificar los extremos por conveniencia.
- **C4, y194, σ1,4, R−B:** la diferencia firmada entre anclas es −0,08 y el descenso original en la diana −2,36. Para obtenerlo manteniendo los extremos, otra parte del recorrido tendría que subir +2,28. Que el presupuesto total alcance no identifica una cara que admita ese retorno. Localizar la subida real o ajustar la diana, sin mover el contorno protegido.

Sin nuevo dibujo. 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/margen_color_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/margen_color_pos1038.py).

## 22:30 Madrid · D5: el salto restante va a lo largo del talón

Medí la pendiente de arriba abajo en tres franjas. La señal se compara con la piel vecina x1249–1254 de cada imagen; el CSV también conserva la pendiente sin normalizar. La franja protegida x1264–1272 es idéntica en la 992 y la 1038.

- En la piel próxima (x1260–1263), y270,5 a σ1,4, la pendiente relativa es +5,36 en 992, +5,09 en 1038 y −0,83 en el original. A σ0,8 se repite la discrepancia: +6,02, +5,91 y −2,37. La 1038 acerca un pico transversal local, pero no resuelve este cambio de signo longitudinal.
- Debe rehacerse la unión de la piel hacia y270–272 sin extender el aclarado al núcleo x≥1264 ni a las filas y254–262. Probar un retorno oblicuo de piel a piel, no otro brillo centrado. La comprobación previa debe exigir mejora en ambas direcciones y conservar la sombra exactamente.

La 1038 no confirma una mejora de D5 en conjunto. Sin nuevo dibujo; 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_longitudinal_d5_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_longitudinal_d5_pos1038.py).

## 23:00 Madrid · D5: anclar la sombra no evita un salto al lado

Comprobación numérica de una transición oblicua dentro de la piel, con amplitud acotada y cero cambio en x≥1264. Se ajustó una sola amplitud a dos escalas con filas de piel relativa y pendientes longitudinales; no se generó una imagen.

- En y268, σ1,4, la franja se acerca al nivel del original: −24,41 en 992, −2,17 en el perfil y +5,57 en el original. En y270,5 baja el salto longitudinal de +5,36 a +0,38 sin alterar la sombra, pero el original es −0,83.
- En y270, la caída a la entrada de la sombra empeora: −4,05 en 992, −9,50 en el perfil y −6,54 en el original. El valor relativo mejora arriba, pero el modelo sobrecompensa abajo. Mantener el núcleo intacto no es suficiente si el plano de piel acaba con una rampa brusca justo al lado.

No aplicar ese perfil. Siguiente: limitar también la pendiente transversal en la vecindad x1263/1264 y verificar que no empeora y270–272 al recuperar y266–269. Sin nuevo dibujo; 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/margen_diagonal_d5_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/margen_diagonal_d5_pos1038.py).

## 23:30 Madrid · Cuatro recorridos: distinguir continuidad de posición

Seguimiento de extremos conectados a σ0,7 y σ1,6, con medianas de tres líneas. Solo hay respaldo cuando ambas escalas coinciden a 1 px, el pico supera 3 y queda dentro de la ventana. Un recorrido respaldado no significa que esté en el sitio correcto. El seguimiento compartido conserva exactamente la salida anterior en el control de regresión.

- **A1:** la referencia respalda 9/11 estaciones; 1038 conserva el borde viejo en x1020–1028. Donde ambos recorridos están respaldados, la diferencia aún es de 4–6 px. Rehacer el cambio de cara en vez de eliminar una irregularidad puntual; no completar por interpolación las posiciones no respaldadas x1024–1025.
- **B4:** el descenso original sigue una curva en 10/11 estaciones (de y354,5 a y352,5). Ni 992 ni 1038 conservan esa caída con el doble criterio. Usar ese recorrido como diana y mantener el contacto profundo separado.
- **C3:** con la regla estricta, la subida clara se confirma solo en 3/7 estaciones del original, pero la caída está en 7/7 y en ninguna de 1038. Priorizar el empalme de la caída en y211–217 en vez de imponer un brillo continuo donde no hay ancla.
- **D3:** ambos recorridos son continuos en 5/5, pero el de 1038 queda 4–5 px a la izquierda; no es un problema de suavidad. Antes de moverlo, respetar el límite y≥287 y dejar intacta la sombra de D5.

Sin nuevo dibujo. 1038 sigue descartada, 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/trayectos_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/trayectos_pos1038.py).

## 21 dic., 00:00 Madrid · Qué conservar del avance anterior en A5 y D1

Seguimiento de tres bordes a dos escalas con el mismo criterio que el cotejo anterior. La 1038 no intervino en estas zonas. No se cuenta como cambio nuevo recuperar evidencia de una prueba anterior.

- **A5:** en y365–367, 1037 recupera el hombro a 1 px del original a σ1,6 y con respaldo a ambas escalas, pero con aproximadamente el 40–43 % de su pendiente. En y373–374 el original no da respaldo al mismo recorrido; no extender sin comprobarlo. Conservar la evidencia superior, no trasladar todo el parche.
- **D1:** en y244–247, 1037 recupera la caída interior en x1269,5 a ambas escalas. A la vez refuerza el borde positivo vecino que ya está desplazado. En y246, σ1,6, la subida vecina queda 7 px a la izquierda; aumenta de +20,63 en 992 a +23,19, cuando el original tiene +17,46. Para la próxima tanda, separar el valle interior de esa subida y no reaplicar el campo anterior entero.

Sin nuevo dibujo. 1038 no adoptada, 992 retenida, archivado 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/aportes_a5_d1_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/aportes_a5_d1_pos1038.py).
