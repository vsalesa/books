# 1042 · 21 dic., 15:30 Madrid · Diez correcciones al perfil y la luz 1042 · 40 cotejos desde la lámina 1002 (89 desde la 953).

No adoptada. Baja el brillo en A1 y A4a, pero A4b conserva la unión transversal y D1 introduce una marca aislada. 992 retenida, maestra intacta; archivo 35/100.

Una sola ejecución de diez cambios (438 píxeles). Pasaron doce controles; el rojo marca solo cambios contra 1041. A4a (piel) y A4b (cuero) tienen soportes de cambio distintos; sus recortes se solapan para mostrar la relación. La comparación completa incluye 992 y el original superpuesto al 50%.

[Comparativa a pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_PIE.jpg) · [Diez recortes numerados](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_RECORTES.jpg)

- **(corrección)** A1: muesca clara más tenue, no eliminada.
- **(corrección)** A3: mejora la caída distal sin mover el borde vecino.
- **(corrección)** A4a: baja el brillo lateral de la piel.
- **(corrección)** A4b: la unión transversal del cuero sigue visible.
- **(corrección)** A5: aparece el hombro superior sin tocar el apoyo.
- **(corrección)** B4: recuperación local de luz antes de la caída.
- **(corrección)** C1: valle más legible, con una marca oscura de entrada.
- **(corrección)** D1: dos pendientes más legibles, pero se ven como marca aislada.
- **(corrección)** D2: retorno más continuo, todavía tenue.
- **(corrección)** D4: cara alta más legible; contacto distal sin cambios.

Siguiente: conservar evidencia local, no la 1042 entera. Aislar la causa del parche D1 y prolongar la transición A4b; no repetir campos ni empezar hilos.

## Diagnóstico posterior: continuidad de la cara

[Lámina al 700 %](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_CARAS_POS1042.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_caras_pos1042.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_caras_pos1042.py). Sin dibujo nuevo. La luma relativa resta el fondo local suavizado (σ 2,25 px); no es anchura física ni un criterio de aceptación por sí solo.

- **A4b (F1b 1,10; L5c 0,59):** en x=1114–1120, el máximo de luma relativa sube de ~0 a 43 entre y=349 y 350, frente a 7→44 en el original. Pero en y=352–353 la 1042 conserva máximos de 36 y 39 frente a 18 y 4. La unión no se arregla bajando un píxel crítico: falta seguir la caída del mismo plano en filas vecinas. Antes de revisar el límite protegido y≥350, separar la cara de cuero de la piel y confirmar ambos anclajes.
- **C1 (F1b 1,10; L5c 0,59):** el error RMS de luma relativa baja de 21,96 a 13,38. En x=1195, y=221–227, incluso el máximo se queda en −1, frente a +29 en el original. El valle mejora, pero el labio claro no continúa al salir del parche. Medir su recorrido, no volver a oscurecer la entrada.
- **D1 (F1b 1,10; L5c 0,59):** el RMS baja de 23,24 a 14,15 en y=250–254, pero en y=255–259 el máximo de luma relativa se queda en 0–6 (original: 38–48, x=1266–1276). Falta continuidad longitudinal de la luz que acompaña al pliegue. Confirmar esa cara en ambos extremos antes de cambiar el campo; no ampliar la mancha ni tocar la sombra D5.

Los pesos son nominales, no descuentos acumulables. Reproducir desde el directorio de scripts con `python continuidad_caras_pos1042.py ORIGINAL.png 992.png 1041.png 1042.png SALIDA`, usando el registro de `lote_planos_1015.py`. Lámina y CSV idénticos en dos ejecuciones diagnósticas. La siguiente tanda solo se dibuja si hay al menos diez correcciones independientes medidas y compatibles tras revisar A1–D5.

## Barrido A1–D5 antes de la próxima tanda

**Dos zonas con evidencia nueva, ninguna pintada.** [Normales separadas de B3 y C2](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/normales_enlace_pos1042.py). Ejecutar desde scripts: `python normales_enlace_pos1042.py ORIGINAL.png 992.png 1042.png SALIDA.csv`. 21 estaciones intercaladas entre los nudos de 1017, tres escalas, dos CSV idénticos. Las pendientes se miden en luma por píxel; no miden anchura.

| ID | Decisión previa |
|---|---|
| A1 | No repetir el ajuste de brillo; muesca residual sin una separación nueva entre piel y cuero. |
| A2 | Mantener el cruce; falta separar cara y borde antes de mover el anclaje. |
| A3 | Conservar la caída local como evidencia; no se ha medido otro tramo homólogo. |
| A4 | Pendiente restaurar la continuidad de A4b; no alterar A4a ni levantar la reserva y≥350 sin dos anclas. |
| A5 | Preservar el apoyo inferior; no cambiar el hombro de nuevo sin otra evidencia. |
| B1 | No reabrir el valle ya tratado sin verificar el enlace de salida. |
| B2 | No tocar la diagonal; no hay dos contornos homólogos nuevos. |
| B3 | **(corrección) Preparar el lado interior del pliegue**, separado de la subida inferior. En x=1132, 1133, 1135, 1136 la mediana de la caída es 22,18 en el original y 2,20 en 1042 a σ1,15; el déficit se confirma en las otras dos escalas. Mantener el borde inferior medido. |
| B4 | Retener solo la evidencia de luz local; no cambiar el contacto inferior. |
| C1 | Identificado el labio claro faltante; preparar anclas de salida, no repetir la entrada oscura. |
| C2 | **(corrección) Preparar el giro antes del nudo**, no mover el cordón. En x=1214, 1215, 1217, 1219, la caída a σ1,15 está a −4,00 px en 1042 frente a 0,00 en el original (medianas); el desfase conserva signo en las otras escalas. La subida posterior no es el giro. |
| C3 | No mover nudo ni cordón: falta un nuevo tramo distinguible en cuero. |
| C4 | Mantener el contorno externo protegido; falta medir una salida nueva del giro interior. |
| D1 | Preparar continuidad de luz con dos anclas; no repetir el parche ni extenderlo a D5. |
| D2 | Mantener el retorno conseguido; falta identificar nueva estación fuera de la banda ensayada. |
| D3 | Conservar el empalme local; no confundirlo con D5. |
| D4 | Preservar el apoyo distal; no reintroducir una segunda suela. |
| D5 | Sombra real protegida; falta continuidad de piel sin repetir el aclarado. |

B3 y C2 corresponden a F1b (1,10) y L5c (0,59) nominales; no se suman penalizaciones. Ninguna de las dos está aprobada para dibujar aún: primero confirmar el recorrido longitudinal y los controles vecinos. No hay diez cambios listos; 1042 sigue como candidata, 992 retenida, archivado 35/100.

## Comprobación: pares de bordes antes de cambiar anchos

[Medición reproducible](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/pares_anchura_pos1042.py): desde scripts, `python pares_anchura_pos1042.py ORIGINAL.png 992.png 1042.png SALIDA.csv`. 36 normales oblicuas, tres escalas, dos CSV idénticos. Cifras en píxeles de la rejilla común; son separaciones entre pendientes opuestas, no anchos confirmados. Cotejo visual ampliado: el límite de cuero, su relieve y la sombra en la piel no son intercambiables.

| Zona | Evidencia y decisión antes de dibujar |
|---|---|
| A3/A4 | y=328–342, excluyendo y=334 (la cresta de referencia salta a una raya interior a σ1,15). Mediana 48,5 en 1042 frente a 55,0–56,0 en el original; a σ1,15 el borde negativo cae 4,5 px más hacia fuera, el positivo 11 px más hacia dentro. No ensanchar simétricamente: delimitar primero cuero y piel en el lado A4, sin tocar la reserva inferior. |
| B2/B3 | x=1152–1168, excluyendo x=1158 (salto de cresta). A σ1,15: 43,25 frente a 44,75; a σ0,65 cambia incluso el signo de la diferencia. No hay evidencia estable para ensanchar B. La caída interior ya medida en B3 es otro rasgo, no el borde inferior. |
| C1 | x=1168–1180, tramo anterior al parche de C1. A σ1,15: 22,5 frente a 25,5, con ambos picos de 1042 unos 1,5 px hacia dentro; el déficit se mantiene en las otras dos escalas. Comprobar si la transición de abajo pertenece al cuero o a la sombra antes de mover ningún borde. En x=1180 no hay déficit a esta escala. |
| D2/D3 | y=286–292: a σ1,15 el pico interior mediano coincide (−10,5); el exterior queda en +7,25 frente a +8,75. La separación mediana baja de 19,5 a 17,75. Buscar continuidad solo en el exterior, sin mover el interior ni D5. En y=276–284 cambia el borde interior dominante: no extrapolar la medida hacia arriba. |

F1b (1,10) para continuidad del perfil y L5c (0,59) como control de confusión tonal, pesos nominales sin sumar penalizaciones. El dato de D2 es candidato a confirmación, no una prueba dibujada ni una corrección ya aprobada. Sin cambio de versión, rúbrica ni archivo.

### Qué bordes resisten un pequeño error de registro

[Contornos medidos, señalados en ambos recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAZAS_PARES_POS1042.jpg) · [Script de sensibilidad](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/estabilidad_pares_pos1042.py). Nueve traslaciones del original (−0,75, 0, +0,75 px por eje), tres escalas. Amarillo: caída de luma. Rojo: subida. La lámina muestra el registro nominal a σ1,15; el CSV del script da también el segundo pico, para detectar cuándo una raya gana al borde. La prueba no cambia el registro ni demuestra por sí sola el ancho físico.

- **A4 exterior (corrección):** en y=336, 338, 340, el borde rojo del original queda más hacia fuera en todas las perturbaciones, por 8–12 px en la rejilla común. El amarillo sobre piel tiene picos que compiten. Preparar solo el corredor externo por encima de y=343; no inferir cuánto ensanchar toda A, ni repetir la junta A4b en y=349–353.
- **B3:** el marcador rojo salta entre cara y sombra hasta 20 px en x=1158. Se descarta usarlo como ancho; el pliegue interior sigue siendo un problema separado.
- **C1:** en x=1172 el rojo salta hasta 9 px y su pico rival alcanza el 95,5 %. No mover el borde inferior sobre la base de esa lectura; localizar primero el canto de cuero separado de la sombra.
- **D2 exterior (corrección):** en y=276, 278, 280, 282, 284, 286 y 288 el rojo queda entre 0,5 y 4 px más hacia fuera en el original; en y=290–292 ya no se separa de forma robusta. Usar esas últimas filas como anclas de salida. No mover el interior, su luz ni el área D5.

A4 exterior y D2 exterior son candidatos geométricos acotados, distintos de los retoques de cara ya ensayados. Aplican F1b (1,10 nominal), con L5c (0,59 nominal) como control para no confundir bordes y luces. No hubo dibujo nuevo.

### Dónde empieza y termina cada corrección exterior

[Inventario de picos por fila](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclajes_exteriores_pos1042.py). Desde scripts: `python anclajes_exteriores_pos1042.py ORIGINAL.png 1042.png SALIDA.csv`. 83 filas a tres escalas; dos CSV iguales (1.171 picos registrados). Este corte horizontal comprueba el enlace longitudinal, no vuelve a estimar el ancho.

- **A4 exterior (corrección):** los mayores desfases claros preceden al abultamiento final: y=324, 330, 334 dan 13, 11 y 10 px a σ1,15. En y=338 la cresta ganadora x=1115,5 coincide, pero en el original hay otra más exterior en x=1119,5 que enlaza con y=343–344, donde ambos contornos coinciden. Conservar ese final y no arrastrar la junta A4b. No fijar el inicio en y=324: ahí la diferencia ya es grande. Antes de preparar el campo, enlazar hacia arriba con el cruce A/B y mantener la oclusión.
- **D2 exterior (corrección):** en y=255 la coincidencia x=1280,5 es falsa como ancla del exterior: en el original el pico x=1286,5, más débil (9,73 frente a 15,81), continúa hasta x=1287,5 en y=259 y x=1291,5 en y=268. En y=284 el exterior sigue 3 px desplazado y en y=290 coincide a x=1294,5. Conservar esa salida; no arrancar en y=276 ni empalmar en el pico interior de y=255. Buscar el inicio en la unión de D con el nudo antes de mover el contorno. El campo geométrico deberá quedar separado de la luz interior D1 y la sombra D5.

Ambos cambios se mantienen pendientes de ancla superior. F1b (1,10 nominal), L5c (0,59 nominal) para distinguir la cresta interior; no hay una puntuación nueva, pintura ni incremento de archivado.

### Entradas y tres apoyos medidos por separado

[Comprobación de apoyos](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_apoyos_pos1042.py): desde scripts, `python continuidad_apoyos_pos1042.py ORIGINAL.png 1042.png SALIDA.csv`. 22 estaciones de referencia, tres escalas, CSV reproducido idéntico. Son pendientes firmadas en la posición del original, no desplazamientos de contorno.

- **A4 exterior / D2 exterior:** la ampliación no confirma un anclaje libre en la entrada. A4 entra bajo el cruce: en y=312 la marca x=1097,5 del original compite con x=1128,5 (9,1 frente a 9,3 a σ1,15); el borde inclinado del cuero bajo el cruce no se identifica por el máximo. En D2, y=232 muestra dos señales iguales (16,1) separadas 7 px, y en y=238 el máximo interior x=1270,5 supera al exterior x=1278,5 (26,2 frente a 19,2). No fijar el inicio en el cordón ni prolongar ninguno de los dos bajo la oclusión.
- **A5 (corrección):** en x=1124–1139, antes del hombro 1042, falta una pareja diagonal de caída y retorno. A σ1,15, medianas 9,88/12,17 en el original frente a 1,07/−3,38 en 1042. El retorno invierte el signo en 6/6 estaciones en las tres escalas. Preparar una sola corrección de la transición, no contar sus dos lados por separado; proteger el contacto inferior.
- **B4 (corrección pendiente de anclas):** al final de B, entre x=1218 y 1230, la subida esperada queda en −2,60 frente a +16,42 a σ1,15. La señal cambia mucho de altura: confirmar si es canto o sombra en el giro antes de unirla. No repetir el claro ensayado en la 1042.
- **D4 (corrección):** en x=1236–1248, aparece en el original un canto positivo y continuo, y=333,5–335,5, con mediana 17,18 a σ1,15; en 1042 queda en 0,15. Es anterior y más alto que el apoyo protegido, no la «segunda suela». Preparar ese canto, sin extrapolarlo al contacto distal ni al campo x≥1250 ya probado.

A5 y D4 se añaden a la preparación por L5c (0,59 nominal), con P5a (0,40 nominal) como control de apoyo. No duplicar penalizaciones ni contar B4 como listo. Sin versión nueva.

### Cuatro correcciones de luz preparadas para una tanda conjunta

[Campos reproducibles](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparacion_bandas_pos1042.py) · [Control numérico](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preparacion_bandas_pos1042.csv). Ejecutar desde scripts: `OPENBLAS_NUM_THREADS=1 python preparacion_bandas_pos1042.py ORIGINAL.png 1042.png SALIDA.csv`. El ajuste usa estaciones pares y dos escalas; el control reserva estaciones impares y tres escalas distintas. Se ajustan pendientes de luz, no se incorporan píxeles de la referencia ni se mueve una silueta. No se generó una imagen.

| ID | Cambio (corrección) | Error RMS previsto a σ1,15 | Reserva intacta por construcción |
|---|---|---:|---|
| A5 | Recuperar caída y retorno de la transición diagonal. | 10,88→7,41 | x≥1142 y filas y≥377; no invade el hombro anterior. |
| B3 | Recuperar la caída interior del pliegue sin ensanchar B. | 13,32→11,10 | Filas y≥322; se cotejará el canto inferior visible aparte. |
| C2 | Recuperar giro del cuero antes del nudo. | 12,36→9,35 | Filas y≥240 y x≥1231; no se mueve el cordón. |
| D4 | Recuperar el canto alto anterior al apoyo. | 13,19→9,32 | Filas y≥340 y x≥1250; contacto distal sin tocar. |

12/12 controles reservados reducen el error previsto, sin solapes ni recortes de canales. Se limita la variación longitudinal en los extremos; aun así debe cotejarse a pie entero si aparece una marca. La respuesta en bandas vecinas llega a 2,01 unidades de pendiente, no equivale a cero. L5c (0,59 nominal) y, para A5/D4, P5a (0,40) como control de apoyo. Son cuatro campos preparados, no cuatro pruebas ni cuatro correcciones adoptadas. Faltan al menos seis cambios compatibles para dibujar.

### Tres enlaces más, sin tocar las zonas reservadas

[Campos reproducibles](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparacion_enlaces_pos1042.py) · [Control numérico](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preparacion_enlaces_pos1042.csv). Desde scripts: `OPENBLAS_NUM_THREADS=1 python preparacion_enlaces_pos1042.py ORIGINAL.png 1042.png SALIDA.csv`. Mismo ajuste por estaciones pares y control por impares, ahora también orientado por filas para D3. Los cuatro campos anteriores reproducen su CSV byte a byte; los tres nuevos no se solapan con ellos ni entre sí.

| ID | Cambio (corrección) | Error previsto a σ1,15 |
|---|---|---:|
| A1i | Recuperar el valle interior x=1005–1023, y≈289–291. No tocar el borde claro y≥295 ni la muesca x≈1037 ya ensayada. | 18,04→11,89 |
| C1l | Continuar el labio claro después de x=1195, no oscurecer otra vez la entrada. Se protege el borde inferior y≥227. | 9,04→8,03 |
| D3l | Recuperar el retorno claro y=301–320, debajo del empalme anterior. Proteger la caída interior y no trasladar el contorno. | 10,57→8,31 |

9/9 controles reservados reducen el error previsto, sin recorte de canales. No contar B1 x=1132–1136 como otro cambio: su caída y=313–314 es el mismo pliegue B3. No incluir D1 aún: en y=255–259 la cresta cae sobre la reserva de sombra D5 y no se ha separado. L5c (0,59 nominal), sin sumar penalizaciones por contorno. Siete campos preparados en total; faltan al menos tres compatibles. Sin render, adopción ni incremento de archivado.

## Plan 1043 · diez correcciones para una sola ejecución

[Lámina numerada antes de pintar](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MAPA_BANDAS_1043.jpg) · [Control de las diez bandas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preparacion_remates_pos1042.csv) · [Campos](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparacion_remates_pos1042.py) · [Código de la lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/mapa_bandas_1043.py). La lámina muestra original y 1042 sin modificar, con el rectángulo exacto de cada soporte. Trabajar a partir de 1042 para la candidata, comparar también con la 992 retenida, no tocar el máster. No variar siluetas ni trama.

| ID | Decisión |
|---|---|
| A1 | 05 (corrección): recuperar el valle interior separado del borde claro. |
| A2 | Fuera: anclaje en el cruce no aislado. |
| A3 | 08 (corrección): recuperar la luz del primer plano interior, por encima de y=346, distinto del extremo trabajado en 1042. |
| A4 | Fuera: no mover las reservas del cruce ni la junta transversal. |
| A5 | 01 (corrección): unir caída y retorno de la transición diagonal. |
| B1 | Fuera: el rasgo medido en x=1132–1136 pertenece al ajuste B3, no se duplica. |
| B2 | 09 (corrección): atenuar la pendiente demasiado dura antes de x=1175; no trasladar la diagonal. |
| B3 | 02 (corrección): recuperar la caída interior, manteniendo el ancho. |
| B4 | Fuera: falta separar el canto de la sombra. |
| C1 | 06 (corrección): prolongar el labio claro, sin rehacer la entrada oscura. |
| C2 | 03 (corrección): recuperar el giro anterior al nudo, sin mover cordón. |
| C3 | Fuera: el brillo candidato puede pertenecer al nudo. |
| C4 | Fuera: faltan anclas para cambiar el final del giro. |
| D1 | Fuera: la cresta inferior coincide en parte con la reserva D5. |
| D2 | Fuera: no mover el borde desde un falso anclaje. |
| D3 | 07 (corrección): recuperar el retorno claro bajo el empalme, no el borde. |
| D4 | 04 (corrección): recuperar el canto alto, respetar el apoyo distal. |
| D5 | 10 (corrección): equilibrar las pendientes en la piel y=263–272 antes del remate ensayado; no aclarar todo el borrón y no tocar x≥1264 ni el cordón. |

Los tres campos nuevos reducen el RMS previsto a σ1,15: A3 16,75→11,98; B2 4,48→3,76; D5 4,03→3,25. Los 30 controles reservados mejoran numéricamente, sin solapes ni recortes de canales. No significa mejora visual. L5c (0,59 nominal); para A5/D4 usar también P5a (0,40) como control de apoyo, no como penalización duplicada. Ejecutar los diez juntos y verificar soportes, vista al 100%, recortes, rojo frente a 1042 y superposición al 50%. Si aparece una mancha, no adoptar la candidata.
