# Separar geometría y luz tras 1020

18 dic. 2026, 16:00 Madrid. Diagnóstico del original registrado, 992 y 1020. No hay un dibujo nuevo. 992 retenida, máster intacto, archivado 13/100.

## D4 (corrección): el volumen no se arregla estrechando todo el talón

Se toma la normal a la curva media de las dos aristas observadas entre x1215 y x1290. Muestreo cada 0,5 px, mediana de tres perfiles paralelos y suavizado 1,2 px. El ancho estimado es la distancia entre caída superior y salida inferior; no todos los picos de 992 se corresponden con la misma cara.

| x | Ancho normal original / 1020 (px) | Salida inferior original / 1020 (px desde curva media) | Luma a +8 px original / 1020 |
|---:|---|---|---|
| 1233 | 18,5 / 17,0 | +10,0 / +8,5 | 69,1 / 178,6 |
| 1244 | 18,5 / 20,5 | +9,5 / +10,0 | 111,0 / 164,3 |
| 1254 | 19,5 / 22,5 | +11,0 / +10,5 | 99,8 / 149,2 |
| 1264 | 20,0 / 20,0 | +10,0 / +10,0 | 102,6 / 152,3 |
| 1274 | 20,5 / 13,0 | +13,5 / +9,5 | 99,2 / 159,4 |
| 1284 | 18,0 / 18,5 | +9,5 / +3,5 | 132,4 / 196,4 |

En x1264 el ancho y la salida coinciden, pero a +8 px faltan 49,7 niveles de oscuridad; en x1274 el canto queda demasiado estrecho, no ancho. El abultamiento aparente no justifica encoger la franja. Reconstruir el canto con dos curvas y una cara oscura que conserve la dirección de la suela; usar la sombra de tela **fuera** de la salida inferior. Comprobar el giro x1274–1284 antes de pintar, sin volver a estirar la textura verticalmente.

## A1 (corrección): la posición mejora, el resalte es exceso de contraste

Mediana de tres columnas. En x1025, el ascenso máximo pasa y302→298, frente a y299 del original. Pero en y299, original/992/1020 = 147,1/151,3/208,6. En x1034/y302, 201,4/122,3/231,8. No repetir el desplazamiento como si faltara altura: separar salida de sombra y brillo de piel, bajar la cresta sin devolver la arista a su sitio viejo. Los controles x1007/y299 y x1040/y302 verifican que el retorno no queda plano ni crea otra cresta.

## Evidencia local que no se debe contar como cambio nuevo

- **D1:** el empalme de 1020 ya alcanza ±1 px en los cortes y256–296. No volver a deformar esa curva sin otra evidencia.
- **D5:** en y282/x1260–1263, mediana original/992/1020 209,2/188,8/207,3; x1275–1278 queda idéntico a 992, como control del valle oscuro. El borrón baja en el centro, pero en y286 queda un residuo medible (217,6/177,7/188,9). No contar la mejora de 1020 otra vez. Solo incorporar una nueva corrección D5 si se separa el residuo inferior de la sombra de la correa.

Este paso solo delimita fallos y controles. No producir otra variante por las mismas sondas; la próxima salida ha de reunir al menos diez cambios nuevos justificados y pasar por el mapa entero.
