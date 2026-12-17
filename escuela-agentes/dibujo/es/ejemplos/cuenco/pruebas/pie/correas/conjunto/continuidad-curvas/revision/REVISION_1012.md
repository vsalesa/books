# 1012 · Diez uniones de superficie 1012

17 dic., 22:30 Madrid · Diez uniones de superficie 1012 · 10 cotejos desde la 1002 mostrada a las 19:45 (59 desde la lámina 953).

Una sola salida, 1.835 píxeles frente a 1011, diez máscaras disjuntas y siete controles intactos. Niveles propios del estudio y una sola cobertura en C4; sin copiar píxeles del original. Sondas Y′ a σ1,2.

Bajan el halo de A1 y el borrón de D5 en el recorte, pero A3 gana una costura oscura y C4 un borde duro. 1012 no se adopta; 992 retenida, máster intacto.

- (corrección) **A1** · 205,7 frente a 224,4 (original 200,9); baja el halo, queda un filo claro.
- (corrección) **A3** · Oscurece piel en lugar de devolver relieve al cuero; deja una costura oscura.
- (corrección) **A4** · La pendiente baja 24,7→12,4 (original 2,3) sin mover el borde.
- (corrección) **A5** · La sombra sobrepasa el original: 75,4 frente a 87,3.
- (corrección) **B1** · La piel baja a 181,5 desde 211,4 (original 186,8); el labio no cambia.
- (corrección) **C2** · La caída vuelve en la sonda (109,6 frente a 111,9); el recorte aún parece un parche.
- (corrección) **C3** · Vuelve parte de la oclusión (102,7 frente a 97,4); el nudo completo sigue plano.
- (corrección) **C4** · Se debilita el borde viejo (18,8→5,6), pero el exterior sobrepasa el original (29,4 frente a 16,9).
- (corrección) **D4** · La cara receptora sube a 172,6 (original 178,7); no basta para definir todo el apoyo.
- (corrección) **D5** · La piel llega a 209,0 (original 210,7); conserva la sombra de contacto, queda un reborde difuso.

Antes de una nueva salida, resolver identificación de materiales en A3 y ajustar la transición completa de C4, no su máximo. No se cierra ninguna casilla. Archivo: 5/100 pruebas nuevas.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1012_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1012_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1012.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_superficies_1012.py)

## Mapa revisado antes de dibujar

- (corrección) **A1** · Sí: contener el exceso de luz del plano de piel.
- **A2** · No: no están confirmados los dos bordes.
- (corrección) **A3** · Sí: restaurar sombra continua en el labio inferior.
- (corrección) **A4** · Sí: suavizar el límite cuero–piel sin moverlo.
- (corrección) **A5** · Sí: recuperar contacto y conservar el reborde.
- (corrección) **B1** · Sí: oscurecer el plano receptor, no el cuero.
- **B2** · No: conservar el perfil suavizado de 1011.
- **B3** · No: conservar el avance local y no prolongar un labio ambiguo.
- **B4** · No: no están separados los dos planos del apoyo.
- **C1** · No: falta resolver el borde superior; no repetir el transporte.
- (corrección) **C2** · Sí: reconstruir caída inferior sin tocar la bolsa superior.
- (corrección) **C3** · Sí: recuperar oclusión entre caras visibles.
- (corrección) **C4** · Sí: sustituir un único límite entre cuero y fondo.
- **D1** · No: falta confirmar ambas ramas del cabo.
- **D2** · No: conservar anclaje y no repetir los dos desplazamientos de 1011.
- **D3** · No: no oscurecer una rama cuya pertenencia aún es dudosa.
- (corrección) **D4** · Sí: unir la cara receptora, sin tocar el canto exterior.
- (corrección) **D5** · Sí: recuperar el plano de piel sin tocar la sombra de contacto.

## 23:00 Madrid · Comparación con la 992, no con la última descartada

Volví a comparar el original registrado, la 992 limpia y la 1012 a escala de pie. En 1012 se acumulan una junta oscura en A3 y una marca dura junto al nudo que no están en la 992. **La siguiente tanda partirá de 992**, no de otra descartada. Las mejoras locales orientan los objetivos, pero no se arrastran máscaras completas ni se incorporan al máster.

Medianas de Y′ (estudio menos original), σ1,2. Las ventanas incluyen más de un plano: son diagnóstico, no receta de oscurecer o aclarar todo.

| ID | x | y | Δ Y′ 992 | Δ Y′ 1012 |
|---|---:|---:|---:|---:|
| A1 | 1006–1043 | 283–317 | +13.9 | +11.9 |
| A3 | 1047–1083 | 322–370 | −25.5 | −17.6 |
| A4 | 1098–1135 | 347–382 | +16.0 | +12.9 |
| B4 | 1180–1240 | 329–368 | +6.6 | +5.9 |
| C3 | 1225–1255 | 220–249 | +5.9 | +3.9 |
| C4 | 1259–1289 | 200–231 | +6.2 | +4.2 |
| D4 | 1246–1286 | 322–350 | +30.4 | +21.9 |
| D5 | 1251–1265 | 263–284 | −22.2 | −9.1 |

- **A3:** la mediana mejora, pero el pie entero empeora al crear una junta oscura. Rechazar la máscara; primero separar labio, sombra y piel.
- **C4:** el error horizontal medio baja 7,0→4,7 Y′/px a σ1,2, pero el borde duro sigue visible. Conservar como objetivo la curva y medir por separado el perfil de transición.
- **D5:** baja el sesgo tonal, pero el error vertical de gradiente sube 1,7→2,7 Y′/px (también empeora a σ0,85/1,65). Conservar el objetivo de tono, no el perímetro de la máscara.
- **D4/B4:** queda un desacople de superficies aun donde mejora la mediana. Medir su plano receptor y el canto por separado antes de tocar los remates.

Sin nueva prueba ni cambio de rúbrica. 992 retenida, máster intacto, archivo 5/100.

## 23:30 Madrid · A3 y C4 medidos sobre la 992 limpia

- **A3:** en y348 (σ1,2), las bandas x1055–1058 / x1062–1065 / x1067–1070 / x1074–1078 dan 220 / 162 / 117 / 152 en el original y 149 / 127 / 135 / 148 en 992. En y348–356 la cara de piel está mucho más oscura y la hendidura ya es más clara que la referencia, con el mismo signo a tres escalas. Preparar un giro de piel a sombra y labio con ambos flancos como restricciones; no oscurecer otra vez x1062 ni tocar y332–336 con la misma máscara.
- **C4:** un ajuste robusto a toda la transición (mediana de 3 filas, x1265–1284) separa posición y dureza. En y224, el centro está en x1272,7 frente a x1267,0 de 992, con rampas 10–90 % de 4,5 y 4,2 px a σ1,2: ahí hace falta reposicionar, no endurecer. En y212–216 el ajuste del original tiene residuo mediano 5–6 Y′ y una rampa aparente ancha; el propio perfil contiene otra transición. No unir ambos tramos en una sola rampa. Usar y204 como anclaje y y224/226 como validación del retorno.

A3: medianas de tres filas y bandas x inclusivas. C4: nivel izquierdo + salto × logística, ajuste soft-L1, centro x y rampa 10–90 %, a σ0,85/1,2/1,65. La rampa describe la transición tonal, no la anchura del cuero. Dos correcciones candidatas, sin nueva prueba; 992 retenida, máster intacto, archivo 5/100.

## 18 dic., 00:00 Madrid · Tres contactos separados sobre 992

- **A1 (corrección):** recuperar el giro del contacto en x1024–1032, no desplazar toda la correa. En x1032, y294/303/309: original 103/202/200, 992 147/141/233. El valle es débil, la salida tarda y el pie queda demasiado claro; reconstruir el giro como una sola transición, validando x1024 y sin extenderlo a x1040.
- **B4 (corrección):** recuperar la cara receptora bajo el remate sin alargar B. En x1204, y351/357: 161/153 frente a 107/136. Acotar a x1196–1212 y al arranque del plano; no prolongar la intervención al canto ni a x1220, donde y351 ya coincide (155/157).
- **D4 (corrección):** reponer el relieve del apoyo anterior al canto. En x1254 y335 y x1266 y332: 183/188 frente a 152/155; en x1272 y332 ya se invierte (165/172). Dejar x1272 de control y excluir el canto brillante de y344 en adelante del mismo ajuste.
- **D5:** el déficit no se limita al borrón: x1260 y267/275/283 da 206/211/217 frente a 171/184/187. Excluido por ahora: aclarar todo el tramo repetiría el error de tratar una diferencia amplia como una mancha aislada. Separar el campo suave de piel del residuo local, sin mover D.

Y′ a σ1,2, mediana de tres columnas contiguas; se comprobaron también σ0,85 y σ1,65 y los recortes del original registrado y 992 a igual escala. A1, B4 y D4 se suman a A3 y C4: cinco candidatos, sin repintar. 992 retenida, 1012 sigue siendo el último cotejo, máster intacto, archivo 5/100.

## 18 dic., 00:30 Madrid · Cuatro transiciones más en 992

- **A5 (corrección):** recuperar el hueco justo antes del canto, no oscurecer el canto. En x1066, y394/400: original 94/184, 992 166/159; x1070 confirma ambos signos. Ajustar el hueco y su transición sin tocar y403, donde ambas lecturas vuelven a acercarse.
- **B1 (corrección):** suavizar la salida hacia la piel en x1116–1120. En x1120, y311→314: 117→133 frente a 121→168. Conservar el arranque en y311 y verificar y320 (207/215); no bajar toda la zona.
- **C2 (corrección):** recuperar el giro de la cara justo debajo de la doblez. El mínimo del original baja de y232 en x1210 a y235 en x1214; en esos puntos da 117/97 frente a 149/162. Delimitar esa diagonal y mantener el flanco alto en x1210 y229; no pintar un bolsillo horizontal.
- **C3 (corrección):** recuperar el relieve al salir del cruce. En y237, x1239/1245/1254: 161/94/138 frente a 136/131/138. Reconstruir el giro claro→oscuro sin ampliar la correa y mantener x1254 como control hacia el retorno.
- **A4:** excluida por ahora. La línea oscura de 992 no tiene una transición homóloga estable: y363 da −25 Y′ respecto al original en x1113 y +34 en x1117, pero en y369 da +1 y +56. Separar borde y plano receptor antes de suavizar la línea.

Y′ a σ1,2, mediana de tres columnas para A5/B1/C2 y de tres filas para C3/A4, con control de signo a σ0,85/1,65 y cotejo visual. Nueve cambios candidatos en total, ninguno ejecutado. Revisar el mapa completo y añadir el décimo solo con evidencia independiente. 992 retenida, último cotejo 1012, máster intacto, archivo 5/100.
