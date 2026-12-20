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

## 20 dic., 14:00 Madrid · Extensión de perfiles anclados: A1, C4 y D3

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/extender_perfil_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/extender_perfil_pos1037.py). Mismo núcleo y empalmes que A4, parametrizados por eje, signo y límites. Comprobadas 15 secciones a dos escalas; no se ha creado una imagen. La repetición de A4 con el núcleo compartido reproduce íntegramente su CSV anterior.

- **A1**: mejora la posición numérica en 10/12 medidas frente a 1037. En x1022 la 1037 dejaba el pico en y302,5; el perfil lo sitúa en y298,5 a ambas escalas. La masa de la diana a σ 1,4 sube de 17,70 a 45,04, todavía por debajo de 66,07. Proteger lomo y densidad del cuero; no subir luz para igualar esa masa.
- **C4**: mejora la posición en 12/12 medidas y no se cambia x≥1267. En y187, σ 1,4, vieja 43,37→13,27 y diana 1,46→24,46 (original 43,30). Hay margen para corregir el giro interior sin mover el contorno, no para prometer contraste igual.
- **D3**: mejora la posición en 4/6 medidas. En y289 el pico pasa de x1272,5 a x1276,5 a σ 1,4; la masa diana queda 14,27 frente a 43,95. No compensar con una raya oscura; no extender hacia y285 ni invadir D5.

Resultados dependientes de anclas y ventanas, no de ensayos visuales independientes. Pendiente comprobar empalmes entre secciones y superficies receptoras. Ejecutar desde scripts/: `python extender_perfil_pos1037.py ORIGINAL RETENIDA PNG_1037 SALIDA.csv`. 992 retenida, 30/100.

## 20 dic., 14:30 Madrid · Los perfiles no caben con un desvanecido corto

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/margen_empalme_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/margen_empalme_pos1037.py). Prueba numérica de los extremos longitudinales: p95 del cambio de la sección y p90 de la pendiente longitudinal del original en la franja vecina. Con ese p90 como límite de diseño (no como umbral perceptual), calculamos una cota por cambio/pendiente y una longitud orientativa para un desvanecido cosenoidal de amplitud fija. No se rasterizó nada.

- **A4:** solo 4 px por extremo; hacen falta al menos 10 al inicio y 7 al final bajo ese límite (15 y 11 con coseno). No prolongar la rampa anterior ni recortar en y350: salen escalones.
- **A1:** caben 10 px de entrada para unos 8 con coseno; en la salida hacen falta 16 y solo se han comprobado 12. Proteger la zona situada más allá.
- **C4:** hay 4 y 2 px con las anclas actuales; se estiman 6 en ambos extremos con coseno. Mantener el contorno externo fijo; no tirar toda la curva hacia el fondo.
- **D3:** hay 1 y 3 px y el mínimo indicado es 5 y 7; la parte baja no debe pintar por tramos sueltos. D5 y el resto de D se mantienen protegidos.

Solo uno de los ocho extremos pasa el criterio cosenoidal. No usar estos cuatro perfiles como parches. Siguiente: trazar una frontera material continua de ancla a ancla (para A4 primero) y reconstruir las dos caras juntas; si el corredor real no da más espacio, reducir la intervención local en vez de forzar una unión. Reproducir: `python margen_empalme_pos1037.py ORIGINAL RETENIDA PNG_1037 SALIDA.csv`. 992 retenida, 30/100.

## 20 dic., 15:00 Madrid · A4: localizar la frontera antes del empalme

[Perfiles sobre las tres láminas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/frontera_a4_pos1037.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/frontera_a4_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seguir_frontera_a4_pos1037.py). Seguimiento de pendiente positiva a lo largo de 34 filas, con dos escalas y coste por saltos. Turquesa significa respaldado en ambas escalas dentro de la ventana; naranja, no confirmado. Es una guía tonal, no la máscara ni una medición de anchura.

- **y339–346:** tramo central confirmado, x1118,5–1120,5 en original frente a x1111,5–1114,5 en la 992. La 1037 apenas mueve la trayectoria; confirma que el halo no sustituyó el borde.
- **y350–353:** los dos trazados ya quedan a 1 px en x1116,5 y x1115,5. Es un tramo que se debe preservar; no extender el desplazamiento del centro hasta la suela.
- **y334–338 y y347–348:** no continúan con respaldo de las dos escalas. El trayecto solo regularizado no es ancla; por encima de y334 no se ha demostrado homología entre el relieve del original y el borde de la 992. Antes de pintar, resolver a qué cara pertenecen las señales en esas uniones.

No hay apoyo aún para una máscara que empalme ambos extremos; no usar la línea naranja para rellenarla. Reproducir: `python seguir_frontera_a4_pos1037.py ORIGINAL RETENIDA PNG_1037 BASE_DE_SALIDA`. Sin nuevo dibujo; 992 retenida, 30/100.

## 20 dic., 15:30 Madrid · D5: la piel oscura y la sombra real no son lo mismo

[Lámina con franjas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/separar_piel_sombra_d5_pos1037.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_piel_sombra_d5_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_piel_sombra_d5_pos1037.py). Medianas relativas a la piel vecina x1249–1254, no igualación directa de valores absolutos. Separación de piel interior x1255–1259, piel próxima x1260–1263 y franja protegida x1264–1272. Los píxeles protegidos de y255–286 son idénticos en 992, 1036 y 1037.

- **y254–262:** la caída original invade la franja x1260–1263 (p. ej., −35,11 respecto a piel vecina en y258). No aclarar ese tramo como si fuera el borrón completo. El retoque 1036 en y258 sube la piel interior de −8,00 a +8,86, pero deja la franja próxima en −21,58: queda un brillo aislado.
- **y266–270:** aparece un corredor útil de piel por el lado interior. En y268, x1260–1263 está −26,47 respecto a su piel vecina en 992, frente a +5,88 en el original; la caída original nítida ya se sitúa en x1269,5, dentro de la franja protegida. En y270 esa piel próxima sigue −17,97 en 992 frente a −0,76 en el original.
- **y272–276:** el déficit interior se reduce y la sombra continúa desplazada hacia el cuero. No convertir la diferencia anterior en una raya vertical uniforme.

Siguiente D5: reducir solo la depresión amplia de piel de y266–270 usando el plano vecino; empalmar en diagonal y dejar sin tocar x≥1264, el cordón y el núcleo de contacto. Queda por verificar el empalme; no es una corrección aplicada. Reproducir: `python separar_piel_sombra_d5_pos1037.py ORIGINAL RETENIDA PNG_1036 PNG_1037 BASE_DE_SALIDA`. Sin nuevo dibujo; 992 retenida, 30/100.

### B4: el relieve no gira como un par continuo

21 secciones, medianas de tres columnas y dos escalas. En x1207, 1037 coloca la caída en y354,5 a ambas escalas, como el original, pero con menor contraste. En x1211 la subida sigue 3–4 px alta y la caída 6 px alta en ambas escalas. En x1215 el original conserva una caída en y351,5; 1037 no muestra caída (el mejor candidato incluso tiene pendiente positiva). No se resuelve realzando una cresta ni acercando el descenso a la suela.

Siguiente B4: reconstruir subida y caída como perfil emparejado entre x1207–1215 y verificar su continuidad hacia x1217; medir por separado la caída profunda. La distancia entre picos es tonal, no el ancho de la correa. Sin nuevo dibujo; 992 retenida, 30/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/hombro_b4_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/hombro_b4_pos1037.py).

### C3: el retorno claro se pierde después de y213

Nueve secciones medidas a dos escalas y cotejadas con el recorte registrado. En y213, 1036 recupera un par claro-oscuro, pero 2 px a la izquierda del original a ambas escalas. En y215 ninguna prueba conserva una subida positiva dentro de la ventana x1244,5–1248,5; el original sí, en x1248,5 y con una caída en x1252,5. En y217 vuelve un par en las pruebas, pero también desplazado a la izquierda. La mejora puntual de 1036 no justifica reutilizar su parche completo.

Siguiente C3: formar el retorno y su caída como un relieve continuo de y211 a y217, manteniéndolo en x<1254. Comprobar el empalme y no tocar el canto exterior contiguo. Sin nuevo dibujo; 992 retenida, 30/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/relieve_c3_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/relieve_c3_pos1037.py).
