# Cinco microrecortes, del dedo pequeño al gordo

**Corrección de orientación, 6 dic.** Víctor identificó como dedo pequeño (F5) el recorte rotulado F1 en la prueba de forma y apoyo. No usar esa comparativa, su máscara ni sus coordenadas para pintar el dedo gordo. Antes de reusar los mapas previos, identificar ambos extremos anatómicos en el original y alinearlos con el montaje a la misma escala. Las notas no cambian por corregir el rótulo.


Anclas: línea de la suela, tira y hueco entre dedos. Los recortes se solapan para ver los apoyos, pero cada intervención se limita a su dedo. El orden numérico anatómico va del 1 (gordo) al 5 (pequeño). Estos valores son observaciones de una proyección dibujada, no medidas anatómicas; cuando una marca apenas se ve, no completar lo que no se ve.

| Dedo | Forma y posición | Unión y falange | Uña y grano | Prueba concreta |
|---|---|---|---|---|
| 5 · pequeño | En el original asoma alto y corto por detrás del cuarto; en el estudio se pierde en una zona clara alargada. | Unión corta, sin línea que suba hasta el empeine. La flexión está poco definida por la vista. | Se distingue un borde claro corto en la uña, no rellenarla como un óvalo blanco. | Retraer el extremo y recuperar un pequeño apoyo sin aumentar toda la sombra. |
| 4 | En el original el extremo es más compacto que el tercero y queda retrasado; en el estudio los extremos se parecen demasiado. | Se abre al dorso y se separa por abajo del tercero. Reservar un pliegue corto si se distingue. | Uña pequeña con leve esquina; centro menos brillante que las uñas centrales. | Estrechar el extremo y comprobar que la unión no se convierta en línea dibujada. |
| 3 | Vientre oblicuo y extremo que empieza a adelantarse; menos circular que el casquete actual. | La sombra va al hueco inferior y al cambio de plano, no a oscurecer toda la falange. | Placa visible oblicua, con borde parcial y una franja clara contenida. | Diferenciar de 4 por longitud y de 2 por tamaño y altura. |
| 2 | En la referencia se adelanta y se lee un plano ancho al apoyar; el estudio parece una cúpula casi redonda. | La unión con el gordo tiene una sombra corta bajo el punto de contacto. Dos marcas finas se abren y no son paralelas perfectas. | Uña más ancha que la del 3, con bisel y borde blando. | Aplanar el contacto y colocar una marca asimétrica sin aumentar la sombra del empeine. |
| 1 · gordo | En el original arranca más ancho bajo la tira, gira hacia el vecino y termina en un pequeño plano redondeado. Estudio: demasiado circular y proyectado. | El hueco con 2 es más oscuro abajo y se pierde hacia arriba. Hay marcas curvas muy cortas en la flexión. | Uña desplazada hacia el lado del vecino; forma, no un brillo aislado. | Retraer el apoyo conservando la suela. No repetir el halo claro del primer ensayo. |

**Orden local:** mirar el original completo, ampliar la falange distal y el hueco, comparar anclas, corregir una forma, volver a comparar, y solo luego ajustar la sombra y la uña. Después de cada dedo volver a ver el vecino para detectar regresión. La vista completa se juzga al final junto a los recortes, no en lugar de ellos.

**Resultado de las pruebas, una por dedo:** la deformación es pequeña y verificable (5: 446 píxeles, 4: 608, 3: 648, 2: 733, 1: 932). Las sombras quedan en las puntas y uniones, no en el empeine. La nueva placa se distingue, sobre todo en 3 y 4, pero en los cinco aún es más lisa que la original. El dedo 5 sigue confundido con la piel contigua; 2 necesita un extremo más plano y 1 todavía acusa un reborde que no se debe tapar con sombra. El recorte deja ver una limitación: al distorsionar el casquete viejo se conserva su aspecto de mancha; hará falta reconstruir primero el borde dedo–cuero. No se integra la prueba al máster.

Regenerar desde la base sepia fijada en `3c08de5f1df80d54031f039529b3152bcd3b2790`: `python estudio_cinco_dedos.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`. La regla cambia zona a zona; no se copia un dedo cinco veces.

[Reconstrucción del dedo gordo y su apoyo](PLAN_RECONSTRUCCION_DEDO.md). Probar contacto receptor antes de reutilizar la deformación local. No incorporado.


## Segunda lectura: planos y apoyo

Referencia a la izquierda; el nuevo ensayo se compara con el montaje sepia sin ajustes de contraste. [A/B reproducible](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_PLANOS_DISTALES_COMPARATIVA.jpg) · [código](../../../../../../../../common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/prueba_planos_distales.py).

| Dedo | Diferencia visible en el original respecto al estudio | Acción de esta tanda |
|---|---|---|
| F1 | El extremo gira y tiene un apoyo corto. Su uña es pequeña y desplazada, no el gran casquete claro. | B retrae y añade una uña parcial; el apoyo queda estratificado. No conservar. |
| F2 | El plano en contacto es oblicuo y ancho; en el estudio se parece demasiado a F1. | Acortar el apoyo y separar uña de flexión; el surco con F3 no cambia. |
| F3 | El eje oblicuo y su transición con F2 definen el escalón; en el estudio cae como un óvalo regular. | Congelado como control; rediseñar el eje antes de repintar la uña. |
| F4 | Es más corto y está parcialmente oculto; el estudio le da casi el mismo relieve que a F3. | Congelado; corregir su proyección en el grupo antes de añadir sombra. |
| F5 | Asoma alto por detrás de F4; la uña ocupa poco y no necesita un contorno cerrado. | B ensaya un bisel parcial, pero no recupera el suficiente solape. |

**Resultado:** B no se integra. La pérdida de correspondencia viene del eje común de la fila y del apoyo de cada punta, no solo del valor de las sombras. En el siguiente enfoque aislar primero las siluetas y la superficie que las recibe; si un borde reconstruido parece una junta horizontal añadida, rechazarlo en vez de oscurecerlo.


## Mapa de apoyos F1–F5

[Original, control y máscaras](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_MAPA_APOYOS_COMPARATIVA.jpg) · [reproducción](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/scripts/mapa_apoyos_dedos.py). El original se usa solo como referencia visible. El panel A prueba ejes distintos con los apoyos inferiores más desplegados; B retrae cada extremo por separado y conserva su raíz.

Lección del cotejo: no obligar a los cinco puntos de apoyo a una diagonal de inclinación constante. La cadencia observada aproxima la altura de F1 y F2 mientras F3–F5 retroceden de manera desigual. B se usa como guía de trabajo, no como ejecución aprobada. Antes de uñas y grano, ocultar los contornos diagnósticos y exigir que se vea el talud de cada dedo entrando en el plano del cuero sin contorno doble; comprobar en recorte y en el conjunto. Si no pasa, no añadir contraste para disimularlo.


## Encaje pintado sobre el cuero

[Original, antes y dos pruebas pintadas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_ENCAJE_CUERO_COMPARATIVA.jpg) · [reproducción](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/scripts/prueba_encaje_dedos.py).

Usar B como prueba de que se puede eliminar el borde doble sin dibujar otra línea de sombra. No usarlo como pie final: F3 y F4 todavía se funden en una serie de volúmenes parecidos; F5 no tiene suficiente solape; F1/F2 ganan contacto pero pierden el giro anatómico y textura del original. La mejora puntual del borde no eleva una nota de dedo completa. Próximo enfoque cuando se retome: pintar los valles desde los planos de flexión, con cinco formas distintas, y solo luego recuperar facetas y uñas. No insistir en variar solo anchuras de sombra.


<a id="orientacion-y-apoyo-f1"></a>

## Orientación y apoyo F1

- [Lámina del 7 de diciembre](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIE_ORIENTACION_COMPARATIVA.jpg): original a la izquierda, montaje a la derecha; misma ventana de escena, pie y suela visibles, más ampliación local. El marcador 2 recoge el extremo F5 que señaló Víctor. El marcador 1 es el extremo candidato a F1, no una confirmación ni una máscara para pintar.
- El original muestra en ese extremo una uña y un volumen que se solapa con el dedo contiguo. En el montaje se ve una cuña corta, sin uña ni una separación clara del canto. Las dos imágenes no permiten asignar con confianza la misma huella de contacto valiéndonos solo de esa cuña. La tira y el borde cosido sirven para situar el recorte, no para deducir automáticamente la anatomía.
- Próxima prueba: aislar y trazar por separado en ambas imágenes el borde de la suela, la punta candidata y su unión con el segundo dedo. Si quedan delimitadas la huella y la frontera con la suela, probar primero una silueta neutra y contrastarla al tamaño de escena; solo entonces añadir sombra de contacto corta y el plano de la uña. Si la frontera sigue ambigua, no pintar.
- Sin cambios en el montaje, la gravilla, los otros dedos ni el arte del libro. La nota F1 se mantiene en 1/4. Los rótulos F1–F5 históricos no validan la orientación.

## Apoyo F2/F3 479–481

**13 dic., tanda 12:00 Madrid.** Se rota a F2/F3 tras dos enfoques de A que no mejoraron su lectura. Original, control 452, recorte anclado, comparación al 50 % y conjunto. [Lámina](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/imagenes/PIE_F2_F3_ASIENTO_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/scripts/estudio_asiento_f2_f3.py). Las variantes no incorporan referencia al dibujo. Sin tocar A, C ni el máster.

- [x] **Contorno exterior, correas y resto de pie preservados.** Máscara de valores limitada a la zona F2/F3 y su plano receptor; diferencias fuera de la máscara iguales a cero.
- [ ] **479, plano receptor más claro:** descartada. Reduce localmente la banda oscura, pero la superficie sigue lisa y parece que los dedos flotan. P5a (0,40 nominal).
- [ ] **480, apoyos por tramo:** descartada. Las sombras separadas del recorte no ganan a escala de entrega y la unión se lee como franja continua. P5a (0,40), L5c (0,59); no duplicar penalización.
- [ ] **481, valores propios de las puntas:** descartada. Se distingue un giro menos uniforme ampliado, pero F2/F3 no se asientan mejor con el pie entero. L2d (0,67).
- [ ] **Siguiente comprobación:** separar el borde de apoyo de la caída real de cada punta. No subir contraste ni añadir grano hasta entender esa transición.

Los pesos efectivos no se han fijado. Sin selección ni cambio de nota.

## Apoyos disparejos F2/F3 482–484

**13 dic., tanda 12:30 Madrid.** Se separaron el giro de cada punta y dos puntos de apoyo oblicuos no simétricos. [Original, control y cotejos a dos escalas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/imagenes/PIE_F2_F3_RAICES_COTEJO.jpg) · [Script reproducible](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/scripts/estudio_apoyos_disparejos_f2_f3.py). Se conservan contorno, uñas, correas y todo lo externo a la máscara.
 
- [x] **Contorno y zonas vecinas preservados.** Cero diferencias fuera de la máscara.
- [ ] **482, raíces disparejas:** descartada. Los pequeños apoyos separan la sombra en detalle, pero no eliminan la apariencia de flotar. P5a (0,40 nominal).
- [ ] **483, caídas independientes:** descartada. F2 presenta un plano más claro, pero el giro se aplana en la vista de entrega. L2a (0,79), L2d (0,67).
- [ ] **484, apoyo y giro:** descartada. Juntos dibujan un arco de sombra más oscuro sin asentar los dedos; L5c (0,59) y P5a no penalizan dos veces ese mismo fallo.
- [ ] **Siguiente:** después de dos tandas sin mejora en el conjunto, rotar al borde/solape de F4 con F5. No extender F2/F3 ni cambiar uñas, plantilla, correas o notas.

Pesos efectivos no fijados. 452 sigue como control; ninguna candidata se incorpora.

## Borde y solape F4/F5 485–487

**13 dic., tanda 13:00 Madrid.** [Original, control y cotejos](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/imagenes/PIE_F4_F5_BORDE_SOLAPE_COTEJO.jpg) · [Script reproducible](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/scripts/estudio_borde_solape_f4_f5.py). Ejecutar `python ruta/al/estudio_borde_solape_f4_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` desde el directorio preparado con el grupo `pie-correas` de `preparar_prueba.py` fijado a `d0b3a7e8eef8084e57fccc4a96fb06f53c45d8bf`.

La búsqueda FTS5 de párrafos recuperó la advertencia de no dar por bueno el ribete y el antecedente del quinto dedo. La revisión del plan y la lámina de orientación confirmó dónde intervenir. En el original, la sombra se concentra cerca de la unión y el plano inferior de cada dedo gira hacia un apoyo diferente; en 452 se lee una franja suave casi continua. QMD no fue necesario: el índice vigente y la fuente fijada daban los antecedentes; ninguno valora imágenes por sí solo.

- [x] **Contorno, uñas y zonas vecinas preservados.** Cero diferencias fuera de la máscara.
- [ ] **485, separar la sombra proyectada.** El recorte deja ver una banda menos uniforme, sin mejorar el apoyo en el conjunto. L3g (0,40 nominal).
- [ ] **486, giro propio de F5.** Sombra más localizada en el flanco ampliado; no recupera el solape ni mejora la lectura del pie. L2d (0,67 nominal).
- [ ] **487, combinar ambos controles.** El recorte distingue algo mejor los planos, pero persiste un borde demasiado continuo, y no mejora el apoyo en el conjunto. P5a (0,40 nominal), sin doble penalización con L3g.
- [ ] **Siguiente:** examinar la forma del valle y el rebote que separa ambos dedos, sin repetir un ajuste global de sombra.

Pesos efectivos sin determinar. Mantener 452; ninguna variante incorporada.

## Valle y rebote F4/F5 488–490

**13 dic., tanda 13:30 Madrid.** [Original encima al 50 %, control y pie entero](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/imagenes/PIE_F4_F5_VALLE_REBOTE_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/scripts/estudio_valle_rebote_f4_f5.py). Ejecutar `python ruta/al/estudio_valle_rebote_f4_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` desde el directorio preparado con `pie-correas` en `17672e56cb850b0693ae9b520b45fdf829ebf5a8`.

El RAG recuperó el cierre anterior y la posición anatómica de F5. El plan fijado y el cotejo, no la búsqueda, guiaron la decisión: en la referencia el valle se abre mientras los planos de piel giran en sentidos distintos. En 452 la unión se lee como un surco casi uniforme. Se probó luz propia, no otra sombra en la plantilla.

- [x] **Control fuera de la zona local:** cero píxeles cambiados fuera de la máscara. Contorno exterior, suela y correas intactos.
- [ ] **488, valle más legible:** el surco se marca al ampliar, pero se lee como una línea en vez de un cambio de plano. L5c (0,59 nominal).
- [ ] **489, rebote por un solo lado:** aparece un claro local que no se lee como volumen a escala del pie. L2f (0,51 nominal).
- [ ] **490, valle más suave y flanco con mayor caída:** más suave en el recorte, sin corregir el solape ni apoyar mejor el pie completo. L2d (0,67 nominal).
- [ ] **Siguiente:** después de dos tandas sin mejora en el conjunto, pausar F4/F5 y examinar el canto frontal de la suela: distinguir cara superior, canto comprimido y fibras, sin reabrir A ni C.

Pesos efectivos sin determinar. Sin aceptación ni cambio de nota.

## Plano y borde libre de la uña F2 530–532

13 dic., tanda 21:30 Madrid. La uña original tiene una cara clara y oblicua sostenida por un canto breve que se pierde hacia un lado. El claro del control queda más bajo en la superposición y se lee como raya. Se mantuvieron el contorno externo de F2, sus uniones y la suela. Se comparó modificar solo la luz de la placa, añadir un canto parcial y variar el giro sin copiar luz del original.

[Plano y borde libre de la uña F2 530–532](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/imagenes/PIE_F2_UNA_PLANO_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/scripts/estudio_f2_una_plano.py).

- [x] **Verificado:** cambian 73, 103 y 117 píxeles, sin cambios fuera de la máscara. Regeneración idéntica.
- [ ] **530, descartado:** la raya clara antigua todavía domina el recorte.
- [ ] **531, descartado:** el borde parcial apenas se distingue y no ancla el plano.
- [ ] **532, descartado:** cambia la transición interior, pero no se percibe una placa mejor definida en el pie entero.
- [ ] **Pendiente:** retirar primero la raya distal y probar una faceta más arriba sin delinear la uña ni mover el dedo.

Rúbrica v2: L5d (0,49 nominal) para el claro del plano, L5c (0,59) para distribuir el borde firme y perdido. L2g (0,45) se comprobó como coherencia con el volumen, sin penalizar de nuevo. Sin peso efectivo calculado y F2 sigue en 1/4. FTS5 fijado, recorte anclado, superposición diagnóstica al 50 % y pie entero; no se necesitó QMD.

Preparar el grupo pie-correas en un directorio externo vacío, fijando 16daf51ad14f24b56735928f6325fbe484cb5f7f.

    python /path/to/estudio_f2_una_plano.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Faceta sin raya distal en F2 533–535

13 dic., tanda 22:00 Madrid. Se deshizo la raya clara interpolando dos tonos del propio estudio a sus lados. Sobre esa base se probó una faceta algo más alta, con y sin canto parcial, para no copiar la posición absoluta de la referencia. Se conservó la silueta y no se tocó el apoyo, ni los dedos vecinos, ni las correas.

[Faceta sin raya distal en F2 533–535](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/imagenes/PIE_F2_UNA_SIN_RAYA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/scripts/estudio_f2_una_sin_raya.py).

- [x] **Verificado:** cambian 111, 205 y 205 píxeles. El exterior de la máscara permanece idéntico.
- [ ] **533, descartado:** la raya se difumina, pero el plano queda sin lectura de uña.
- [ ] **534, descartado:** la faceta proximal se lee como luz blanda de la piel.
- [ ] **535, descartado:** el canto parcial no diferencia la placa a escala del pie.
- [ ] **Pendiente:** cuando se retome F2, comprobar cuánto plano de uña queda visible con ese escorzo antes de retocar brillos.

Rúbrica v2: L5d (0,49 nominal), brillo de la placa; L5c (0,59), dónde se pierde su límite. L2g (0,45) solo verifica el volumen, sin doble penalización. Sin peso efectivo calculado. F2 sigue en 1/4. FTS5 fijado y evidencia visual, sin QMD.

Preparar el grupo pie-correas en un directorio externo vacío, fijando 92b2eaa42e9b0d8c7a79d39cc73b51c9eb5938f6.

    python /path/to/estudio_f2_una_sin_raya.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Penumbra bajo F3 548–550

**14 dic., tanda 01:00 Madrid.** La penumbra se distingue al ampliar, pero se funde con la franja continua que ya hay bajo los dedos. No mejora el apoyo de F3 en el pie entero. Se conserva 452.

[Penumbra bajo F3 548–550](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/imagenes/PIE_F3_PENUMBRA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/scripts/estudio_f3_penumbra.py).

- [x] **Verificado:** cambian 115, 288 y 358 píxeles solo bajo F3. Piel, uñas, correas y pespunte conservados.
- [ ] **548, descartado:** la sombra corta se pierde al reducir.
- [ ] **549, descartado:** la penumbra creciente se distingue en recorte, pero no interrumpe la franja continua.
- [ ] **550, descartado:** el apoyo asimétrico no se separa de la sombra vecina en el pie entero.
- [ ] **Siguiente:** reconstruir el plano receptor entre los apoyos, en vez de añadir otra sombra encima de la franja; no tocar uñas ni silueta. Cotejar el claro entre F3 y F2, no solo el oscuro debajo.

Rúbrica v2: P5a (0,40 nominal), anclaje real; L3e (0,55), crecimiento de la penumbra como diagnóstico, sin penalizar de nuevo el fallo de contacto. Pesos efectivos no calculados. Detección de esta franja a partir del cotejo; sin cambio de nota ni máster.

Preparar el grupo pie-correas en un directorio externo vacío, fijando `76f1e54e37b515df3ef8e6e2f845b398d1845bd1`.

    python /path/to/estudio_f3_penumbra.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Plano receptor entre F3 y F2 551–553

**14 dic., tanda 01:30 Madrid.** El claro abre un intervalo al ampliar, pero se lee como un halo liso, no como una superficie que recibe el peso de los dedos. Ninguna variante mejora el pie entero; se conserva 452.

[Plano receptor entre F3 y F2 551–553](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/imagenes/PIE_F3_PLANO_RECEPTOR_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/scripts/estudio_f3_plano_receptor.py).

- [x] **Verificado:** cambian 430, 586 y 573 píxeles dentro del plano delimitado; los dedos, las correas y el canto cosido quedan intactos.
- [ ] **551, descartado:** el claro localizado se pierde a escala del pie.
- [ ] **552, descartado:** el rebote oblicuo aclara más superficie, pero aplana el apoyo.
- [ ] **553, descartado:** el contacto más oscuro conserva una banda blanda, sin separar F3 de F2.
- [ ] **Pendiente:** F3 queda abierto tras las dos últimas hipótesis; no compensar con más contraste.

Rúbrica v2: P5a (0,40 nominal), anclaje real; L2f (0,51), amplitud y valor del rebote. Sin pesos efectivos calculados ni doble penalización por el mismo fallo. Resultado del cotejo visual, sin cambio de nota ni máster.

Preparar el grupo pie-correas en un directorio externo vacío, fijando `9e0c46c03df053d314b14a25151c4215292a1023`.

    python /path/to/estudio_f3_plano_receptor.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

**15 dic., tanda 09:00 Madrid · Dedos exteriores y valores por material 885–890 · 6 cotejos desde la lámina 884.** 889 baja medios tonos del cuero y de la cara de caña sin oscurecer toda la sandalia. 890 mantiene ese ajuste y conserva las uñas mientras trabaja el contacto de los dos dedos exteriores; aún no recupera su encaje natural. 889 queda como control tonal de estudio, no aprobación. 690 sigue de control general y el máster intacto. [Ficha](../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#dedos-exteriores-y-valores-por-material-885890).

**15 dic., tanda 09:30 Madrid · Contraformas y plano receptor de F5 y F4 891–896 · 12 cotejos desde la lámina 884.** 896 ensaya dos bordes independientes y una sombra corta sobre la plantilla. El recorte gana un plano más claro en la uña exterior, pero F5 todavía parece rodeado por un halo y el pie entero no muestra un apoyo más natural. Sin integrar; 889 se conserva como control tonal de estudio, 690 como control general y el máster intacto. [Ficha](../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#contraformas-y-plano-receptor-de-f5-y-f4-891896).
