# Diez correcciones con muestras separadas 1007

**17 dic., 05:30 Madrid · Diez correcciones con muestras separadas 1007 · 5 cotejos desde la 1002 mostrada a las 19:45 (54 desde la lámina 953).** 3725 px vs 999. B1, B4 y C3 recuperan contraste en recorte; C4 conserva la curva. A2 aún se ve como una pieza pegada, así que no se adopta. 992 retenida, máster intacto.

[![1007](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_RECORTES.jpg) · [Mapa previo / Prior map](REVISION_1006.md#seis-transiciones-de-material) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1007.csv) · [Paleta / Palette](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/paleta_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_donantes_1007.py) · [Gradientes / Gradients](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/gradientes_material_1007.csv) · [Sondas / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_fijo_1007.csv)

**Método.** Una sola salida tras revisar los 18 puntos. Se usaron muestras explícitas de cada material, separadas por curvas de contacto. Se arrastraron sólo fragmentos geométricos parciales de 1006 en A3/A5/B4/C4; no se contó ese arrastre. 999 es el control para el rojo; 1006 aporta comparación y no se adopta. Se conservaron D5, el canto de la suela fuera de las caras receptoras, los largos y la trama. Sin píxeles de pigmento copiados del original.

- (corrección) **A2:** se recupera parte de la caída en x1045/y243 (−2,53→−7,34; referencia −15,68), pero el arco se ve como un añadido de cuero sobre el paño en el pie entero. No válido.
- (corrección) **A3:** el canto piel–cuero cae −10,56 frente a −5,59 anterior (referencia −24,55) en x1064/y347. El relieve baja mejor, pero al final del tramo queda una unión rígida.
- (corrección) **A4:** y367 baja de un salto superior a +77 en 1006 a +39,88 (referencia +8,81, σ1). El ribete aún destaca. Parcial.
- (corrección) **A5:** en x1069 la salida de la pestaña queda en +43,64 (referencia +77,51) sin tocar y≥398. Parcial.
- (corrección) **B1:** cara a sombra en x1123 +14,04→+29,73 (referencia +40,53). Mejor en recorte, aún no equivale al cruce entero.
- (corrección) **B4:** en x1213 la subida pasa de aproximadamente 0 a +47,76 (referencia +75,20), sin deshacer el control x1206. Falta integrar la salida con el plano de plantilla.
- (corrección) **C2:** en x1210 el labio recupera el signo (cae −8,99, referencia −37,25), pero se pierde fuerza a la salida. Parcial.
- (corrección) **C3:** en y247 el frente a sombra recupera +48,89 (1006 +5,83; referencia +47,64); vuelve a leerse el relieve, pero sigue pendiente el giro completo.
- (corrección) **C4:** en y215 la diferencia cae de más de +127 en las sondas 1006 a +76,02 (referencia +76,50, σ1). La curva apenas cambia: cuatro de seis posiciones de pico se conservan; las otras dos se desplazan 1 px. Evidencia parcial, no integrado.
- (corrección) **D4:** en x1264 el paso hacia la plataforma sube a +29,26 (referencia +62,79); el apoyo aún se ve demasiado liso. Parcial.

**No adoptar la lámina.** El problema dominante sigue siendo A2: su borde no puede leerse como un recorte independiente del arco que baja sobre el empeine. El siguiente paso es comprobar el registro y las anclas de toda A por separado de sus sombras antes de repintar. No repetir el relleno de la misma loma. Conservar evidencia parcial de B1/B4/C3/C4. Las notas y el máster no cambian.
