# Tanda tras 1025 · 19 dic., 03:00 Madrid

**Diez cambios delimitados, una ejecución desde 992, revisión por ID y de pie completo.** No se ha dibujado. A4 queda limitada al empalme inferior: el superior no se ha podido identificar con fiabilidad. Mantener el [mapa numerado A1–D5](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg).

[Medidas nuevas: 571 muestras](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cierre_tanda_1025.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_cierre_tanda_1025.py) · [Cotejo y medidas anteriores](REVISION_1025.md)

| ID | Decisión |
|---|---|
| A1 | Fuera: ya se rebajó la cresta antigua en 1025; sin otra hipótesis. |
| A2 | Dentro (corrección): pliegue interior x1058–1064/y269–280. En x1058/y274, −40 niveles en el original; no repetir y282–286. |
| A3 | Fuera: la 1025 recupera el par valle/subida; no repetir sin evaluar su continuidad. |
| A4 | Dentro (corrección): suavizar el salto inferior en y348–354/x1112–1120 con salida de intensidad gradual. En y350–354 el borde ya coincide con diferencia de 0–1 px; no moverlo. Proteger tramo superior y B1. |
| A5 | Fuera: dos crestas cerca de x1095–1107. |
| B1 | Dentro (corrección): entrada proximal x1096–1102, y298–312; levantar cara sin desplazar el labio ni confundirlo con A4. |
| B2 | Dentro (corrección): x1177–1183/y306–311; recuperar la sombra interior donde baja 37–48 niveles, sin alterar el borde de entrada y296–302. |
| B3 | Dentro (corrección): cara distal x1158–1164/y335–345; continuidad oblicua, sin duplicar el relieve x1147. |
| B4 | Fuera: x1206–1212 muestra dos transiciones; no identificar el contraste bajo como contacto sin separar suela. |
| C1 | Dentro (corrección): entrada x1147–1156/y203–215. En x1150, caída original y207 (−37,8), 992 y204 (−13,3). Reconstruir la caída y su salida conjuntamente. |
| C2 | Dentro (corrección): hombro x1177–1189; reducir la cresta excesiva y recuperar su caída previa, sin cambiar el límite de C1. |
| C3 | Fuera: cambio de signo y219 y retorno aún ambiguo. |
| C4 | Fuera: y238–256 cambia de cresta dominante varias veces; no se ha localizado el empalme inferior de la misma silueta. No repetir desplazamiento. |
| D1 | Dentro (corrección): salida y259–265/x1284–1292, corte de caída y recuperación; parar antes de y268. |
| D2 | Dentro (corrección): relieve interior x1285–1291/y293–297; el borde exterior x1294 ya coincide en ambas filas. No desplazarlo ni repetir rampa 305–313. |
| D3 | Dentro (corrección): giro superior x1273–1280/y303–309; en y306 la recuperación del original es x1278 vs x1277 y la cara x1278 es 71 niveles más oscura. No tocar el giro inferior y318–324. |
| D4 | Fuera: separar suela, sombra de contacto y pliegue antes de ajustar. |
| D5 | Fuera: proteger como control, no repetir aclarado. |

Validar con recortes al mismo tamaño y superposición 50%; comprobar las uniones con el resto del arco, la pendiente longitudinal y las máscaras B1/A4, C1/C2 y D1/D5. Rojo indica píxeles cambiados, no mejora. Se mantienen 992 y máster; archivo 18/100.

## Validación de A4 · 03:30 Madrid

[Recorte a 5×, original y 992](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/recorte_A4_anclajes_1025.png) · [140 lecturas de cresta](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_a4_1025.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclajes_a4_1025.py)

En y313–317 el máximo de referencia cambia de rama alrededor de una oclusión; el recorte no permite afirmar un anclaje superior equivalente. El empalme inferior sí se distingue: y350/352/354 original x1116/1116/1115, 992 x1115/1115/1115. Los saltos son +46,6/+26,7/+20,6 frente a +78,6/+95,9/+78,1. No repetir el recorte y329–344 de la 1025 ni trasladar el contorno. Aplicar solo una redistribución normal y suave del contraste en y348–354, con peso máximo y350–352 y anclaje a cero en y347/y356. Validar que el pico en x1115 no se duplica y que la pendiente longitudinal no se invierte. Es un cambio distinto respaldado por la medición; la tanda vuelve a completar diez sin contar el tramo superior.
