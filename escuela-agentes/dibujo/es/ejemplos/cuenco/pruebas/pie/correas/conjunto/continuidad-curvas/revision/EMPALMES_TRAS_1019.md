# Por qué fallaron el borde y el apoyo en 1019

18 dic. 2026, 14:00 Madrid. Diagnóstico de original registrado, 992 y 1019. No se repinta ni se cuenta una prueba. 992 retenida, máster intacto, archivado 12/100.

## C4 y D1: el error está en las uniones del desplazamiento

Primera ventana exterior de tres píxeles por encima de 215 tras mediana vertical de tres filas; es un indicador de fondo, no del ancho de cuero. Los valores son x en la malla global.

| y | Original | 992 | 1019 |
|---:|---:|---:|---:|
| 198 | 1275 | 1279 | 1279 |
| 204 | 1277 | 1277 | 1277 |
| 212 | 1279 | 1273 | 1279 |
| 220 | 1275 | 1266 | 1276 |
| 249 | 1284 | 1277 | 1284 |
| 254 | 1287 | 1281 | 1287 |
| 256 | 1288 | 1282 | 1288 |
| 258 | 1289 | 1284 | 1286 |
| 260 | 1290 | 1285 | 1285 |
| 268 | 1293 | 1290 | 1290 |

- **C4 (corrección):** en y198–204, 1019 pasa de x1279 a 1277 donde el original va de 1275 a 1277. La arista se acerca en el centro, pero el cierre superior invierte su dirección. Siguiente control: anclar antes de y198 donde exista continuidad de tangente, no añadir otro punto interior para perseguir el umbral.
- **D1 (corrección):** de y256 a 260, la 1019 retrocede 3 px mientras el original avanza 2 px. El final del remuestreo vuelve demasiado pronto a 992, que por sí sola avanza 3 px en ese tramo. No aceptar un cambio de signo en este segmento. Medir el empalme D1–D2 como tramo completo; conservar la diagonal del cordón como límite interior. D2 no se incluye como corrección autónoma sin comprobación adicional.

## D4: no falta una sombra, falta la cara continua

Mediana de cinco columnas, suavizado 1,35 px. y indica el píxel anterior al máximo cambio de luminancia. En cada muestra se selecciona una caída de la cara y el ascenso inferior del original.

| x | Original: caída superior / ascenso inferior | 992: ascenso temprano | 1019: ascenso temprano / caída añadida |
|---:|---|---:|---|
| 1245 | 343 / 361 | 348 | 341 / 345 |
| 1251 | 342 / 362 | 345 | 344 / 349 |
| 1257 | 343 / 362 | 343 | 343 / 347 |
| 1263 | 338 / 359 | 340 | 340 / 344 |
| 1269 | 336 / 357 | 337 | 337 / sin cambio |

- **D4 (corrección):** 1019 deja el ascenso temprano y añade un oscurecimiento más abajo; por eso aparece un hueco visible. Antes de usar un donante, reconstruir una banda continua entre la caída superior y la salida inferior, tomando anclas a ambos lados de x1245–1269. El tramo entre x1263 y x1269 es el control para probar que la banda se une al giro del talón; no simular el enlace con una caída de opacidad justo antes de x1269. Separar luego la sombra que cae sobre la tela. Si no se distingue la franja de cuero de la tela en ambos extremos, no renderizar otra mancha.

Estos tres hallazgos son preparación. No repiten la tanda anterior; aún falta justificar el resto de cambios compatibles y revisar el mapa entero antes de una nueva salida.
