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

## Anclas que deben quedar quietas · 20 dic., 05:00 Madrid

[Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclaje_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_anclaje_pos1034.py). Contrastes relativos a su eje o contacto, con tres escalas de suavizado.

- **C2 (corrección):** los dos ejes de 992 se separan 8 px en y251 y y258 (σ=1). La 1034 conserva esa separación, pero desplaza el punto medio +5 px en y251 y 0 px en y258: el fallo es longitudinal, no solo de anchura. En y258 el original separa 7–8 px y su punto medio está 1,5–2 px a la izquierda; en y251 el primer eje toca el borde de búsqueda y no se toma como objetivo. No trasladar el cordón por filas: proteger el tramo inferior y resolver la continuidad de las dos ramas a la vez.
- **D4 (corrección):** en x1240 la arista de apoyo de 992 queda en y348,5 a las tres escalas y no cambió en 1034; el parche sí invierte el contraste distal, de −4,79 a +12,29. En los primeros 3–4 px junto al contacto, el salto relativo es −50,94 en 992 y −43,71 en el original, aunque sus posiciones absolutas no coinciden. El siguiente ajuste, si se hace, ha de suavizar la unión junto a la línea de 992; dejar fuera el fondo distal y la silueta, no desplazarla para perseguir la coordenada del original.

Sin dibujo nuevo: 992 retenida, máster intacto, archivado 27/100.

## Empalmes antes y después de cada tramo · 20 dic., 05:30 Madrid

[Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_empalmes_pos1034.py). Pendiente media del borde durante tres posiciones antes y después de cada punto. Valores con σ=1 px.

- **B1 (corrección):** en x1147, 1034 cambia de −0,33 a +0,33 tras un retroceso; el original se aplana de +1,00 a 0. Un diente, no la forma del original. Empalmar con tangente final continua, usando el tramo x1147–1153 como control.
- **C1 (corrección):** la salida real avanza +0,33 px por columna a ambos lados de x1209. La 1034 queda plana allí y vuelve hacia arriba en x1210–1211 (−0,67). El ancla debe estar más allá del recorte; no forzar un retorno al borde antiguo en x1209.
- **A4:** en y351 la referencia ya invierte la pendiente (−1,00→+0,67); la prueba cambia 0→+1. Antes de moverlo, cotejar cuál es el filo real en y349–353 y mantener la pendiente que entra.
- **D2:** con una búsqueda más amplia, en y320 el rastreador sigue x1297,5, no x1283,5 como en la ventana estrecha. Son pistas rivales, no una cota válida para desplazar la silueta. No repetir el movimiento: identificar visualmente los dos límites y fijar primero el borde exterior.

Sin dibujo nuevo: 992 retenida, máster intacto, archivado 27/100.

## Plan 1035 · 20 dic., 06:00 Madrid

[Mapa A1–D5](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/vecinos_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_vecinos_pos1034.py). Once cambios en una ejecución sobre 992. Ajustar volumen según el contraste entre franjas, no copiar luminancias ni mover bordes por picos ambiguos.

- A1: fuera; se conserva el contorno sin repetir la cresta.
- A2 (corrección): recuperar el giro estrecho más abajo, y305–319; en y309 el contraste pasa de −42,29 en 992 a +3,12 en referencia, sin retocar la entrada alta.
- A3: fuera; conservar el control original del tramo.
- A4: fuera; aún no está resuelto qué filo seguir en el remate.
- A5: fuera; sin una medición nueva de la cara.
- B1 (corrección): cerrar la rampa con tangente continua, sin diente en x1145–1153.
- B2 (corrección): suprimir el salto oscuro anterior, x1181–1198. En x1191: −35,72 frente a −0,28. No mover el borde.
- B3 (corrección): recuperar la cuña superior sobre la rampa, no la cara inferior. En x1156: −35,00 frente a +20,38; vuelve a bajar en x1164.
- B4 (corrección): modelar el valle superior y323–338; en x1222: −2,72 frente a −32,01, manteniendo el claro de x1214.
- C1 (corrección): prolongar la tangente hasta x1217 antes de soltarla; preservar la entrada.
- C2 (corrección): tratar las ramas con una deformación conjunta suave, no por filas; tramo y258–265 fijo, sin imponer una cota incierta en y251.
- C3 (corrección): rebajar la arista lateral del nudo, x1243–1253, y214–228. En y222: −56,79 frente a −8,31; conservar la caída posterior.
- C4: fuera; borde exterior protegido.
- D1 (corrección): suavizar el canto del talón por debajo del umbral ensayado: en y262 +67,29 frente a +4,89. Mantener posición.
- D2: fuera; dos límites rivales, no desplazar.
- D3: fuera; sin otro giro demostrado.
- D4 (corrección): suavizar el salto junto al apoyo retenido (x1240 −50,94 frente a −43,71), sin oscurecer el fondo distal.
- D5 (corrección): recuperar el gradiente de entrada por encima del borrón (y242–253, x1253–1262); en y248 −12,29 frente a −50,09. Proteger sombra real desde x1264.

Validación prevista: dos escalas y superposición, con controles de tangente, ejes y silueta. No ejecutado: 992 retenida, máster intacto, archivado 27/100.
