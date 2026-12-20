# 20 dic., 19:30 Madrid · Diez empalmes interiores 1038 · 36 cotejos desde la 1002 mostrada a las 19:45 (85 desde la lámina 953).

A2 y A3 mejoran localmente. A4 y C4 conservan los giros antiguos. No se adopta: 992 retenida, máster intacto.

[Mapa A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/../imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1038.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1038.py)

[Preparación](PREPARACION_POS1037.md): una ejecución, 10 correcciones disjuntas, 1230 píxeles, sin recorte RGB, ocho controles sin alertas y protecciones adicionales intactas. 0/42 cierres; archivado 31/100. El rojo compara con la 992, no con el original.

A σ1,4, A2 alcanza x1104,5 y +6,74 frente a +18,37 de referencia; A3 pasa de x1059,5 a x1063,5 frente a x1064,5. A4/C4 no desplazan su pico; C3 sigue con pendiente negativa. La menor diferencia de gradiente en el ajuste no equivale a mejora visual global. F1b 1,10 (A1/A3/A4/B4/C4/D3), L5c 0,59 (C3/D2/D5), P3c 0,50 (A2): pesos nominales, sin cambiar puntuación.

- (corrección) A1: baja el salto antiguo; no cambia de sitio.
- (corrección) A2: la inserción recupera una subida reconocible, aún débil.
- (corrección) A3: el valle se acerca al pliegue original; falta profundidad.
- (corrección) A4: se reduce el salto antiguo sin mover la frontera.
- (corrección) B4: suaviza el falso salto; todavía falta el descenso correcto.
- (corrección) C3: no vuelve la subida de luz.
- (corrección) C4: debilita el borde viejo; no desplaza el giro.
- (corrección) D2: aparece una subida interior tenue sin mover el contorno.
- (corrección) D3: la unión interna sigue en el mismo sitio.
- (corrección) D5: acerca la caída a la sombra, pero el cambio de piel es leve.

Siguiente: conservar solo la evidencia local A2/A3. La condición de borde fija reduce el salto, pero no sustituye los bordes dominantes de A4/C4. Diagnosticar por dónde continúa cada cara antes de ampliar nada; no repetir el ajuste de curvatura cambiando solo amplitud.
