# Dos vueltas del bucle: sujeción de la cuerda y sombra del pie

- **F2/L2 · cuerda.** En el original la cuerda rodea el cuello por debajo del borde de madera y se pierde tras el lado derecho. En el estudio atraviesa la cara superior del cuello. Ensayar el cambio de recorrido únicamente en la unión al cuenco, con su contacto corto; conservar la lazada en la manta. No inventar un nudo visible donde el original no lo muestra con claridad.
- **L1/L2 · pie.** En el original se lee una sombra continua en el lado derecho de la pierna y el talón, con transiciones suaves en el empeine. El granulado irregular sobre la piel en el estudio se lee más como suciedad que como volumen. Aislar la piel, bajar las manchas y reconstruir la caída continua. Mantener el cuero, forma, dedos y suela fijos.
- Aplicar el [bucle de revisión](../../../../../../es/skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md): comparar original, antes y ensayo a igual tamaño e inspeccionar el conjunto. Sepia y demás objetos fijos. Ninguna referencia entra en el render.

**Resultado:** A desplaza la vuelta al pie del cuello; se conserva el tramo de cuerda que cae sobre la tela. Mejor lectura de sujeción, pero la trenza y el pequeño giro de entrada aún son más geométricos que en el original. Cambian 7.537 píxeles visibles dentro de x521–730/y189–277. B reduce el moteado y agrupa la sombra del lado de la pierna sin cambiar el alfa. Se descartó un suavizado mayor por aspecto plástico; todavía no capta el modelado de cada dedo ni la riqueza de la piel del original. Cambian 40.730 píxeles a la derecha (x906–1316/y0–392). Los paneles A y B son independientes; no se integran entre sí ni al máster.

Regenerar con `python estudio_cuerda_pie_sepia.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`, base fijada en `3c08de5f1df80d54031f039529b3152bcd3b2790`.

## Segunda pasada · remate de la lazada y cinco dedos

**Antes:** en A la cuerda sujeta mejor el cuello, pero el giro queda liso: añadir el cruce al principio de la vuelta y usar oscuridad ahí, no en la piel. Para los dedos, comparar tamaño relativo, eje, unión, uña y claro del dorso de cada uno. En el estudio se perdían el pequeño y algunas uñas; la media tinta del empeine parecía pelo. El pie no necesita una sombra amplia: solo pequeñas separaciones, sin rayas oscuras continuas, y caída muy ligera en cada dedo. Mantener el cuero, el perfil del pie y la suela. Limpiar grano del empeine sin cambiar sus valores amplios.

**Resultado de la segunda pasada:** se probó primero el cruce en la entrada de la lazada (3.117 píxeles respecto a A anterior) y a continuación se reforzó aparte el lateral izquierdo de la madera y la sombra bajo el cuello (60.382 píxeles). El remate queda identificable en recorte, pero aún es más abultado que la referencia. Para el pie se hizo una limpieza selectiva de frecuencia alta antes de sombrear los dedos. Después se modelaron separaciones cortas y uñas con cinco máscaras de tamaño diferente. El ajuste tonal de dedos quedó confinado a 1.338 píxeles entre x908–1018/y341–393; no hay sombra amplia nueva en ninguna otra zona de la piel ni cambio de alfa. Las uñas resultan más legibles, pero falta corregir la forma: el dedo grande sigue demasiado redondo y los dedos no tienen el mismo escalonamiento del original. No inflar las sombras para disimularlo. No se integra al máster.

Regenerar desde `3c08de5f1df80d54031f039529b3152bcd3b2790` con `python estudio_nudo_y_dedos.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`. El script importa la prueba A anterior de `estudio_cuerda_pie_sepia.py`.

[Microrecorte del dedo gordo](../../../pie/dedos/f1/revision/PLAN_MICRO_DEDO_GORDO.md): forma primero, sin extrapolar geometría ni sombras al resto del pie.
