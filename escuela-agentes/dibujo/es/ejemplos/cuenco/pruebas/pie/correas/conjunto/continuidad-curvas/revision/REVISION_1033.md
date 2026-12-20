# 20 dic., 02:30 Madrid · Once caras y uniones 1033 · 31 cotejos desde la 1002 mostrada a las 19:45 (80 desde la lámina 953).

B4 y C3 ganan relieve local. D4 acentúa la banda distal y A1 deja una mancha clara. No se adopta: 992 retenida, máster intacto.

[A1–D5](PLAN_1033.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1033_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1033_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_1033.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_caras_1033.py)

Una ejecución, 2466 píxeles, once huellas disjuntas, 0/42 cierres; archivado 26/100. D4 x1242/y355–360: 992 +14,10; 1033 +52,20; referencia −47,76. C2 y237/x1229–1231: −0,24→+29,53; original +63,61. Las cifras del CSV son sondas locales, no puntos de rúbrica.

- (corrección) A1: el contraste gira, pero aparece una mancha clara.
- (corrección) A2: cambia de signo al entrar; aún blanda.
- (corrección) A4: baja el rebote en x1120; x1118 sigue prácticamente plano.
- (corrección) A5: cambia el contraste a lo largo; la transición aún es difusa.
- (corrección) B3: recupera la cara sombreada.
- (corrección) B4: el relieve continúa más allá de x1218.
- (corrección) C2: mejora el hombro; la cara del nudo todavía no cae a la derecha.
- (corrección) C3: el giro se lee mejor, aún sin el volumen de la referencia.
- (corrección) D1: reaparece el límite interior en la parte alta.
- (corrección) D4: mejora el tramo central, empeora la caída distal.
- (corrección) D5: disminuye el resto lateral; sombra real protegida.

Siguiente: en D4 distinguir el oscurecimiento auténtico distal de la marca rectangular; comprobar también la luz de A1 en un corredor curvo, sin igualar franjas por separado.

## Trayectorias continuas de A1 y D4 · 20 dic., 03:00 Madrid

[Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredores_pos1033.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_corredores_pos1033.py). Una trayectoria por signo, sin saltar más de 2 px entre columnas. Las cifras de abajo usan σ=1 px; el CSV también incluye 0,6 y 1,4. Son cambios de luz, no medidas de anchura.

- **A1 (corrección):** en x1024 el ascenso real está en y288,5 (+16,74); en 1033 salta a y294,5 (+4,10). En x1028 la referencia asciende en y286,5 (+21,44), mientras la 1033 no encuentra allí una subida conectada. La mediana sube de +3,07 a +7,24, pero sigue una curva equivocada. Próxima corrección: guiar una sola cresta por la trayectoria medida, sin imponer dos tiras horizontales.
- **D4 (corrección):** de x1236 a x1244, la caída de referencia pasa de y356,5 a y354,5; mediana −14,64. La 1033 no recupera esa caída (−0,50) y añade una subida de +12,48 en y354,5–356,5. El rebote del original llega más abajo, en y361,5–362,5. Separar ambos cambios de signo y conservar el orden; no prolongar un parche rectangular.

Sin dibujo nuevo. 992 retenida, máster intacto, archivado 26/100.

## Plan 1034 · 20 dic., 03:30 Madrid

[Mapa A1–D5](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/oclusiones_pos1033.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_oclusiones_pos1033.py). Diez cambios para una sola ejecución. Las posiciones son crestas de contraste con σ=1 px, no medidas directas de anchura.

- A1 (corrección): seguir una sola cresta curva entre y283,5–289,5 en vez de dos tiras.
- A2: fuera; proteger la entrada superior ya cotejada.
- A3 (corrección): seguir el borde de oclusión inferior, nuevo tramo y333–352; en y348 pasa de x1059,5 a x1064,5 y de −4,97 a −26,30 en la referencia.
- A4 (corrección): curvar y suavizar la salida posterior, no el rebote de y344–351. En y357, original x1119,5/+11,25, 1033 x1115,5/+30,35.
- A5: fuera; no repetir las mismas franjas de contraste.
- B1 (corrección): prolongar la rampa por x1136–1147 y bajar el contraste excesivo: en x1145, y325,5/+26,30 frente a y329,5/+8,89.
- B2: fuera; la trayectoria de referencia invierte el signo en y312–315; una sola caída no describe la rampa.
- B3: fuera; ya hay ganancia local, sin otra medición.
- B4: fuera; conservar la lectura de la cara, sin repetir.
- C1 (corrección): ajustar salida x1190–1209; x1205 y230,5→y233,5 con ascenso +20,46→+17,24 en el original.
- C2 (corrección): alinear la salida por debajo del nudo, y245–255. En y249 el ascenso real está en x1237,5 y no x1231,5. No rehacer el hombro de y237.
- C3: fuera; conservar ganancia local sin tocarla.
- C4 (corrección): oscurecer el pliegue interior solo en y207–213: en y210, x1262,5/−17,76 frente a x1265,5/−3,07; proteger x≥1267 y el cambio de signo desde y216.
- D1: fuera; no extender sin evidencia el umbral del talón.
- D2 (corrección): curvar el último tramo y311–322 sin mover el ancla superior. En y320 la referencia ya está en x1283,5; 1033 sigue en x1289,5.
- D3 (corrección): recuperar el giro inferior y293–303 sin rehacer la parte alta. En y303, x1276,5/−25,84 frente a x1275,5/−16,03.
- D4 (corrección): reconstruir la caída oblicua y353,5–356,5 y mantener el rebote posterior en y361,5–362,5.
- D5: fuera; no repetir el aclarado lateral; preservar la sombra real.

Validar cada cambio a dos escalas y en superposición; si el contraste mejora en la sonda pero aparece una unión pegada, no adoptar. Aún no dibujado: 992 retenida, máster intacto, archivado 26/100.
