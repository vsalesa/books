# Diez contornos por material 1006

**17 dic., 04:00 Madrid · Diez contornos por material 1006 · 4 cotejos desde la 1002 mostrada a las 19:45 (53 desde la lámina 953).** 3545 px vs 999. C4 recupera la vuelta continua y A4 suaviza el ribete. A2 deja un halo y C3 pierde el relieve. 1006 descartada; 992 retenida, máster intacto.

[![1006](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MATERIALES_1006_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MATERIALES_1006_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MATERIALES_1006_RECORTES.jpg) · [Mapa previo / Prior map](REVISION_1005.md#remates-a4-a5-c2-c3) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1006.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_mascaras_1006.py) · [A2/A3/C4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_largos_1006.csv) · [B1/B4/D4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/recorridos_b1_b4_d4_1006.csv) · [A4/A5/C2/C3/D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_1006.csv)

**Método.** Se midieron los 18 puntos antes de generar la única salida. Se trazaron fronteras independientes y cada lado se reconstruyó con muestras del mismo material en el control 999, sin copiar pigmento del original ni deformar el recorte. El rojo muestra píxeles cambiados frente a 999. Se protegieron el contacto inferior de B1, la vuelta exterior al cordón de C3 y el recorte D5. La máscara inicial de A2 no tenía soporte de muestras en todo el arco; se amplió el alcance del interpolador antes de guardar ningún dibujo. Los tres juegos de sondas de 1005 se ejecutaron sobre la nueva salida, etiquetada 1006 en los CSV.

- (corrección) **A2:** el arco alto cae en y243 en x1045 como el original, pero con sólo −2,53 frente a −15,68; el recorte muestra un halo sobre el fondo. No válido.
- (corrección) **A3:** la frontera en y343/347/351 mejora a x1064 en las tres estaciones, pero y355 queda en la rama x1055 y el tramo sigue demasiado suave. Parcial.
- (corrección) **A4:** el ribete baja de +33,84 a +26,88 en y352 (original +13,50); aún más oscuro y duro de lo debido. Parcial.
- (corrección) **A5:** en x1069 la salida al apoyo pasa de y398 a y396 (referencia y395), pero la pestaña queda redondeada y borra grano junto a la plantilla. No adoptar.
- (corrección) **B1:** el recorrido de la boca mejora en x1113/1123/1128/1133, pero en x1113 la caída se debilita de −19,78 a −9,34 (referencia −60,57). No recupera cómo se mete debajo de A.
- (corrección) **B4:** en x1193 y x1203, el paso a plantilla cae en y350/348, como el original; se pierde la transición hacia x1213. Parcial.
- (corrección) **C2:** en x1210 el máximo pasa de y227 a y228, pero conserva signo opuesto al original en la sonda de recorrido (+3,50 vs −46,00). No válido.
- (corrección) **C3:** la cara se desplaza a x1228 en y253 (original x1229), pero el relieve se aplana: caída +3,89 frente a +52,30. No válido.
- (corrección) **C4:** el contorno coincide en las seis sondas centrales y215–229 a σ1 y sin desplazamiento, sin el escalón de 1005. Queda contraste excesivo (+41,53 vs +19,42 en y215); evidencia parcial, no integrado.
- (corrección) **D4:** en x1264/x1269 pasa a y329/y329 (referencia y328/y329), pero los cambios de valor son débiles y el apoyo no se separa bien del canto. Parcial.

**No adoptar.** Resolver geometría y material por separado mejoró algunas posiciones, pero el donante de un lado no puede elegirse sólo por su distancia al borde previo: en A2 se remezclaron fondo y piel; en C3 se promediaron los dos cordones. Próxima hipótesis: reconstruir sólo con regiones de material verificadas contra el original (sin calcar pigmento), comprobar su pureza y el contraste de esa cara antes de unirla a otras. Conservar C4 como evidencia, no repetir su silueta. No tocar el máster ni añadir trama.

<a id="donantes-a2-a3-b1-c3"></a>

### Muestras de material separadas · 17 dic., 04:30 Madrid

Se auditaron las muestras de la 1006 frente a ventanas registradas en el original y en 999. Se comparan contrastes relativos, no se copian valores ni se identifican materiales sólo por el tono.

- (corrección) **A2:** separar fondo, piel y cuero antes de rellenar el arco. Los donantes de 1006 en x1050/y247 estiman 181,1 fuera y 171,2 dentro; en x1060/y247 la diferencia se reduce a 4,4. La zona de semillas candidata x1042–1063/y260–271 incluye valores hasta 225 (p90) parecidos a la piel (mediana 223); la cara continua de A en x1072–1082/y284–294 tiene mediana 154. Usar esa cara como muestra separada, el paño x1035–1048/y230–238 como control exterior, y bloquear la piel x1080–1100/y250–265. No ampliar de nuevo el radio de muestreo sobre superficies mezcladas.
- (corrección) **A3:** mantener la alineación lograda en y343–351, pero separar el surco del plano de cuero que le sigue. El surco de 1006 en x1064–1066/y341–353 sube a p10 125,8 (999: 114,6; original: 100,4), aun cuando la cara de cuero más lejos se conserva. Acotar el surco bajo el borde, tomar la piel de x1050–1055 y la cara de cuero de x1072–1077 como donantes separados, y no reabrir la piel ni rehacer la posición ya acercada. Comprobar y355 sin ensanchar el oscuro.
- (corrección) **B1:** mantener los puntos alineados del recorrido, pero devolver una sombra de oclusión diferenciada del plano alto. En ventanas x1122–1131/y301–305 y x1124–1130/y312–315 las medianas de 1006 son 136,5 y 113,0 (separación 23,5); las de la referencia son 166,5 y 115,5 (separación 51,0). La diferencia falla sobre todo en la cara alta. Separar las muestras de cuero, sombra y piel, proteger el límite inferior; no dibujar otra línea ni mover el cruce.
- (corrección) **C3:** separar el frente iluminado del cordón de la vuelta oscura. En x1233/y247 las capas estimadas de 1006 son 155,9 y 147,1; sólo 8,8 de diferencia. Como controles de material, en 999 el frente x1232–1234/y256–263 da mediana 162,5, la sombra derecha x1237–1238/y256–263 da 105,5 y la piel x1242–1245/y245–251 da 187. No promediar estas tres caras. Usar el último tramo no tocado para extender hacia atrás el frente, sin mover el cordón derecho; cotejar la subida y la caída a y247/250/253.

C4 conserva su traza de 1006 sólo como evidencia. No se cuenta como otra corrección hasta que se justifique un ajuste distinto. Sin cambios en la rúbrica.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/donantes_1006.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/donantes_1006.py)

<a id="seis-transiciones-de-material"></a>

### Seis transiciones de material · 17 dic., 05:00 Madrid

- **A4:** en y367 el paso de cuero a receptor es +1,79…+18,77 en el original y +77,60…+94,95 en 1006. El ribete persiste. Reemplazar el surco artificial por la vuelta de la propia cara de cuero (muestra x1107–1110/y351–365), dejando el receptor x1120–1124 y el apoyo y≥374 intactos. No mover el eje del perfil. L5c (0,59 nominal).
- **A5:** en x1069, de y392 a y398, 1006 recupera el signo (+30,74…+41,75 frente a +71,50…+81,45), pero la pestaña queda redondeada y su relleno aplana el grano. Preservar el suelo a partir de y398 y reconstruir sólo la sombra de la pestaña desde la raíz; conservar el punto de contacto que se acercó al original. P5a (0,40 nominal).
- **B4:** en x1206 la subida de 1006 se acerca al original (+44,30…+58,51 frente a +51,99…+71,84), pero en x1213 desaparece (−0,19…+6,87 frente a +59,35…+81,90). Mantener como control x1206 y rehacer la salida x1208–1215 con cuero arriba y una muestra independiente de plantilla abajo. No prolongar la correa ni deslizar el canto. P5a (0,40 nominal).
- **C2:** en x1210 el labio oscuro entre y229–233 cae −46,59…−30,52 en el original; en 1006 aclara +21,19…+33,84. No arrastrar piel debajo de la línea: construir el borde oscuro con cuero, y dejar la recuperación hacia el receptor como plano distinto. Proteger y≥237 y el nudo C3. L5c (0,59 nominal).
- **C4:** conservar la silueta de 1006; esta corrección es sólo de material. En y215 el salto x1274→1280 es +127,45…+137,72 frente a +71,35…+80,81; en y225 ya se solapan parcialmente. Aclarar el flanco interior en y213–221 respetando la curva exterior, controlar y225 y no repetir el injerto de silueta. L5c (0,59 nominal).
- **D4:** en x1264, de y325 a y331, 1006 sólo gana +6,02…+8,20 frente a +54,59…+70,12. En x1269 se repite la pérdida. Separar sombra en la entrada y plataforma de apoyo visible, conservando el canto inferior; validar también x1259 y x1274 para no añadir otra mancha local. P5a (0,40 nominal).

Original y estudio registrados; pares anclados en el mismo sitio con tres escalas y ±1 px. Este es un control de transiciones de material y no de anchuras. A2, A3, B1 y C3 de la auditoría anterior completan una sola ejecución.

- **A1** · Fuera: canto bajo y pliegue sin separar.
- (corrección) **A2** · Separar paño, piel y cuero para quitar el halo.
- (corrección) **A3** · Recuperar el surco sin desplazar el contorno útil.
- (corrección) **A4** · Sustituir el ribete oscuro por el giro de la cara de A.
- (corrección) **A5** · Conservar la plantilla y dar salida a la pestaña en su propio plano.
- (corrección) **B1** · Separar cara alta y sombra de oclusión, sin mover el cruce.
- **B2** · Fuera: preservar la curva y anchura comprobadas.
- **B3** · Fuera: no separar por fuerza canto y sombra.
- (corrección) **B4** · Reconstruir el final del apoyo de B con un plano receptor propio.
- **C1** · Fuera: proteger el canto alto ya alineado.
- (corrección) **C2** · Separar el labio descendente y la recuperación hacia piel.
- (corrección) **C3** · Separar frente del cordón, vuelta oscura y piel.
- (corrección) **C4** · Rebajar el contraste interior de la vuelta, sin alterar su silueta.
- **D1** · Fuera: el cabo aún cambia de rama.
- **D2** · Fuera: preservar arco inferior; no inferir el superior.
- **D3** · Fuera: sin cara visible nueva que justifique un retoque.
- (corrección) **D4** · Separar sombra de contacto y plataforma receptora del talón.
- **D5** · Fuera: el resto del borrón no define otro límite fiable; protegerlo.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/gradientes_material_1006.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/gradientes_material_1006.py)
