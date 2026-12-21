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
