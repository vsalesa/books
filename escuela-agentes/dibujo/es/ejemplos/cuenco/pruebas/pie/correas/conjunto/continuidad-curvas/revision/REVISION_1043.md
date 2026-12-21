# 1043 · 21 dic., 20:00 Madrid · Diez bandas de luz 1043 · 41 cotejos desde la lámina 1002 (90 desde la 953).

No adoptada. A5 y D4 recuperan parte del relieve local; A3 deja una raya clara y B3 sigue leyendo como una marca aislada. 992 retenida, máster intacto, archivado 36/100.

Una ejecución sobre 1042: 955 píxeles en diez soportes y doce controles íntegros. Se cotejaron los diez recortes y el pie entero con el original, 992 retenida y superposición al 50 %. El rojo marca cambios contra 1042.

[Comparativa a pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1043_PIE.jpg) · [Diez recortes numerados](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1043_RECORTES.jpg) · [Mapa previo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MAPA_BANDAS_1043.jpg) · [Plan anterior](REVISION_1042.md#plan-1043--diez-correcciones-para-una-sola-ejecución)

- (corrección) A5: la transición se lee mejor, aún tenue.
- (corrección) B3: el valle aparece, pero se lee como marca aislada.
- (corrección) C2: mejora el relieve antes del nudo; el cordón no se movió.
- (corrección) D4: canto alto más legible; apoyo conservado.
- (corrección) A1i: recupera una sombra leve; no resuelve el perfil.
- (corrección) C1l: la luz sigue débil al enlazar.
- (corrección) D3l: se lee algo mejor el retorno claro.
- (corrección) A3l: queda una raya clara encima de la cara.
- (corrección) B2l: cambio leve, sin mover la diagonal.
- (corrección) D5p: baja el contraste local, el borrón sigue.

Siguiente: conservar solo la evidencia local. No repetir las mismas bandas: en A3 hay que distinguir la cara continua de una raya aislada, y en B3 identificar el empalme longitudinal del valle. No iniciar hilos ni tocar el máster.

[Script y entradas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/../scripts/lote_conjunto_1043.py) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/../datos/controles_1043.csv). Desde scripts: `OPENBLAS_NUM_THREADS=1 python lote_conjunto_1043.py ORIGINAL.png 992.png 1042.png SALIDA`.

## Por qué las dos marcas mejoraron la métrica pero no el dibujo

[Diagnóstico longitudinal reproducible](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_longitudinal_pos1043.py). Desde scripts: `python continuidad_longitudinal_pos1043.py ORIGINAL.png 1042.png 1043.png SALIDA.csv`. 57 normales en la rejilla común y tres escalas. Dos CSV idénticos. Compara los dos flancos y el núcleo, más allá del recorte de cada corrección.

- **A3:** a σ1,15, el contraste entre flancos mejora 4,63→10,08 (original: 27,60), pero el núcleo pasa de −0,22 a **+3,87** respecto a ellos, cuando en el original está en **−11,00**. El signo falso se repite a las tres escalas. La luz debía abrirse en la cara del cuero al otro lado del valle, no encima del valle. La entrada tampoco enlaza: −3,56 entre flancos frente a +31,60 en el original. No repetir otra cresta o retocar solo el extremo; primero delimitar por separado la cara y el valle, y verificar esos anclajes.
- **B3:** el núcleo local se acerca al valle de referencia (−17,23→−21,99 frente a −22,77), pero la pendiente entre flancos sigue invertida (+22,28 frente a −48,85) y la salida acaba más oscura respecto a sus flancos (−26,03 frente a −10,20). Las tres escalas dan el mismo sentido. La causa no está demostrada por el número: el flanco inferior puede cruzar la piel en la candidata. Trazar ambos límites del pliegue dentro del cuero antes de volver a darle profundidad; no ensanchar B ni oscurecer toda la salida.

Mantener L5c (0,59 nominal) y F1b (1,10) como controles distintos de luz y continuidad, sin doble penalización. Una mejora de pendiente no basta si invierte el relieve. Sin otra versión, sin nota nueva ni cambio de archivo.

### Anclas del valle antes de corregir A3 y B3

[Lámina con las dos pendientes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_MATERIAL_POS1043.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_material_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclajes_material_pos1043.py). Desde scripts: `python anclajes_material_pos1043.py ORIGINAL.png 992.png 1043.png SALIDA.csv LAMINA.jpg`. Amarillo: caída; rojo: subida. Solo se marca un pico interior a la ventana que supera 4 unidades de pendiente a σ1,15. Esta criba no define por sí sola el material. CSV y lámina idénticos al repetir el diagnóstico.

- **A3:** hay dos pendientes separadas solo 4 px de mediana en el original (8/10 estaciones con pareja), frente a 9 px en 1043 (5/10) a σ1,15. En 992 aparece la caída pero no una subida fiable a esta escala. La raya de 1043 generó una subida demasiado adentro en lugar de cerrar el valle junto al borde existente. El objetivo siguiente es un retorno a 3–5 px de la caída homóloga (intervalo de medianas por escala en el original), no otro brillo en la cara profunda; verificar que no invade la piel.
- **B3:** el original ofrece una caída antes de la subida en 8/10 estaciones y ambas se mantienen como trayectorias separadas. La 992 conserva la subida nítida, con mediana 19,93 frente a 10,64 en el original, pero sin caída fiable en esas diez estaciones. La 1043 solo añade tres caídas y no reduce la subida. El paso siguiente es seguir la caída dentro del cuero y comprobar el flanco contiguo sin medir el borde de la piel como parte del valle. No calcular anchura ni oscurecer el extremo a partir de esas tres estaciones.

F1b (1,10 nominal) y L5c (0,59 nominal), sin doble penalización. El diagnóstico no es una corrección aplicada. 1043 no adoptada, 992 retenida, archivado 36/100.

### B3: el valle pierde continuidad antes de llegar al canto

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAYECTORIA_B3_POS1043.jpg) · [Datos](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/trayectoria_b3_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/trayectoria_b3_pos1043.py). Desde scripts: `python trayectoria_b3_pos1043.py ORIGINAL.png 992.png 1043.png SALIDA.csv LAMINA.jpg`. Son 23 columnas por imagen a tres escalas. Cian: transición inferior de luz; amarillo: caída al menos 4 y como máximo 10 px por encima. Ambas salidas se reprodujeron byte a byte.

- **Entrada (x1130–1140):** a σ1,15 hay 11/11 caídas en el original, 0/11 en 992 y 6/11 en 1043. Las seis de 1043 desaparecen a σ1,65; en el original permanecen 11/11. La marca nueva no recupera el relieve a ambas escalas.
- **Salida (x1141–1152):** a σ1,15 la caída de referencia sigue bajando, pero en ambas copias la señal ya existente aparece en solo 6/12 columnas, prácticamente horizontal. No unir la marca de 1043 a esa señal por simple prolongación.
- **Siguiente corrección:** reconstruir una trayectoria descendente a partir de 992, con la caída dentro del cuero y el borde de la copia como límite de intervención. El cian del original salta entre señales de transición en la salida: no es una silueta homologada ni un objetivo de anchura. Exigir continuidad también a σ1,65 y verificar el perfil superpuesto sin mover el borde.

F1b (1,10 nominal) y L5c (0,59 nominal), sin doble penalización. Sin dibujo ni puntuación nueva; 1043 sigue sin adoptarse y 992 queda retenida. Archivado: 36/100.

### A4: separar el borde exterior y el relieve del cuero

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DOBLE_BORDE_A4_POS1043.jpg) · [Datos](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/doble_borde_a4_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/doble_borde_a4_pos1043.py). Desde scripts: `python doble_borde_a4_pos1043.py ORIGINAL.png 992.png 1043.png SALIDA.csv LAMINA.jpg`. Cian: picos comparables separados 3–7 px. Dorado: máximo si no forma una pareja. La criba localiza transiciones de luz, no demuestra por sí sola a qué material pertenecen. Ambas salidas se reprodujeron byte a byte.

- **y336–338, σ1,15:** el exterior del original continúa en x1119,5 mientras su relieve interior pasa por x1114,5–1115,5. En 1043 el par detectable en estas filas es x1109,5–1110,5 y x1114,5–1115,5: parece un borde doble, pero le falta la continuación exterior. En y339 la pareja de 1043 sí alcanza x1119,5. No tomar el pico más fuerte como contorno: en y337 eso situaría el exterior en el relieve interior.
- **y346–348:** aparece una segunda bifurcación cerca de la unión inferior, también visible en el original; se mantiene fuera de esta intervención. No borrar todos los picos secundarios.
- **Siguiente corrección:** reconstruir una salida continua hacia x1119–1120 antes de y339, partiendo del borde limpio de 992, sin arrastrar piel y sin unir los dos desdoblamientos. Comprobar la trayectoria exterior en la superposición y la lectura del cuero a escala final. F1b (1,10 nominal) y P3c (0,50 nominal), sin doble penalización.

Diagnóstico, no otra prueba: 1043 no adoptada, 992 retenida, archivado 36/100.

### D5: acotar el borrón al tramo donde coinciden los dos apoyos

[Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/presupuesto_piel_d5_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/presupuesto_piel_d5_pos1043.py). Desde scripts: `python presupuesto_piel_d5_pos1043.py ORIGINAL.png 992.png 1043.png SALIDA.csv`. Compara la piel x1260–1263 respecto a la piel vecina x1252–1255 y, por separado, respecto al inicio de sombra x1264–1267. La región protegida x1264–1272/y255–286 es idéntica en ambas copias. CSV reproducido byte a byte.

- En y268, a σ1,4, faltan **12,7** unidades de luminancia respecto a la piel y **13,2** respecto al comienzo de sombra. En y272–274 ambas referencias sitúan la diferencia en **5,6–6,9**. Coinciden también a σ0,8 con diferencias menores de 1 unidad entre apoyos en esas filas. Son objetivos de contraste, no amplitudes de pincel.
- En y263–266 las referencias discrepan por **11,5–32,5** unidades a σ1,4. No extender el retoque hacia arriba para alcanzar la sombra del original: la geometría no es equivalente allí. R−B no separa el fallo con la misma claridad; en y268 la diferencia relativa es +0,57 en el original y +1,78 en 1043.
- **Siguiente corrección:** reconstruir la transición de piel dentro de x1260–1263 (1043 solo llegaba a x1261), centrada en y268–274 y anclada arriba y abajo; preservar x≤1251, x≥1264 y el cordón. No añadir una raya, no copiar el color de la referencia ni uniformar todo el plano. Verificar los dos contrastes y la lectura del borrón al tamaño final. L5c (0,59 nominal), sin doble penalización.

Sin dibujo ni nota nueva; 1043 no adoptada, 992 retenida, archivado 36/100.

## Preparación de la próxima tanda

[Mapa previo: original y 992, pie y recortes a igual escala](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MAPA_PREVIO_POS1043.jpg) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/mapa_previo_pos1043.py). Desde scripts: `python mapa_previo_pos1043.py ORIGINAL.png 992.png LAMINA.jpg`. Rojo delimita la observación, no es una máscara de edición ni un cambio aplicado.

**11 propuestas con soporte localizado.** Antes de ejecutar, comprobar que las máscaras no se solapan y que respetan las zonas protegidas. Cotejo del pie entero y repaso del mapa A1–D5:

| ID | Decisión previa |
|---|---|
| A1 | En espera: no hay salida homóloga para sustituir el borde doble sin otra muesca. |
| A2 | (corrección) Reconstruir la caída interior x1122–1128 sin mover el cruce. |
| A3 | (corrección) Reconstruir el retorno a 3–5 px de la caída homóloga; conservar la caída y la piel. |
| A4 | (corrección) Recuperar continuidad del exterior antes de y339; la bifurcación inferior queda fuera. |
| A5 | En espera: no repetir el acento de 1043 ni mover la diagonal de apoyo. |
| B1 | En espera: localizar una salida independiente; no contar el pliegue B3 otra vez. |
| B2 | En espera: dos bordes homólogos aún no probados; no ensanchar. |
| B3 | (corrección) Reconstruir la caída continua dentro del cuero con la silueta inferior fija. |
| B4 | (corrección) Reconstruir subida y caída bajo B, sin repetir un oscurecimiento aislado. |
| C1 | (corrección) Reconstruir la luz interior x1196–1206 sin mover el borde inferior. |
| C2 | En espera: no repetir el acento antes del nudo; proteger ambas ramas del cordón. |
| C3 | (corrección) Encajar la caída del pliegue en y218–220, no la marca prematura de 1043. |
| C4 | (corrección) Reconectar el retorno claro y208–212 hacia dentro; inmovilizar silueta y cordón. |
| D1 | En espera: el realce se solapa con la sombra protegida de D5. |
| D2 | (corrección) Curvar solo el exterior y259–288; entrada amortiguada y empalme fijo y289–292. |
| D3 | En espera: no repetir el retorno claro de 1043; separar hombro y canto. |
| D4 | (corrección) Recuperar relieve interior y342–346 sin mover el apoyo ni añadir otro canto. |
| D5 | (corrección) Reconstruir la transición de piel x1260–1263/y268–274; sombra y cordón quedan fuera. |

Siguiente: preparar el lote 1044 desde 992. Ajustar A4 y D2 solo como geometría exterior; los otros nueve soportes solo como relieve interior. Comprobar la geometría y los valores por separado, sin ajustar ambos sobre una misma zona. Preservar diagonal, trama e hilos sin cambios. Con diez soportes compatibles, actualizar el mapa antes de una sola ejecución conjunta. Comparar por ID, pie entero y superposición al 50 %; las mejoras numéricas no autorizan la adopción. 992 retenida, máster intacto, archivado 36/100.

### C4 y D2: corregir movimientos distintos, no la anchura

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_C4_D2_POS1043.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_c4_d2_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_c4_d2_pos1043.py). Desde scripts: `python continuidad_c4_d2_pos1043.py ORIGINAL.png 992.png 1043.png SALIDA.csv LAMINA.jpg`. Ambas salidas se reprodujeron byte a byte; los picos se cotejaron con el recorte, no se midió anchura.

- **C4** (F1b 1,10 y L5c 0,59 nominales): y200–205 ya coincide a ±1 px; conservar esa entrada. En y208–212 el retorno claro de ambas copias queda 3–4 px hacia el exterior a σ1,15; el desplazamiento mediano sigue en 3–4 px en las otras dos escalas que dan evidencia. Enlazar la luz interior, no repetir la banda en y200–207. Mantener el contorno externo y proteger x1254–1255 desde y211 y el cordón; comprobar que no aparece otra cresta.
- **D2** (F1b 1,10 nominal): exterior de 992 queda 3 px adentro de mediana en y259–275 a las tres escalas, y 2–3 px en y276–288. En y289–292 coinciden de mediana. En y251–258 aparecen señales competidoras y cambia la magnitud a otra escala: no mover esa entrada. Preparar una sola transición con entrada progresiva, salida fija y soporte solo exterior; comprobar tangentes en la superposición.

Se suman dos propuestas al mapa; no se ejecutó otra prueba ni se cambió la puntuación.

### C1, C3 y D4: tres relieves que no deben desplazar bordes

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SEPARAR_RELIEVE_POS1043.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_relieve_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_relieve_pos1043.py). Desde scripts: `python separar_relieve_pos1043.py ORIGINAL.png 992.png 1043.png SALIDA.csv LAMINA.jpg`. Ambas salidas se reprodujeron byte a byte; los picos se cotejaron con recortes del mismo tamaño.

- **C1** (L5c 0,59 y F1b 1,10 nominales): en x1196–1206 el retorno interior aparece en 11/11 columnas del original a σ1,15, ninguna en las dos copias. La candidata conserva los once bordes exteriores y añade solo dos picos interiores a la escala fina. Reconstruir un retorno continuo a 6–10 px por encima del propio borde retenido, no volver a acentuar la banda aislada. El borde de piel queda fijo.
- **C3** (F1b 1,10 y P3c 0,50 nominales): en estas cuatro columnas, 1043 deja cuatro caídas prematuras cerca de y215 incluso a σ1,65, ninguna en el original a esa escala. En el original el pliegue útil cae cerca de y219 en 4/4 columnas. Usar 992 y limitar el cambio al flanco del cuero en x1248–1251/y218–220, no al cruce del cordón ni al retorno C4 de arriba.
- **D4** (L5c 0,59 y P5a 0,40 nominales): en x1239–1248, la caída interior está en y343,5 de mediana en el original y y345,5 en las dos copias a σ1,15. A σ1,65 sigue en 10/10 columnas del original, ninguna en las copias. Recuperar un hombro continuo alrededor de y343; conservar el apoyo ya visible de y347 en adelante. Esta zona es distinta del canto alto corregido en 1043.

Sin dibujo ni nota nueva. Nueve propuestas localizadas; faltan más antes de una sola ejecución.

### A2 y B4: completar el mapa antes de ejecutar

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SEPARAR_ANCLAJE_B4_POS1043.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_anclaje_b4_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_anclaje_b4_pos1043.py). Desde scripts: `python separar_anclaje_b4_pos1043.py ORIGINAL.png 992.png 1043.png SALIDA.csv LAMINA.jpg`. Ambas salidas reproducidas byte a byte; los picos se cotejaron con el recorte a la misma escala.

- **A2** (F1b 1,10 y P3c 0,50 nominales): en x1122–1128 el original sostiene la caída interior en 7/7 columnas a tres escalas. A σ1,15 queda en 1/7 en ambas copias. Recuperar la caída cerca de y308–309 en el cuero sin mover el borde inferior de 992. El corredor termina en x1128 y no cuenta el pliegue B3, que empieza en x1130.
- **B4** (L5c 0,59 y P5a 0,40 nominales): en x1207–1215 el original sostiene la subida y la caída (9/9 cada una a σ1,15 y σ1,65). Ambas copias conservan solo 2/9 subidas en la ventana y ninguna caída. Reconstruir ambas pendientes en una sola intervención, centrada entre y346 y y354, sin mover el apoyo desde y356. No repetir el ajuste de un solo flanco.

Son once propuestas, no once cambios aplicados. Falta validar cada máscara contra los controles y luego cotejar una sola salida. Sin dibujo ni nota nueva; archivado 36/100.
