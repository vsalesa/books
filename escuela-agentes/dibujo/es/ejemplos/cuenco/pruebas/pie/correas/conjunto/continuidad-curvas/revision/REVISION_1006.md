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
