# 1044 · 22 dic., 01:00 Madrid · Once correcciones de perfil y relieve 1044 · 42 cotejos desde la lámina 1002 (91 desde la 953).

No adoptada. B3 enlaza mejor al salir y D2 suaviza el exterior, pero A4 deja un abultamiento y D5 sigue difuso. 992 retenida, máster intacto, archivado 37/100.

Una sola ejecución desde 992, dos ajustes de perfil y nueve de relieve sin solape: 1.797 píxeles y 14 controles íntegros. Se revisaron los once recortes, el pie entero y la superposición al 50 %. Rojo respecto de 992. Los controles de píxel no bastan para aceptar una forma.

[Comparativa a pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1044_PIE.jpg) · [Once recortes numerados](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1044_RECORTES.jpg) · [Mapa y plan previos](REVISION_1043.md#preparación-de-la-próxima-tanda)

- (corrección) A2: 3/7 caídas interiores frente a 1/7 en 992 a σ1,15; el borde se conservó.
- (corrección) A3: se oscurece el valle sin otra raya clara, pero no recupera todo el relieve.
- (corrección) A4: acerca el borde en el centro, con un abultamiento visible en la salida. Bloquea la adopción.
- (corrección) B3: la caída en la salida sube de 6/12 a 11/12 a σ1,15; la entrada solo 3/11.
- (corrección) B4: el relieve gana contraste local, pero no se recupera la caída inferior fiable.
- (corrección) C1: la luz se hace visible como marca local; no aparece el retorno continuo esperado.
- (corrección) C3: se evita la caída prematura, sin recuperar el pliegue completo.
- (corrección) C4: el retorno claro se desplaza localmente sin mover el contorno; falta continuidad.
- (corrección) D2: el exterior se aproxima en el tramo medio; la salida fija se mantiene.
- (corrección) D4: cambia el hombro, pero no mejora la continuidad a varias escalas.
- (corrección) D5: baja el contraste contra 992, pero el borrón se sigue leyendo y 1043 daba mejor contraste local.

Siguiente: conservar solo la evidencia. Para A4, reconstruir la tangente de salida con anclas continuas, no volver a empujar el centro. Conservar la continuidad parcial B3 sin prolongar una mancha en su entrada. No tocar el máster ni iniciar hilos.

[Script y entradas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_conjunto_1044.py) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/campos_1044.csv) · [Datos y controles](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1044.csv). Desde scripts: `OPENBLAS_NUM_THREADS=1 python lote_conjunto_1044.py ORIGINAL.png 992.png SALIDA`.

## Diagnóstico posterior: dónde se rompe la salida de A4

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TANGENTE_A4_POS1044.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/tangente_a4_pos1044.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/tangente_a4_pos1044.py). Desde scripts: `python tangente_a4_pos1044.py ORIGINAL.png 992.png 1044.png SALIDA.csv LAMINA.jpg`. Dorado: borde medido. Cian: curva matemática, no pintada. Ambas salidas reproducidas byte a byte.

- **A4:** el borde de 1044 retrocede alrededor de y343: −0,43/−0,33/−0,18 px por fila en las tres escalas. En 992 sigue avanzando en ese intervalo. A σ1,15, el error de posición baja de 10,76 a 7,27 px en las alturas impares no ajustadas, pero el giro hace visible el abultamiento. Reducir el error medio no valida la curvatura.
- Con una salida fija en x1114,51 a y345, una curva que no retroceda no puede pasar por el borde de referencia en x1119,94 a y338. Faltan al menos **5,43 px** incluso antes de imponer la tangente. La curva de control no retrocede, pero queda plana y mantiene 6,97 px de error en alturas impares. No usarla como otra variante de dibujo: primero distinguir el borde exterior real de la unión inferior y decidir si pueden enlazarse sin arrastrar piel. Si no se aclara esa unión, dejar A4 fuera de la siguiente ejecución.
- **D2, evidencia local para conservar:** al repetir el [rastreo de exterior](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_c4_d2_pos1043.py) con 1044, la desviación mediana en y259–275 baja de 3 a 1 px a las tres escalas; en y289–292 sigue en 0. No volver a deformar ese tramo para ganar relleno en la próxima tanda. Esto no implica adoptar 1044.

F1b (1,10 nominal), sin doble penalización. Sin otra ejecución ni cambio de puntuación. 992 retenida, archivado 37/100.

### D5: separar la luz de la piel de la sombra del cuero

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/HOMBRO_PIEL_POS1044.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/hombro_piel_pos1044.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/hombro_piel_pos1044.py). Desde scripts: `python hombro_piel_pos1044.py ORIGINAL.png 992.png 1043.png 1044.png SALIDA.csv LAMINA.jpg`. Rojo: caída de entrada; dorado: retorno de luz; naranja: caída en piel; cian: sombra. Ambas salidas se reprodujeron byte a byte. El núcleo protegido de sombra es idéntico en 992, 1043 y 1044.

- **y270–274:** a σ1,15 el retorno del original está en x1257,5 de mediana, 5/5 filas, intensidad 5,4. 1043 sí lo encuentra en x1257,5 y con 5,7, pero introduce una caída previa en 5/5 filas de intensidad 4,7 frente a 2,8 en 4/5 del original. 1044 evita esa caída prematura, pero el retorno queda 3 px hacia la sombra (x1260,5), con intensidad 2,9 y en 4/5 filas; a σ1,65 desaparece. La sombra principal sigue en x1268,5 de mediana: no es el retorno a corregir.
- **Siguiente corrección:** no repetir el aclarado de x1260–1263. Modelar un hombro continuo de piel en y270–274, con subida alrededor de x1257–1258 y caída más leve cerca de x1261–1262. Anclar la piel de entrada para que no aparezca la raya oscura de 1043 y exigir que la subida permanezca a dos escalas. Mantener el cordón y el núcleo x1264+ fuera de la intervención. Es una corrección de L5c (0,59 nominal), no una modificación de la silueta ni una segunda penalización por la misma señal.

Diagnóstico, no una prueba nueva: 1044 no adoptada, 992 retenida, archivado 37/100.

### B3 y C1: la pareja de acentos no pasa el control

[Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/perfiles_acoplados_pos1044.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/perfiles_acoplados_pos1044.py). Desde scripts: `OPENBLAS_NUM_THREADS=1 python perfiles_acoplados_pos1044.py ORIGINAL.png 992.png 1044.png SALIDA.csv`. Ajuste numérico de dos acentos alrededor del borde fijo, con columnas pares en dos escalas de ajuste, impares en tres escalas separadas, y un control nulo. Sin píxeles de la referencia en la copia ni imagen generada. CSV reproducido byte a byte.

- **B3, entrada x1130–1141:** a σ1,15 baja el error en columnas impares de 10,15 a 8,80 frente a 1044 y aparecen 6/6 caídas frente a 3/6. Sin embargo, también aparecen cuatro subidas antes del valle donde el perfil de referencia no tiene ninguna por encima del umbral. El ajuste pide la amplitud positiva máxima permitida. **Descartar** esta pareja: mejor error y más caídas, pero crearía otro borde luminoso. Mantener como evidencia la mejora de salida de 1044 y estudiar el empalme de entrada con una caída sola y límites de signo, sin reabrir el borde fijo.
- **C1, x1196–1206:** con el borde fijo solo se recupera 1/5 parejas a σ1,15 (original 5/5); a σ1,65 ninguna. El error en alturas relativas es peor que en 1044 en las tres escalas no usadas para ajustar. **Descartar** la pareja de acentos. Siguiente hipótesis: reconstruir el plano del cuero y su retorno contra el borde en una banda longitudinal continua, no sumar otra raya o aumentar la amplitud.

F1b (1,10) y L5c (0,59) nominales, sin doble penalización. Ninguno de estos ensayos numéricos cuenta como corrección lista ni como dibujo. 992 retenida, archivado 37/100.
