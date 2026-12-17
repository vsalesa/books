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

<a id="recorridos-b1-b4-d4"></a>

### Cruce B1 y apoyos B4/D4 · 17 dic., 03:00 Madrid

- (corrección) **B1:** prolongar la juntura alta del cuero hasta x1133, sin mover el límite inferior que revela la piel ni estrechar la correa. En x1113 1005 acerca la caída a y307 (original y306), pero en x1128 queda en y306 en nueve de nueve cortes (original y309–312) y en x1133 cae casi sin contraste. Usar el recorrido x1113/y306 → x1123/y309 → x1133/y313–314; x1118 es un control de rama, no un ancla única. El límite inferior en x1118 ya coincide en y314–315 y se protege. P3c (0,50 nominal).
- (corrección) **B4:** reconstruir el plano receptor continuo entre x1193 y x1213. El original centra el paso a plantilla en y350 → 348–349 → 346–347 (x1193/1203/1213). 1005 oscila entre y353–354, y346–347 e y352–353: el tramo central corrige y se pasa sin unir los dos extremos. No perseguir el cambio de rama en x1218 ni mover el canto de la suela. P5a (0,40 nominal).
- (corrección) **D4:** seguir todo el apoyo del talón, no un punto oscuro en la entrada. En x1264 el original sube a la cara receptora en y328–329, +49,0 a +59,9 entre las dos muestras; 1005 en y331 y sólo +9,0 a +12,4. Anclas x1249/y332–334, x1259/y329–330, x1269/y328–329 y x1274/y327–328; conservar borde exterior y validar en x1254 y x1264 para que no reaparezca la mancha. P5a (0,40 nominal).

Original registrado y cotejo sobre 999/1005, con traslaciones laterales de 1 px y tres escalas. Los máximos de estas sondas indican cambios de plano, no anchuras. Seis puntos preparados: A2, A3, B1, B4, C4 y D4. Siguiente: delimitar A5, C2, C3 y el residuo D5 sin deshacer las zonas parcialmente útiles.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/recorridos_b1_b4_d4_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/recorridos_b1_b4_d4_1005.py)

<a id="remates-a4-a5-c2-c3"></a>

### Remates A4/A5/C2/C3 · 17 dic., 03:30 Madrid

- **A4:** en y352 el perfil casi coincide (x1116–1117 en original, x1117 en 999 y 1005), pero la subida es +7,6 a +21,9 frente a +24,7 a +42,3. En y368 el original baja a +3,0…+6,5 mientras 1005 conserva +23,2…+36,4. Preparar una sola transición más abierta desde y352 al apoyo en y372, no oscurecer otra línea ni desplazar ambos bordes. Los máximos de y356–360 cambian de rama en el original; se usan como control de tono, no como ancla. L5c (0,59 nominal).
- **A5:** en x1066 y x1069 el apoyo original vuelve a aclarar en y395–398, con subida +18,2…+27,5; 1005 llega a sólo +4,1…+8,5 y +2,5…+7,8, respectivamente. La salida tiene que llegar al apoyo, no parar en y394. Mantener el borde largo de la plantilla y y≥399 fuera de la cara de cuero. P5a (0,40 nominal).
- **C2:** en x1210 sigue perdida la bajada de y231–232; el original cae entre −51,3 y −33,9, pero 1005 sólo mide −2,4 a +1,7 en su máximo y227. Trazar el borde bajo de x1195 a x1210 enlazando con el giro de C3 sin tocarlo; validar la salida en x1215 sin saltar de rama. L5c (0,59 nominal).
- **C3:** 1005 alinea la cresta en y247, pero en y250 se divide entre x1228 y x1233 (original x1230) y en y253 vuelve a x1233 (original x1229). Resolver el frente como una cara entre y241 y y256; y250 queda como comprobación independiente. No pintar el ramal x≥1241. P3c (0,50 nominal).
- **D5:** en y274 el intervalo de 1005 se solapa con el del original y en y279 ya se solapan 999, 1005 y original. En y282 aún hay diferencia entre sondas pero no define otro borde fiable. Se excluye de la tanda en vez de cambiar dos veces el mismo borrón.

Repaso completo para una sola ejecución. No repintar cada punto por separado. Sin dibujo nuevo, 1005 descartada, 992 retenida, máster intacto.

- **A1** · Fuera: canto bajo y pliegue sin separar.
- (corrección) **A2** · Dibujar el contorno omitido de la cresta sobre fondo, sin mancha.
- (corrección) **A3** · Reconstruir el contacto piel–cuero completo y comprobar estaciones nuevas.
- (corrección) **A4** · Sustituir el ribete oscuro de todo el retorno por una transición de planos.
- (corrección) **A5** · Unir la pestaña con su apoyo real, sin prolongarla al canto.
- (corrección) **B1** · Continuar la unión de cuero hasta x1133, sin mover el límite inferior.
- **B2** · Fuera: mantener anchura y curva medidas.
- **B3** · Fuera: no separar por fuerza sombra y canto ambiguos.
- (corrección) **B4** · Reconstruir el plano receptor continuo hasta x1213.
- **C1** · Fuera: conservar borde alto ya alineado.
- (corrección) **C2** · Reconstruir el labio completo hasta x1210 en vez de cortarlo.
- (corrección) **C3** · Hacer continua la cara frontal del cordón entre y241 y y256.
- (corrección) **C4** · Reconstruir el retorno entero antes de colorear; no injertar el centro.
- **D1** · Fuera: el cabo sigue cambiando de rama.
- **D2** · Fuera: mantener arco inferior; no inferir el superior.
- **D3** · Fuera: sin cara visible nueva que justifique otro retoque.
- (corrección) **D4** · Unir el apoyo continuo del talón sin mover el canto.
- **D5** · Fuera: mejora local ya comprobada; no hay otro límite fiable para el borrón y no se tocará la sombra.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/remates_1005.py)
