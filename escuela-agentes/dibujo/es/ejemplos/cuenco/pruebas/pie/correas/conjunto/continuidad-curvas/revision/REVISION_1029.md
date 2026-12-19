# 1029 · Diez ajustes de curva

**19 dic., 15:00 Madrid · Diez curvas 1029 · 27 cotejos desde la 1002 mostrada a las 19:45 (76 desde la lámina 953).**

D4 pierde parte del doble borde y A3 gana continuidad; A1 deja una segunda curva encima del borde anterior y A4 conserva el corte. No se adopta: 992 retenida, máster intacto.

Diez correcciones juntas desde 992, con dos perfiles reconstruidos y ocho ajustes locales. 2.879 píxeles cambiados; 30/30 sondas de intervención se acercan a la referencia, sin demostrar mejora global. Las huellas significativas son disjuntas; la sombra de D5, el borde exterior de D1 y la suela baja de D4 permanecen intactos. Archivado: 22/100.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1029_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1029_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1029_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/curvas_1029.csv) · [Control A1/D4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_curvas_1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_curvas_1029.py) · [A1–D5](TANDA_TRAS_1028.md)

- **A1 (corrección):** Aparece una curva nueva pero sigue visible el borde antiguo.
- **A3 (corrección):** Canto interior más continuo; falta separación de planos.
- **A4 (corrección):** La cara gana tono; el corte externo sigue ahí.
- **B2 (corrección):** La salida se distingue algo más; falta relieve.
- **B3 (corrección):** Atenuada la pequeña sombra falsa, conservada la inferior.
- **C1 (corrección):** Se percibe la salida del cruce sin tocar la parte alta.
- **C3 (corrección):** El doblez aparece junto al nudo, sin mover el cordón.
- **D1 (corrección):** La cara interior gana contraste; contorno exterior intacto.
- **D3 (corrección):** Salida de sombra más visible, aún débil.
- **D4 (corrección):** Menor predominio del borde tardío; apoyo local más continuo.

Control fuera de las sondas: en x1262 el primer ascenso de D4 pasa de y330,5/+3,93 a y329,5/+9,53 (original y328,5/+20,44); la pendiente tardía baja de +19,07 a +9,05. En A1/x1022 el ascenso fuerte sigue en y302,5 (original y298,5): suavizarlo de +42,77 a +26,36 no desplaza el borde. Para otra tanda, separar y recolocar de verdad la frontera de materiales antes de volver a pintar A1/A4.

## A1 y A4: el borde nuevo aún no domina · 19 dic., 15:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/auditar_bordes_pos1029.py)

Medí por separado la pendiente del corredor objetivo y la del borde antiguo: siete estaciones y tres suavizados por zona. En el original gana el corredor objetivo en 21/21 lecturas de A1 y en 21/21 de A4. En 992 y en 1029 gana siempre el corredor antiguo, aunque la separación disminuye.

- **A1, x1022:** el ascenso nuevo aparece en el lugar correcto, y298,5 (+11,84), pero el antiguo de y302,5 sigue siendo más fuerte (+26,36). El original da +20,61/+5,87 en esas ventanas.
- **A4, y342:** 1029 alcanza +11,38 a x1120,5, cerca del original en x1119,5, pero el ascenso de x1113,5 aún domina (+24,19). El original da +32,06 en la ventana objetivo y +0,25 en la antigua.

Para evaluar el próximo método, exigir que gane el corredor objetivo en la mayoría de las estaciones a las tres escalas, que desaparezca el borde doble en el pie completo y que las uniones exteriores queden intactas. Medir ambas pendientes, no solo el ascenso que mejora. Esto descarta repetir la transferencia de 1029: antes hay que reconstruir la frontera entre materiales como única transición. Sin dibujo nuevo; 992 retenida, máster intacto, archivado 22/100.

## A1/A4: cuánto soporte requiere mover un borde · 19 dic., 16:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/soporte_geometrico_pos1029.csv)

Calculé el soporte de una deformación local, a partir de las 14 posiciones medidas, sin volver a pintar. Para un desplazamiento normal máximo d que cae a cero con una transición cúbica suave a cada lado, el peor cambio de pendiente es 1,5·|d|/r, donde r es la distancia al anclaje fijo. Si exigimos pendiente entre 0,5 y 1,5 para esta prueba, r debe ser al menos 3·|d|. Es un límite del método propuesto, no una tolerancia de la rúbrica.

- **A1:** en x1028, d = +6 px en el mapa inverso; con esa condición el corredor va de y279,5 a y315,5. El soporte anterior de y283,5–308,5 no contiene esos anclajes.
- **A4:** en y339, d = −8 px; el corredor tendría que ir de x1095,5 a x1143,5. Una deformación global dentro de esa franja del recorte arrastraría el pie además del borde, justo lo que hay que evitar.

Descarto ampliar la máscara a ciegas: usar dos planos separados, conservar la piel fuera de la frontera y componer un solo borde en la trayectoria medida. La deformación completa solo sería defendible donde ambos anclajes pertenecen al mismo material. Contrastar el resultado contra las dos ventanas de pendiente publicadas antes de adoptarlo. Sin dibujo ni pruebas nuevas: 992 retenida, máster intacto, archivado 22/100.

## A1/A4: qué material queda expuesto al mover cada borde · 19 dic., 16:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/planos_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/muestrear_planos_pos1029.py)

Muestreé cuatro franjas por sección: a 2–5 y 7–10 píxeles de cada lado del borde (12 píxeles por franja). Son franjas posicionales: la de antes de A1 incluye sombra de oclusión, no solo cuero.

- **A1:** adelantar el borde destapa piel. En x1028 la franja de piel cercana/distante del original mide 196,40/213,59; en 992, 223,81/223,85. Extender la piel desde su propia cara, pero conservar el oscurecimiento local de la sombra. No sustituir el borde doble por una franja clara plana. Antes del límite también hay un cambio importante en el original (85,80/172,92); no confundir ese hueco con la cara de cuero.
- **A4:** retrasar el borde cubre la franja anterior con cuero. Anclar la reconstrucción en y344–345: la franja de cuero próxima y distante prácticamente coincide allí en ambos dibujos (en y345, 116,92/137,84 frente a 116,16/137,91). No usar esa misma pareja arriba: en y339 el lado próximo es 166,99 en el original y 124,37 en la 992. Ajustar la transición hacia el anclaje por estación, sin lavar la piel del lado derecho.

Son dos operaciones opuestas de oclusión, no dos versiones del mismo filtro. Usar material propio de 992 y el original como guía de forma y luz; nada se renderizó. 992 retenida, máster intacto, archivado 22/100.

## B4 y D2: dos cambios distintos lejos de los retoques anteriores · 19 dic., 17:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/apoyos_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_apoyos_pos1029.py)

- **B4 (corrección):** recuperar el avance de la luz de la suela bajo B en x1210–1216. En x1212/y346,5 la referencia sube +25,37 y 992 cae −15,27. En y352,5 la referencia cae −25,14 y 992 sube +13,92. Reordenar ambas transiciones sin repintar x1199–1202; desde x1218 ya aparecen dos ascensos separados.
- **D2 (corrección):** recuperar el valle dentro del cuero en y312–320. En y318 la referencia cae en x1278,5 (−12,37) y recupera en x1284,5 (+17,01); 992 sube en x1282,5 (+13,89) sin ese valle. Limitar a x1275–1287, sin mover el contorno desde x1288 ni tocar D4. No prolongar por debajo de y320, donde cambian las aristas.

Cuatro correcciones medidas contando A1 y A4. No se repitió el dibujo: 992 retenida, máster intacto, archivado 22/100.

## A2 y C4: separar los planos en el cruce y en el giro · 19 dic., 17:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/entradas_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_entradas_pos1029.py)

- **A2 (corrección):** en la entrada de B bajo A falta el resalte de la cara visible, no solo altura. En x1104/y296,5 la referencia sube +21,49 y 992 baja −5,82 (σ=1 px); en x1107/y302,5 sube +17,53 frente a +1,90 En x1131/y296,5 cambia incluso el signo (+10,78 frente a −9,60). Conservar el labio superior de A; recuperar la cara de B localmente, sin trasladar de golpe el cruce. Las tres escalas confirman el contraste en x1104.
- **C4 (corrección):** recuperar el pliegue interior al salir del giro, separado del retoque previo y203–221. En y230 y y233 la referencia cae en x1260,5 con −26,50 y −21,16 (σ=1 px); en 992 la caída principal de esa ventana es débil y desplazada. En y230 debe reaparecer la subida en x1263,5 (+20,06 en la referencia), sin extender el perfil de luz a y233 ni mover el borde exterior (x≥1267).

Seis cambios acotados para la siguiente ejecución: A1, A2, A4, B4, C4 y D2. Sin prueba nueva. 992 retenida, máster intacto, archivado 22/100.

## A5 y C2: contacto con la suela y salida hacia el nudo · 19 dic., 18:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_remates_pos1029.py)

- **A5 (corrección):** reconstruir la cara de la suela inmediatamente después del apoyo ya estudiado, x1130–1142, sin volver a x1117–1123. En x1133 la referencia sube en y370,5 (+12,81) y cae en y382,5 (−23,80); 992 aún cae donde debería subir y corta antes (y377,5, −14,24). El ascenso también falta en x1136 en las tres escalas. Mantener el contacto anclado, no engrosar toda la suela.
- **C2 (corrección):** recuperar el borde inferior de la cara de cuero antes del nudo, x1218–1227, sin repetir el tramo x1191–1210. En x1218/y235,5 la referencia cae −19,38 mientras 992 sube; en x1227/y236,5 coinciden las posiciones, no el contraste (−14,49 frente a −5,42). Modular de desplazamiento a contraste y proteger el nudo desde x1230.

Ocho cambios medidos: A1, A2, A4, A5, B4, C2, C4 y D2. Sin dibujo nuevo. 992 retenida, máster intacto, archivado 22/100.

## B3 y D5: diez correcciones medidas, sin volver a pintar · 19 Dec, 18:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contacto_b3_d5_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_contacto_b3_d5.py) · [Plan de la tanda 1030](PLAN_1030.md)

B3: la cresta del contacto está retrasada y débil, y la caída posterior no se lee. D5: el velo superior oscurece la piel y aplana su salida; no es la sombra real.
