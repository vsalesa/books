# Diez correcciones juntas 1001

Diez cambios distintos en una sola salida, 2.387 píxeles desde 999, sin solapes. De 26 lecturas comparables, 25 se acercan y una queda igual; en el pie entero vuelven quiebros en A1/A4, B4 y C4. No adoptar 1001. 999 candidata anterior, 992 retenida, 982 base, máster 452 intacto. 48 cotejos.

[Pie y superposición](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_PIE.jpg) · [Recortes rojos](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_ESTUDIO.png) · [Plan](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/plan_1001.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1001.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_perfiles_1001.py)

## Repaso antes de dibujar
- [ ] (corrección) **A1** · entra. Labio inferior x925–940, cuatro lecturas desplazadas 4–6 px; proteger x945+.
- [ ] (corrección) **A2** · no entra. Dos trayectorias candidatas en el cruce alto no homólogas.
- [ ] (corrección) **A3** · entra. Borde común piel/cuero y330–351; cuatro anclas, excluir salto y354 y punta.
- [ ] (corrección) **A4** · entra. Recuperar plano receptor del codo bajo y356–364 sin estirar la cresta ya ensayada; normales en y356/358 a −4/−3,75 y y362 a −2,5 px.
- [ ] (corrección) **A5** · entra. Cerrar pestaña visible: original oscuro en x1062–1070 a y391–394, plantilla clara a y398; la cara falta en el estudio. Donante sólo de A.
- [ ] (corrección) **B1** · no entra. Proteger entrada ya alineada; no duplicar ajuste anterior.
- [ ] (corrección) **B2** · no entra. Proteger arco central; sin ensanche.
- [ ] (corrección) **B3** · entra. Encaje inferior sólo x1141–1145, sin unir las islas.
- [ ] (corrección) **B4** · entra. Recolocar transición superior de apoyo x1193–1198, no volver a iluminar la cara.
- [ ] (corrección) **C1** · no entra. Centro estable, extremos sin anclas inequívocas.
- [ ] (corrección) **C2** · no entra. Conservar tramo con dieciséis secciones dentro de un píxel.
- [ ] (corrección) **C3** · entra. Reponer vuelta frontal visible y228–236 y conservar el retorno que queda detrás. Sólo donante del propio cordón.
- [ ] (corrección) **C4** · entra. Corregir la vuelta exterior con signo distinto arriba y abajo; proteger el nudo.
- [ ] (corrección) **D1** · entra. Mover sólo el borde contra fondo y260–269; no prolongar bajo el cabo.
- [ ] (corrección) **D2** · no entra. Conservar arco inferior dentro de un píxel en diez de doce cortes.
- [ ] (corrección) **D3** · entra. Mover cara interior y306–318 manteniendo piel, borde exterior y apoyo fuera del parche.
- [ ] (corrección) **D4** · no entra. Dos pares de la rama alta dan +1 px; no mover el canto inferior.
- [ ] (corrección) **D5** · no entra. El pico inferior corresponde a la sombra pegada; falta máscara fiable para el borrón.

## Cotejo de la misma salida
- [ ] (corrección) **A1** · 1–3 px de error frente a 4–6; aparece hombro al final del ajuste.
- [ ] (corrección) **A3** · Las cuatro lecturas se acercan; todavía se ve una transición ancha.
- [ ] (corrección) **A4** · Se acerca en y356/362; sale una panza local antes del apoyo.
- [ ] (corrección) **A5** · Mediana 185→137 frente a 89. Plataforma de control intacta; la pestaña queda blanda.
- [ ] (corrección) **B3** · Dos lecturas válidas se acercan y x1145 queda sin homóloga. Persiste entrada plana.
- [ ] (corrección) **B4** · Errores de 4/5→1/2 px; aparece un escalón en la sombra de apoyo.
- [ ] (corrección) **C3** · La cara frontal cambia 104→108 frente a 158, control intacto; no se recupera bien la vuelta.
- [ ] (corrección) **C4** · y210 coincide, y216 queda a 3 px; aparece un quiebro del borde exterior.
- [ ] (corrección) **D1** · Cuatro cortes quedan a 1 px, sin extender el borde al cabo.
- [ ] (corrección) **D3** · Tres cortes coinciden y otro queda a 1 px; no demuestra que resuelva la curva completa.

El rojo es diferencia con 999, no prueba de calidad. La referencia se usa para medir y comparar, no como donante. F1b (1,10 nominal), P3c (0,50 nominal), P5a (0,40 nominal); sin nota nueva. 0 casillas cerradas.

Siguiente: conservar como evidencia D1/D3 y revisar A3; no repetir los cuatro empujes que producen quiebros. En A5 separar pestaña y plantilla con cobertura continua; en C3 construir una cara frontal completa, no intensificar el mismo remuestreo. D4, D5, largos y trama intactos.

`python lote_perfiles_1001.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).


<a id="juntas-a3-a4"></a>

## Contraste a ambos lados de A3 y A4 · 14:30 Madrid

Se cotejaron los recortes limpios y la superposición. Cada perfil horizontal es la mediana de tres filas, suavizada con σ=0,7 px. Un corredor acota el mínimo local; se comparan las bandas a 4–6 px a ambos lados. Un mínimo en un extremo del corredor se marca no válido. El mínimo no es el borde físico, y su posición no se usa como destino. Cotejo asistido, L5c (0,59 nominal), sin peso efectivo ni nota nuevos.

- **A3:** seis filas interiores entre y=336 y 351: el lado del cuero (derecho) recupera 35,67–72,19 niveles sobre el mínimo en el original; en la 999 sólo 4,69–14,87. En la 1001 una búsqueda llega al límite (y342) y las cinco válidas no pasan de +13,01, con una negativa. La piel y el cuero separan sus valores en el original incluso donde la transición de la copia es ancha. No usar la fila y330 ni el punto inestable y354 del historial como anclas.
- (corrección) **A3:** recuperar la cara de cuero inmediatamente después de la junta (y=336–351), desde tonos propios del cuero y con continuidad a ambos lados del tramo. No añadir una raya oscura, mover el perfil de nuevo ni arrastrar el dedo. Verificar que la lectura se recupera del lado de cuero, sin duplicar la junta.
- **A4:** y=358, 362 y 366 dan contraste del lado receptor sobre el mínimo de 19,83 / 48,41 / 17,17 en el original, 66,61 / 81,62 / 100,00 en 999 y 66,24 / 76,90 / 100,95 en 1001. La diferencia se mantiene al cotejar el pie; empujar el plano receptor no elimina la línea oscura y añadió la panza.
- (corrección) **A4:** integrar el surco excesivo en la cara del cuero en y=358–366 con una transición única, preservando el borde exterior y la piel receptora. No desplazar el contorno, no rehacer el codo entero ni elegir como objetivo el x del mínimo. Validar que la línea pierda peso sin otra banda o abultamiento.

A3/A4/A5/B1/C3/D4/D5 preparadas, sin ejecutar. A1/B4/C4 no superan el control de giros o no tienen nuevo empalme; A2 no separa materiales; B2/C2 mantienen control; B3 sin tramo suficiente; C1 sin ancla nueva; D1/D3 no se recuentan como cambios nuevos; D2 sin empalme superior. No dibujar con siete.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/juntas_a3_a4_999.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/juntas_a3_a4_999.py)
