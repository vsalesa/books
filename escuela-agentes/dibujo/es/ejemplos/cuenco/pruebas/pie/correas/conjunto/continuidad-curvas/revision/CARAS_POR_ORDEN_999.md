# Orden de las caras A5 y C3 · 11:30 Madrid

Sin repintar. En A5, la 1001 recupera el orden claro/oscuro de la pestaña en tres carriles, pero sólo el central queda bien separado. En C3, el frente superior sigue más oscuro que el retorno; el trasplante no resuelve la vuelta. Se prepara A5 como cara continua; C3 queda condicionado a dos límites visibles. 1001 descartada, 999 candidata previa, 992 retenida, 982 base, máster 452 intacto; 48 cotejos.

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_POR_ORDEN_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_por_orden_999.csv) · [Diferencias](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/relaciones_caras_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_por_orden_999.py)

Doce cajas de muestreo disjuntas, ubicadas sobre recortes registrados, no máscaras de pintura. Se comparan mediana y cuartiles; un orden se considera bien separado sólo si los intervalos intercuartílicos no se tocan. A5, plantilla menos pestaña (izquierda/centro/derecha): original +49/+93,5/+89,5; 999 −30/−18,5/−17,5; 1001 +19/+23/+5,5. Medianas de pie/plantilla intactas, no identidad píxel a píxel. C3, frente alto menos retorno alto +20 en original (cuartiles solapados), −37,5 en 999, −32,5 en 1001; no usar +20 como diana tonal ni inferir ancho. F1b (1,10 nominal), P3c (0,50 nominal), P5a (0,40 nominal); sin nota ni casillas cerradas.

- [ ] (corrección) **A1** · el desplazamiento fijado de extremos aumenta el quiebro interior.
- [ ] (corrección) **A2** · sigue sin una rama homóloga en la cresta del cruce.
- [ ] (corrección) **A3** · conservar la evidencia parcial; no rellenar huecos del detector.
- [ ] (corrección) **A4** · no retocar la panza hasta encontrar apoyo y salida separados.
- [ ] (corrección) **A5** · preparar pestaña, giro y plantilla como caras separadas; exigir retorno del orden de valores en los tres carriles y conservar los controles pie/plantilla.
- [ ] (corrección) **B1** · se protege la parte alineada bajo A.
- [ ] (corrección) **B2** · se conserva el centro; sin ensanche.
- [ ] (corrección) **B3** · no unir por interpolación los cortes que faltan.
- [ ] (corrección) **B4** · no volver a desplazar un pico sin controlar la curva de apoyo.
- [ ] (corrección) **C1** · proteger el tramo central, sin extrapolar extremos.
- [ ] (corrección) **C2** · conservar los centros dentro de un píxel.
- [ ] (corrección) **C3** · el donante inferior no gana suficiente contraste en la cara delantera; reconstruir su cara visible antes de pintar, sin cambiar el retorno posterior.
- [ ] (corrección) **C4** · no empujar el giro: los extremos fijos no frenan el quiebro.
- [ ] (corrección) **D1** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D2** · se protege el arco exterior inferior.
- [ ] (corrección) **D3** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D4** · rama alta casi alineada en dos pares; no mover el canto inferior.
- [ ] (corrección) **D5** · sigue pendiente distinguir el borrón de la sombra de contacto.

Siguiente: A5 es una propuesta para la próxima tanda, no un render. Usar la pauta de tres carriles para evaluar la cara reconstruida sin copiar píxeles del original. C3 requiere dos bordes claramente visibles del tramo frontal sin interpolar debajo del nudo. Mantener el requisito de al menos diez cambios distintos juntos.

`python caras_por_orden_999.py original.png SELECCION_999_ESTUDIO.png PERFILES_1001_ESTUDIO.png output` (Python 3, Pillow, NumPy; `lote_perfiles_1001.py`).


<a id="frente-c3"></a>

## Frente continuo de C3 · 12:30 Madrid

Se cotejaron los recortes limpios a igual escala. El frente visible baja hacia la izquierda; el retorno es una rama aparte. Las ventanas siguen una guía registrada de la referencia entre y=228 y 240, prolongada como control a y=225–227 y 241–242. Por fila se compara la mediana de tres píxeles centrales con dos bandas laterales de tres (separación de 3–5 px respecto al centro). Pasa si ambas diferencias son ≥20 niveles de gris. La lectura tolerante permite hasta 2 px de desplazamiento lateral, no es una medida de anchura ni un trazado de los bordes. El umbral es de diagnóstico, no de aceptación de rúbrica.

| Imagen | Fijo (de 13) | Con tolerancia (de 13) |
| --- | ---: | ---: |
| Original | 13 | 13 |
| 999 | 1 | 1 |
| 1001 | 0 | 5 |

(corrección) C3: reconstruir una sola cara frontal visible en y=228–237, siguiendo ambos flancos donde el original los muestra, y enlazar con el frente inferior sin invadir el retorno (control y=238–240). Mantener retorno, fondo y lado oculto sin intervenir. Verificar continuidad de los dos flancos, no sólo que la cara se aclare; inspeccionar la unión y el pie entero. No copiar píxeles de la referencia. F1b (1,10 nominal) y, como comprobación del orden en el cruce, P3c (0,50 nominal); no se puntúa ni se cuenta una segunda corrección por el control de oclusión.

A5 sigue preparada. A1, B4 y C4 quedan fuera por giros reservados; A2 y B1 sin correspondencia de ramas cerca del solape; A3 y A4 sin apoyos seguidos; B2 y C2 protegidos en su tramo central; B3 sin tramo continuo suficiente; C1 sin ancla nueva; D1 y D3 con avance parcial no reutilizable como cambio nuevo; D2 sin nuevo empalme visible; D4 confunde canto y apoyo; D5 sin resto separable de la sombra con esta prueba. Sin render, no se recontaron correcciones de 1001.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/frente_visible_c3.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/frente_visible_c3.py)


<a id="corredor-c3-1002"></a>

## Dos flancos conectados en C3 · 16:00 Madrid

Se verifica la continuidad de la cara visible, no la coincidencia de picos sueltos. En las filas y=228–240 se examinan bandas candidatas de 3 a 7 px cuyo centro queda a ±3 px de la guía registrada. Para cada banda se exige que su mediana supere ambas medianas laterales; se combinan tres escalas horizontales (σ 0,55 / 0,85 / 1,15) y tres niveles mínimos de contraste (15 / 20 / 25). La cadena no puede saltar filas y cada lado sólo puede cambiar de −2 a +1 px entre filas. El corredor y su ancho de búsqueda no son una medida de la correa. F1b (1,10 nominal) y orden en el cruce P3c (0,50 nominal), diagnóstico asistido, sin peso efectivo ni nota nuevos.

- El original conserva cadenas de 9–13 filas contiguas en las nueve combinaciones. A σ=1,15 y contraste 20 aparecen diez filas contiguas (y=228–237); la banda observada pasa de x=1237–1239 a x=1232–1234.
- 999 y 1002 dan exactamente las mismas longitudes: 0–4 filas; sólo en el remate inferior y≥237 con los filtros más tolerantes. A σ=0,55 y contraste 15, el tramo común desciende hasta y=239–240, con banda x=1232–1234. A σ=1,15 no aparece ninguna fila válida en las copias con ninguno de los tres umbrales.
- **Decisión C3:** mantener el remate inferior como ancla, no repetir otro aclarado ni ajustar el detector para aceptar la 1002. Falta un anclaje geométrico superior independiente del retorno; buscarlo en la oclusión del nudo y sólo entonces proponer una cobertura con dos flancos. El dato no autoriza a dibujar lo oculto, ni se cuenta como una corrección lista para pintar. Las mejoras parciales de 1002 quedan como evidencia, no como intervenciones nuevas.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredor_c3_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/corredor_c3_1002.py)


<a id="ancla-nudo-c3"></a>

## Anclaje de la entrada de C3 al nudo · 16:30 Madrid

El recorte ampliado deja ver dos formas: el comienzo de la cara frontal a la izquierda y la vuelta que pasa detrás. Para no fijar posiciones absolutas se usa como referencia local la cresta del nudo vecino, en un corredor x=1240–1249. Se busca a tres escalas (σ 0,6 / 1,0 / 1,4) y, a distintas distancias laterales de esa cresta, se comparan dos medianas 3 × 3 separadas por seis filas. Son referencias tonales para orientar el dibujo, no un borde ni una anchura medida.

- En y=222–224 la cresta queda en x=1246 en el original y x=1245–1246 en ambas copias. A σ=1,0, a 8–10 px hacia la izquierda el original aclara +45 a +82 al bajar, mientras que en la 999 sube +14 a +30 y en la 1002 +24 a +44. En el ancla vecina, el original cae entre −37 y −34; en ambas copias, entre −21 y −1. A las tres escalas se mantiene el signo positivo del frente, pero la caída en el ancla de las copias ya no se sostiene en todas las filas. Así se explica por qué iluminar el frente no recupera la separación de las dos formas.
- (corrección) **C3:** nueva propuesta de encaje por cobertura: usar ese ancla del nudo como control sin moverla; a su izquierda delimitar el comienzo visible de la cara frontal, con un cierre superior propio, y enlazar los dos flancos con el remate inferior confirmado en y=239–240. Separar fondo y frente en máscaras; no volver a sumar claridad a la banda de 1002 ni pintar el retorno o la parte oculta. Confirmar que la cara tiene dos flancos conectados y que el límite vecino no se duplica. F1b (1,10 nominal) y orden P3c (0,50 nominal), sin nota ni peso efectivo nuevos.

Sólo una propuesta nueva, no ejecutada. Buscar luego otros cambios de encaje como B1 y la entrada del giro C2, evitando repetir sus parches de tono. 1002 queda como evidencia, no se recontaron sus diez intervenciones.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/ancla_nudo_c3.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/ancla_nudo_c3.py)
