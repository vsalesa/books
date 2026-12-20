# 20 dic., 04:00 Madrid · Diez corredores 1034 · 32 cotejos desde la 1002 mostrada a las 19:45 (81 desde la lámina 953).

A3 y C4 acercan sus bordes al original, pero C2 dobla el cordón y D4 parece una mancha aislada. No se adopta: 992 retenida, máster intacto.

[A1–D5](PLAN_1034.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CORREDORES_1034_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CORREDORES_1034_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredores_1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_corredores_1034.py)

Una ejecución, 1748 píxeles, diez huellas disjuntas, 0/42 cierres; archivado 27/100. A3/y348 pasa x1059,5→1064,5 como en referencia, pero queda en −8,79 frente a −26,30. C4/y210 pasa x1265,5→1262,5; conserva el borde exterior. D4/x1240 llega a y355,5, pero cae solo −6,55 frente a −11,36, sin continuidad de material.

- (corrección) A1: la cresta no se recupera en x1028.
- (corrección) A3: el límite inferior se acerca; falta contraste.
- (corrección) A4: aparece un saliente al enlazar con el tramo intacto.
- (corrección) B1: transición más larga, con un diente al final.
- (corrección) C1: la salida gira pero deja escalón.
- (corrección) C2: mejora la posición de la sonda, deforma el cordón.
- (corrección) C4: mejora el pliegue interior; exterior protegido.
- (corrección) D2: gira la salida, pero el remate parece recortado.
- (corrección) D3: recuperación leve del giro interior.
- (corrección) D4: cae en la posición prevista, pero el parche se separa.

Siguiente: limitar los cambios de geometría a bordes que puedan moverse sin deformar la pieza adyacente; medir ambos lados de C2 como par unido y evaluar si la base ya permite representar D4 sin otro parche.

## Dos pruebas contra el parche local · 20 dic., 04:30 Madrid

[Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/pares_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_pares_pos1034.py). C2: cuatro crestas de contraste por sección; no equivalen a cuatro límites físicos. D4: continuidad de la zona oscura hacia la suela a cuatro umbrales, no una segmentación de materiales.

- **C2 (corrección):** en y249 la segunda franja mide 5 px entre crestas en el original, 8 px en 992 y 4 px en 1034. A la vez la primera pierde una cresta detectable en 1034. Mover una arista mejoró su coordenada a costa de deformar las dos ramas. Si se retoca, medir el eje de cada rama entre el nudo y y257–265; conservar simultáneamente la continuidad de ambas y la distancia entre ellas. Una cresta ausente no se rellena con una falsa.
- **D4 (corrección):** en el tramo x1228–1256/y355–357, con umbral 180, el original tiene 87/87 píxeles oscuros conectados a la franja alta, 992 y 1034 tienen 0/87. Incluso a 195 la nueva mancha apenas conecta: el entorno distal de la 992 es más claro, no una suela equivalente desplazada unos píxeles. Limitar la corrección a la línea de contacto verificable; no intentar igualar el fondo claro al tejido oscuro de referencia ni cambiar la silueta para compensarlo.

No se dibuja otra variante. 992 retenida, máster intacto, archivado 27/100.
