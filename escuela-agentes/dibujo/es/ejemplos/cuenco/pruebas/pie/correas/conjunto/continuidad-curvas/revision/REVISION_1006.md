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
