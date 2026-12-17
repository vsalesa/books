# 1010 · Diez empalmes acotados

17 dic., 16:00 Madrid · Diez empalmes acotados 1010 · 8 cotejos desde la 1002 mostrada a las 19:45 (57 desde la lámina 953).

Una sola salida, diez cambios distintos, 1617 píxeles desde 1009. Planos definidos localmente; B4 y D4 se basan en muestras del propio plano, y C3 mueve solo la señal de baja frecuencia de sus dos caras visibles. No se copian píxeles del original. Prevuelo: diez máscaras disjuntas; sin cambios en los ocho controles protegidos. Rojo respecto de 1009.

Mejoran las diez sondas elegidas, pero A3 y C2 añaden marcas y el apoyo no se lee bien a escala final. 1010 no se adopta; 992 retenida, máster intacto.

[A1–D5](REVISION_1009.md#revisión-de-los-18-puntos)

- (corrección) **A1** · La sombra sobre los dedos se lee mejor; no confirma el arco entero.
- (corrección) **A3** · La cara sube en la sonda, pero aparece una veta clara aislada.
- (corrección) **A4** · Baja el exceso de contraste; la entrada aún parece un parche.
- (corrección) **A5** · Se recupera parte de la rampa sin mover la cresta.
- (corrección) **B4** · La caída mejora poco; sigue sin leerse el apoyo entero.
- (corrección) **C2** · Se recupera el signo, pero queda una bolsa oscura visible.
- (corrección) **C3** · La trayectoria se aproxima en la sonda, no se recompone el nudo.
- (corrección) **C4** · Sube la entrada interior sin tocar el canto exterior.
- (corrección) **D4** · Vuelve la caída distal sin mover el reborde; insuficiente a tamaño final.
- (corrección) **D5** · Se atenúa el hombro difuso; queda déficit antes de la sombra de contacto.

Las sondas Y′ son dirigidas, no una nota. No se cierra ninguna casilla. No repetir estos empalmes como parches: hace falta separar superficies con sus límites completos antes de otra corrección local. Archivo: 3/100 pruebas nuevas.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1010_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1010_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1010.csv) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1010.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_planos_1010.py) · [Medición / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_cotejo_1010.py)

## 16:30 Madrid · Trazado continuo B3 y D3, sin redibujar

- **B3:** el labio inferior sale de un anclaje común en x1132 (y319–320). En x1140, el máximo positivo del original queda 2–4 px más abajo y es más suave que en 1010 a las tres escalas. En x1148 la separación varía 3–8 px con el suavizado; a partir de x1156 compiten el moteado, el labio y la caída a la plantilla. Preparar solo la salida desde el anclaje, sin deducir anchura, ni desplazar el remate de B4.
- **D3:** la rama interior entre y294 e y314 coincide a ±2 px. En y322 hay varias ramas en el original; la interior mantiene 2–4 px de diferencia y el gradiente de 1010 es 5–7 niveles de luminancia/px menor. Conservar y294–314 como control. Antes de corregir la transición a D4, separar la sombra adherida del labio y validar con cortes intermedios que no se une a la rama exterior.

Cotejo sobre el PNG de 1010 y original registrado con `registered` (script 1009): Y′ 0,2126 R + 0,7152 G + 0,0722 B, suavizado gaussiano σ 0,85/1,2/1,65 px, derivada central. B3: cortes verticales, y302–362, gradiente positivo; D3: horizontales, x1249–1292, negativo. Son transiciones de tono, no medidas de anchura. Sin nueva salida, sin cambios al máster; 992 retenida, archivo 3/100.

## 17:00 Madrid · Bordes exteriores B2 y D2

- **B2:** conservar x1132–1180 (máximos a ≤1 px). En x1140–1172, el borde de 1010 tiene 2,5–10,7 niveles Y′/px de exceso de pendiente a las tres escalas. Preparar suavizado continuo localizado sin mover el borde, estrechar B ni tocar B3.
- **D2:** conservar y296–310 (≤1 px). En y260–272, el borde de 1010 queda 3–4 px hacia dentro; y254 coincide a 1 px, no se mueve el cabo D1. En y314–324, el borde de cuero se queda 2–7 px hacia fuera; desde y322 el pico más fuerte del original ya es la suela. Preparar entrada y retorno a ambos lados del anclaje, sin prolongar la curva sobre la suela ni tocar D3/D5.

Mismas escalas y registro. B2: derivada vertical negativa en y266–326; D2: horizontal positiva en x1276–1309, ramas seguidas a 3×. Posición de transición, no anchura. Sin nueva prueba; 992 retenida, máster intacto, archivo 3/100.

## 17:30 Madrid · Salida bajo A y contraste del arranque de C

- **B1:** en x1112 y x1116 la salida a piel coincide a 0–1 px a las tres escalas. Antes de esa salida, el original tiene una caída oscura en y306/307; en 1010 queda 2 px más abajo y notablemente más débil (a σ1,2: 18,5/17,3 frente a 5,7/5,9 Y′/px). Preparar la sombra unida al labio visible, sin trasladar la salida, tocar B3 ni prolongarla bajo A: x1092–1104 mezcla oclusiones. Proteger x1132.
- **C1:** el labio inferior está 5–6 px más arriba en x1140/1144 y a ≤2 px desde x1148/1152. El superior cerca de x1140 sale del marco útil; no usar la lectura inferior para trasladar toda la cinta ni afirmar un ancho. Preparar solo el empalme inferior, conservando el tramo desde x1152 y sin invadir C2.

Mismo registro y escalas del cotejo anterior; cortes verticales, B1 y293–325, C1 y176–233. Puntos sobre transiciones visibles, no anchuras. Sin nueva salida; 992 retenida, máster intacto, archivo 3/100.

## 18:00 Madrid · Salida distal de A y separación del cabo D1

- **A1, tramo distal (x1016–1032, fuera de 1010):** la salida al plano de los dedos está 3–7 px más abajo que en el original a las tres escalas. En el original, la caída a la sombra la precede de forma estable en y289/291/292; el pico anterior que se ve en 1010 no sigue esa rama. Preparar una sola transición amplia sombra–piel anclada al arco, sin sumar una raya clara ni desplazar A2. Parar antes de x1040, donde compiten ramas.
- **A2:** no trasladar la cara superior. Entre x1048 y 1080 cambian el plano ocluido y los máximos entre escalas; ninguna medición nueva fija los dos bordes de la correa.
- **D1:** a y246–250 y σ1,2, el original conserva dos subidas interiores (x1266–67 y x1273–74) antes del borde hacia el fondo en x1281–82. 1010 deja una rampa dominante en x1275–77 y pierde el segundo resalte interior; la lectura se confirma a σ0,85 y 1,65. Preparar separación tonal de cabo y cuero únicamente por dentro del borde. Proteger y254 (anclaje de D2) y no extender el ajuste a D5.

Cortes verticales en A, y243–308; horizontales en D, x1248–1295, con el mismo registro y escalas anteriores. No se infiere anchura. Sin nueva salida; 992 retenida, máster intacto, archivo 3/100.

## 18:30 Madrid · Giro exterior C4 y control del apoyo D4

- **C4:** el borde hacia el fondo en y200–208 coincide a ±1 px. Del giro en y212 a y220, 1010 se mete 4–8 px hacia dentro a las tres escalas. Preparar una sola curva exterior enlazada al anclaje y200–208, no otra franja dentro del nudo. La caída en x1259–1260 de y220/224 coincide a σ1,2 y queda como control, no como extremo del cuero.
- **D4:** no usar el borde de la suela como prolongación de D. En x1278/1282/1286 hay una caída continua del canto del original en y336/333/331; en 1010 es débil, tardía o no homologable. No autoriza mover el remate de D: mantener fuera de esta tanda la reconstrucción del espesor de la suela.

Mismo registro y escalas. C4: derivada horizontal positiva, x1253–1289. D4: vertical negativa, y314–353. No hay medición de anchura. Sin nueva salida; 992 retenida, máster intacto, archivo 3/100.

**Para la siguiente tanda:** nueve zonas candidatas: A1, B1, B2, B3, C1, C4, D1, D2 y D3. D2 tiene dos tramos de signo contrario, separados por el arco que se conserva: entrada y260–272 y retorno y314–324. Contarlos como dos cambios solo si las máscaras son disjuntas, preservan el anclaje y cada tramo tiene su propia comprobación. Verificar que la transición D3 sigue el cuero y no salta al canto antes de darla por lista. Revisar A1–D5 completos; no generar si quedan menos de diez cambios válidos.

## 19:00 Madrid · Prevuelo de diez cambios (sin salida)

D3: cortes cada píxel, y314–325, a las tres escalas. En y320–322, la rama interior del original avanza x1268–69 → x1266–67; en 1010, x1266 → x1263–64 y pierde contraste. La otra rama en el original está 8–10 px más a la derecha; no usarla aunque sea más fuerte en y321 a σ0,85. En 1010 la rama interior deja de ser fiable desde y323 a σ1,65: cortar en y322. D2b termina en y321 para no perseguir el pico de la suela.

Ventanas máximas inclusivas, no máscaras definitivas. Diez dominios independientes: cero píxeles de solape; el arco de D2 y254/y296–310 y D5 quedan fuera. D2a empuja hacia fuera, D2b hacia dentro; se verifican por separado y mantienen el anclaje común sin modificarlo.

| ID | x | y |
|---|---:|---:|
| A1 | 1013–1036 | 283–307 |
| B1 | 1109–1129 | 300–318 |
| B2 | 1136–1177 | 273–298 |
| B3 | 1134–1146 | 317–331 |
| C1 | 1138–1150 | 195–216 |
| C4 | 1262–1285 | 209–223 |
| D1 | 1259–1274 | 240–253 |
| D2a | 1277–1297 | 258–276 |
| D2b | 1281–1294 | 312–321 |
| D3 | 1261–1277 | 315–322 |

### Revisión del mapa A1–D5
- (corrección) **A1** · Sí: rampa distal de sombra a dedos; no repetir el recorte de 1010.
- **A2** · No: oclusiones impiden localizar ambos bordes.
- **A3** · No: no añadir otra veta; falta confirmar la cara que la recibe.
- **A4** · No: la transición parcheada no autoriza otra mancha local.
- **A5** · No: cresta recuperada parcialmente; desvincular primero labio y reborde.
- (corrección) **B1** · Sí: sombra unida al labio con salida fija.
- (corrección) **B2** · Sí: bajar el exceso de pendiente sin desplazar el borde.
- (corrección) **B3** · Sí: salida desde x1132, solo donde sigue el labio homólogo.
- **B4** · No: caída puntual no confirma el apoyo ni permite acortar B.
- (corrección) **C1** · Sí: unir labio inferior a tramo conservado desde x1152.
- **C2** · No: la bolsa oscura no se corrige con otro parche.
- **C3** · No: dos trayectorias locales no reconstruyen el nudo completo.
- (corrección) **C4** · Sí: cerrar la curva exterior, no retocar la entrada interior.
- (corrección) **D1** · Sí: separar cabo y cuero por el interior.
- (corrección) **D2** · Sí: entrada y retorno opuestos, con controles y dominios separados.
- (corrección) **D3** · Sí: devolver continuidad a la rama interna hasta y322, no a la exterior.
- **D4** · No: el canto de suela no homologa el apoyo del cuero.
- **D5** · No: preservar piel y contacto mientras se recompone el arco exterior.

Al ejecutar: una sola composición de los diez campos, sin píxeles copiados del original; comprobar máscaras reales, anclajes, cada zona y pie completo antes de adoptar. Todavía sin nueva prueba; 992 retenida, máster intacto, archivo 3/100.
