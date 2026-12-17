# Diez encuentros de piel y cuero 1005

**17 dic., 02:00 Madrid · Diez encuentros de piel y cuero 1005 · 3 cotejos desde la 1002 mostrada a las 19:45 (52 desde la lámina 953).** 1760 px vs 999. Una ejecución sobre 999. B1, C2 y el borrón D5 mejoran en recorte; A2 se pasa de contraste y C4 deja un escalón exterior. 1005 descartada; 992 retenida, máster intacto.

[![1005](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1005_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1005_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1005_RECORTES.jpg) · [Mapa previo / Prior map](REVISION_1004.md#flanco-inferior-d5) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1005.csv) · [Sondas / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_caras_1005.py) · [Cotejo / Measurements Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_caras_1005.py)

**Método.** Diez franjas conectadas delimitan la unión entre materiales. Curvas interpoladas entre estaciones y caras del estudio como donantes; se reemplaza el contraste interior y se conserva el grano local. No se pinta con píxeles del original. C4 conserva como control fragmentos del contorno de 1004; D5 conserva píxel a píxel el tramo superior de ese ensayo, pero la intervención nueva se aplica al flanco inferior. El rojo muestra diferencia frente a 999, no mejoría. No se cambian longitud, trama ni normas de anchura.

- (corrección) **A2:** se unió la cresta a su raíz, pero quedó una mancha aislada: contraste 5,89→28,92 frente a 5,70 en el original.
- (corrección) **A3:** se elimina la subida secundaria de 1004 (21,56→0,00 en y346; referencia 3,23); el surco ahora aparece como mancha oscura aislada.
- (corrección) **A5:** pestaña más baja en tono hacia el remate (−35,43→−18,40; referencia +38,26); sigue sin leerse conectada.
- (corrección) **B1:** la entrada de cuero gana separación (15,09→33,42; referencia 46,63); parcial.
- (corrección) **B4:** transición a la plantilla más suave en la sonda (1,72→1,99; referencia 2,95); el conjunto sigue sin perfilar el canto.
- (corrección) **C2:** el labio recupera contraste (12,63→28,28; referencia 30,63), pero su extremo queda cuadrado. Parcial.
- (corrección) **C3:** cresta x1233→1231 en y247 (referencia x1230) y caída a la derecha 7,43→50,98 (referencia 41,98); el empalme deja un corte visible.
- (corrección) **C4:** baja la junta interna (43,43→1,15; referencia 10,99), pero el exterior forma un escalón. Fallo de silueta.
- (corrección) **D4:** entrada −15,56→+15,14 (referencia +19,80); se forma un punto oscuro que corta la continuidad del apoyo.
- (corrección) **D5:** el flanco inferior de piel pasa de −4,04 a +6,22 en y274 (referencia +10,13). El núcleo de sombra y la mejora alta de 1004 quedan intactos; el borrón aún no está resuelto en el pie entero.

**No adoptar.** Los mejores valores locales no compensan el escalón de C4 ni las manchas de A2/A3/D4. No repetir estos empalmes cortos ni seguir subiendo contraste. Próxima hipótesis: calcar *sólo los límites geométricos medibles* de caras completas con varios anclajes y omisiones, comprobar continuidad y orden de material a escala final antes de colorearlas con pigmento del estudio. Dejar los hilos para después. Sin cambio en rúbrica ni máster.

<a id="perfiles-largos-a2-a3-c4"></a>

### Tres perfiles continuos · 17 dic., 02:30 Madrid

- (corrección) **A2:** recuperar la silueta de cuero sobre el fondo, no oscurecer otra vez x1049–1059. En x1045 el perfil superior original cae en y243 en los nueve cortes (−20,3 a −10,6); 999 y 1005 saltan entre y240–247 con −6,1 a −0,7. En x1055, 1005 acaba en y244–245, fuera de y241–243 del original. Trazar la cara visible completa entre x1040 y x1075: anclar y245–247, y243, y239–241, y241–243, y249–251 e y256–258 a lo largo del arco. No usar la caída inferior como canto; conservar la oclusión inferior hasta identificarla.
- (corrección) **A3:** reconstruir una separación continua piel–cuero y no una sombra aislada. Original: x1060–1061 en y331, x1064–1065 en y347 y x1065–1066 en y359. 1005 se queda en x1055–1056 en y347 y x1054 en y359, aunque elimine la subida secundaria. Anclar por tramos y331–359, validar puntos intermedios que no fijaron la curva; y339 cambia de pico, así que reservarlo para cotejo de las dos ramas, no tomar el pico más fuerte como ancla. Preservar el apoyo A4.
- (corrección) **C4:** construir todo el perfil visible de la vuelta, sin injertar sólo el tramo central. El original en y215/y219/y225/y229 da x1276–1278 / 1274–1276 / 1273–1274 / 1274–1275. En 1005, la transición luce alineada en y219, pero en y215 se adelanta a x1269–1271 y en y229 vuelve a x1268–1269. La recuperación de la forma debe unir esos extremos antes de aplicar pigmento. El codo en y231 mezcla ramas; reservar ese tramo como control de llegada al cordón y no extrapolar la vuelta a la cara del nudo.

Sondas orientadas al eje más normal de cada tramo, registro deloriginal y tres escalas con ±1 px. Estos picos localizan ramas visibles y no demuestran la anchura del cuero. Siguiente: preparar el resto del mapa y revisar continuidad de las caras con estaciones no usadas para trazarlas. No renderizar hasta reunir diez cambios nuevos.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_largos_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/bordes_largos_1005.py)
