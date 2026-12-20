# 20 dic., 12:30 Madrid · Diez caras reconstruidas 1037 · 35 cotejos desde la 1002 mostrada a las 19:45 (84 desde la lámina 953).

A5 conecta mejor y D1 recupera sombra local. A4 deja halo y C4 no mueve el giro. No se adopta: 992 retenida, máster intacto.

[A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1037_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1037_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_1037.csv) · [Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1037.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_reconstruccion_1037.py)

Preparación: [plan de los 18 ID](REVISION_1036.md#20-dic-1200-madrid--plan-1037-reconstrucción-por-caras). Una ejecución, 10 huellas disjuntas, 1898 píxeles, ocho controles sin alertas y protección exterior alta de C4. 0/42 cierres; archivado 30/100. Medidas a σ 1,4: A5 +1,98→+2,90 (ref +6,77), D1 −2,76→−5,27 (ref −7,39); C4 sigue en x1259,5 frente a x1262,5. El rojo compara con la 992, nunca con el original.

Rúbrica nominal: F1b 1,10 (A1/A3/A4/A5/C4/D3), L5c 0,59 (B3/B4/D1), P3c 0,50 (A2). Cotejo asistido por gradientes y revisión visual; no se estima anchura ni se cambia nota, peso efectivo sin calcular.

Siguiente: abandonar la superposición de rampas sobre el borde viejo, que aún domina. Conservar evidencia local A5/D1; no cambiar la sombra D5.

- (corrección) A1: baja el contraste del borde obsoleto, que no se desplaza.
- (corrección) A2: la inserción queda débil; no reaparece el par.
- (corrección) A3: pliegue demasiado tenue; el borde anterior domina.
- (corrección) A4: aparece halo sobre la piel; el pico antiguo persiste.
- (corrección) A5: vuelve parte del hombro oblicuo, todavía débil.
- (corrección) B3: baja parte del falso salto de contacto, sin cerrar la unión.
- (corrección) B4: mejora el contraste del hombro; la posición no cambia.
- (corrección) C4: fondo fijo, el giro interior sigue fuera de posición.
- (corrección) D1: vuelve parte de la caída interna sin mover el contorno.
- (corrección) D3: se debilita el borde viejo sin alcanzar el giro.

## 20 dic., 13:00 Madrid · Cuánto salto conserva el borde viejo

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/masa_transicion_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/masa_transicion_pos1037.py). Medianas de tres líneas a dos escalas. Medimos la diferencia neta entre caras y la suma de pendiente del signo esperado en dos ventanas fijas: borde viejo y diana. La pendiente contraria entre las anclas detecta rebotes; el original también puede tenerlos, así que no se exige cero. No es una medida de anchura.

A σ 1,4, en secciones centrales:
- **A4/y342:** el contraste neto ya es comparable (992 +70,51, original +66,56). La 1037 traslada parte de la subida (diana +2,90→+42,04), pero deja +37,79 en el sitio viejo (original +1,38) y eleva el rebote de 20,49 a 28,75 (original 13,63). Aquí tiene sentido sustituir la transición completa entre caras, sin subir el contraste ni sumar otra rampa.
- **A1/x1022:** salto entre caras +61,15 en 992 frente a +91,26 en original. La diana queda +17,70 frente a +66,07. No copiar el salto del original con los extremos fijos: primero identificar el cuero más oscuro contiguo, sin dar luz al lomo.
- **C4/y187 y D3/y289:** el borde viejo pierde fuerza, pero casi no se recupera en la nueva posición (diana 1,46 y 2,83 frente a 43,30 y 43,95). Sus contrastes netos son también bajos (51,79 y 32,57 frente a 68,99 y 89,06). Antes de redibujar el giro, separar el cambio de posición de la falta de contraste de la cara oscura, sin reabrir el contorno.

Reproducir desde scripts/: `python masa_transicion_pos1037.py ORIGINAL RETENIDA PNG_1037 SALIDA.csv`. No se pintó una nueva versión. 992 retenida, 30/100.

## 20 dic., 13:30 Madrid · A4: sustituir un perfil completo, no sumar una rampa

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/seccion_completa_a4_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seccion_completa_a4_pos1037.py). Ensayo matemático de seis secciones de luminancia, sin generar una imagen. Se fijan x1106 y x1126 en la 992, con sus pendientes entrantes/salientes. Forzar monotonía de extremo a extremo falla en las seis filas: las caras inmediatas no tienen esas pendientes. La alternativa deja franjas de empalme de 3 px y exige monotonía solo en el núcleo; no copia valores del original.

- **y342, σ 1,4:** masa en el borde viejo 37,79 (1037) → 0,79 (perfil de prueba); en la diana 42,04 → 60,30 (original 64,92). El pico queda en x1119,5, con extremos intocados.
- **y339–346:** en las cinco filas medidas el pico coincide a ambas escalas y cae el rebote. En **y337** las ventanas se acercan y la diana cambia de posición: sirve como zona de transición, no como prueba de limpieza del borde.
- **y333–335 y y348–350:** sin anclas de sustitución. Antes de rasterizar, verificar el empalme longitudinal ahí y evitar que el perfil vuelva de golpe al borde anterior. No suavizar fuera de la franja.

Control sintético: desplaza el máximo 6 px sin cambiar los exteriores y rechaza una diana que invade el empalme. Reproducir: `python seccion_completa_a4_pos1037.py ORIGINAL RETENIDA PNG_1037 SALIDA.csv`. No es una nueva ejecución de dibujo ni una mejora visual confirmada; 992 retenida, 30/100.
