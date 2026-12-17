# Diez planos acotados 1008

**17 dic., 10:00 Madrid · Diez planos acotados 1008 · 6 cotejos desde la 1002 mostrada a las 19:45 (55 desde la lámina 953).** A1 recupera posición pero pierde contraste; C3 queda plano y A5 demasiado oscura. 1008 descartada. 992 retenida, máster intacto.

[![1008](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1008_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1008_PIE.jpg)

[Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1008_RECORTES.jpg) · [Mapa previo: 18 puntos](REVISION_1007.md#revisión-de-los-18-puntos) · [Máscaras](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1008.csv) · [Sondas fijas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1008.csv) · [Trayectoria A1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/a1_1008.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_curvas_1008.py)

Las diez correcciones se ejecutaron una vez, en una sola salida, sobre 999. Se revisó el mapa completo antes de dibujar. La prueba previa comprueba diez máscaras con intersección nula y protege la suela de A5, la sombra de D5, el cabo C3 y el canto C4. Se desplazan solo trayectorias acotadas con interpolación suave y se ajustan planos contiguos sin muestrear pigmento del original. 3.157 píxeles cambian. Rojo frente a 999, no contra el original. A2, los largos y la trama no se tocaron.

- (corrección) **A1:** Contacto x970 y306,5→303,5 (ref. 303); x980 y304→302 (ref. 302), x960 intacto. Pierde contraste: +51,21→+10,37 (ref. +43,70).
- (corrección) **A3:** La vuelta se desplaza localmente sin dibujar un canto nuevo; x1064→1072 sube +5,98→+9,60 (ref. +7,63). Sigue blanda.
- (corrección) **A4:** Ribete inferior +74,79→+51,34 (ref. +9,80); persiste una banda clara.
- (corrección) **A5:** La separación del asiento cambia de signo: −21,50→+12,78 (ref. +77,41); la pestaña queda oscura de más en recorte.
- (corrección) **B4:** El apoyo deja de caer (−20,52→+0,03; ref. +85,11). La salida no se acopla a la plantilla.
- (corrección) **C2:** El labio baja de +51,27 a +12,70, pero el original cae (−35,45). No resuelto.
- (corrección) **C3:** El frente mejora −46,57→−16,42, pero no recupera los dos flancos ni el signo de referencia (+13,78). El centro se lee plano.
- (corrección) **C4:** El giro interior pasa −28,51→−7,40 (ref. +20,10); el canto exterior se conserva, la vuelta no se completa.
- (corrección) **D4:** El paso de luz sube +6,06→+30,09 (ref. +66,94), pero sigue pareciendo un apoyo separado.
- (corrección) **D5:** Flanco de piel −4,27→+1,94 (ref. +5,52); sombra de contacto intacta. Mejora local.

**No adoptar.** Al tamaño del pie no hay mejora global convincente. En A1 acierta la trayectoria pero difumina la transición; no repetir la deformación local de la sombra. Conservar su nueva trayectoria como guía, no su pintura. En C3, el relieve se debe resolver como superposición de caras, no oscureciendo el centro. A5 y D4 deben cotejarse como apoyos independientes con planos receptores protegidos. D5 mejora en tres filas de piel sin mover el contacto. Sin aumento de nota ni integración. Primera prueba nueva después de la carga inicial: **1/100** para el siguiente archivo.

```sh
python lote_curvas_1008.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png out --plan
python lote_curvas_1008.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png out
python recorrido_a1_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png out/PLANOS_1008_ESTUDIO.png | sed 's/^1007,/1008,/' > out/a1_1008.csv
```


## Separación de planos C3 y B4

17 dic / Dec 17 · 10:30 Madrid. Y′ con suavizado σ=0,8 px sobre el mismo registro. Son máximos tonales y muestras de control, no bordes físicos ni anchuras. 992 retenida, 1008 descartada y máster intacto. Dos candidatas de al menos diez; el archivo sigue en 1/100.

- **C3 (corrección):** en y232–236, el primer máximo claro está 2–3 px a la derecha y sube solo 12–16 niveles desde el valle, frente a 46–77 en el original. El segundo máximo ya supera el contraste original en dos de esas tres filas; oscurecer todo el valle añadiría contraste también al plano que no lo necesita. Reconstruir la cara delantera como forma continua e independiente, conservando el retorno desde y238; no trasladar todo el nudo ni tocar el cordón que cuelga.
- **B4 (corrección):** en x1190–1205, el máximo de la franja se separa del plano bajo y363–365 por 19–34 niveles en 1008, frente a 41–64 en el original. En x1205 el máximo ya coincide en y352: ahí trabajar la separación de planos sin desplazarlo. En x1210–1215 cambia el signo; no prolongar la intervención sin confirmar que la muestra inferior sigue en el mismo material.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/planos_c3_b4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_planos_c3_b4.py)


## Asiento A5 y vuelta inferior D4

17 dic / Dec 17 · 11:00 Madrid. Y′ con suavizado σ=0,8 sobre el registro vigente. Las ventanas miden relaciones tonales, no anchuras ni el grosor físico. Rúbrica P5a (apoyo, peso nominal 0,40) y L5c (arista tonal, 0,59); aplicadas como comprobaciones, sin puntuar dos veces la misma unión. Mapa estable, no se cambian puntos. 992 retenida, 1008 descartada, máster y archivo intactos (1/100).

- **A5 (corrección):** en x1064–1070 el valle sube al máximo del canto entre 14 y 35 niveles, frente a 100–114 del original. En x1068 coincide el máximo en y400, pero es 23 niveles más bajo y el valle es 53 niveles más claro. No oscurecer toda la correa: reconstruir solo la sombra de contacto entre x1064–1070, con salida progresiva hacia x1072, y separar el canto sin trasladar su trayectoria. x1074–1076 es control de transición, no prolongación de la sombra.
- **D4 (corrección):** el valle avanza aproximadamente 1 px en x1245–1257, pero en x1249/1253 queda 44/31 niveles más claro. El máximo inferior difiere mucho menos (7/16 niveles). La prioridad es dar continuidad al pie del plano superior, no añadir otra banda clara. En x1257 el máximo coincide en y334; úsalo como control de colocación. No extrapolar a x1265 ni tocar D5.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/apoyos_a5_d4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_apoyos_a5_d4.py)


## Contacto A1 y labio C2

17 dic / Dec 17 · 11:30 Madrid. Y′ con suavizado σ=0,8 sobre el registro vigente. Las muestras fijas cuantifican contraste y no identifican un perfil físico. Rúbrica P5a (apoyo, peso nominal 0,40) y L5c (arista tonal, 0,59); sin subir nota. Mismo mapa. 992 retenida, 1008 descartada, máster y archivo intactos (1/100).

- **A1 (corrección):** en x975 y x980 la muestra de sombra queda aproximadamente 37 y 43 niveles más clara que en el original; la muestra receptora queda 16 niveles más clara en x975 y casi igual en x980. Reponer el contraste en dos planos sin arrastrar la piel ni mover la trayectoria que ya recuperó 1008. x970 es control de transición: allí la subida no presenta el mismo déficit. x990 no justifica prolongar la intervención.
- **C2 (corrección):** el contraste y228→y233 en x1206–1212 es positivo en 1008 y negativo en el original. En x1208 el original marca aproximadamente −46 niveles y la 1008 +29; la discrepancia está sobre todo arriba (y228), no en todo el centro. Recuperar la cresta con ancho variable y comprobar el flanco inferior por separado. x1214–1216 es control de transición: no pintar una raya de igual ancho.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contacto_a1_labio_c2.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_contacto_a1_labio_c2.py)


## Salida del flanco A3 y vuelta C4

17 dic / Dec 17 · 12:00 Madrid. Y′ con suavizado σ=0,8 sobre el registro vigente. Las muestras cuantifican contraste, no anchura. F1b (curva, nominal 1,10) y L5c (arista tonal, 0,59); sin subir nota. Mismo mapa. 992 retenida, 1008 descartada, máster y archivo intactos (1/100).

- **A3 (corrección):** en y344–348 ambos valles caen cerca del mismo tramo, pero hay 2 px de diferencia y la subida derecha cae de 45–65 a 10–17 niveles. Recuperar una cara de cuero coherente solo al salir de la sombra, con control izquierdo separado y sin añadir un segundo borde. No trasladar el contorno entero ni prolongar esta hipótesis al tramo superior.
- **C4 (corrección):** en x1264–1266 el estudio concentra la subida al principio de la vuelta; en el original continúa de y221 a y226 (+49/+21 niveles frente a +4/−9). Reconstruir la transición como una cara que gira por dentro, no retocar la silueta. x1268–1274 atraviesa señales claras que no son homólogas y queda fuera de la máscara.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/flanco_a3_vuelta_c4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_flanco_a3_vuelta_c4.py)


## Ribete A4 y hombro de piel D5

17 dic / Dec 17 · 12:30 Madrid. Y′ con suavizado σ=0,8 sobre el mismo registro. A4 compara zonas, no anchuras; D5 mide el resalte respecto a una interpolación y no identifica materiales por brillo. L5c (arista tonal, nominal 0,59) y P5a (apoyo, 0,40), sin subir nota. Reutilizar mapa numerado; antes del próximo dibujo comprobar máscaras disjuntas, extremos protegidos y referencias sobre la base de ejecución. 992 retenida, 1008 descartada, máster y archivo intactos (1/100).

- **A4 (corrección):** el plano derecho mantiene demasiado contraste abajo (y371–375: +16 a +40 niveles frente a −20 a +1). Integrar el tramo terminal inferior con el plano receptor, conservando el giro superior; no añadir otro filo ni oscurecer toda la correa.
- **D5 (corrección):** en el hombro de piel x1260–1264, la corrección anterior deja un resalte aislado en y274 entre y270 y y278 (+9 a +13 niveles frente a +1 a +6). Sustituir ese resalte por una transición de la piel; no repetir el aclarado puntual. Mantener el núcleo de la sombra al cuero y proteger x≥1267. No reinterpretar D5 como D3.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/ribete_a4_hombro_d5.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_ribete_a4_hombro_d5.py)

### Revisión de los 18 puntos

- **A1** · Entra · contacto de dedos sin mover el trazado recuperado.
- **A2** · Fuera · cresta y piel no se separan con anclas comunes.
- **A3** · Entra · flanco derecho al salir de la sombra.
- **A4** · Entra · quitar ribete inferior sin tocar el giro superior.
- **A5** · Entra · contacto localizado bajo A y canto estable.
- **B1** · Fuera · el control en x1116 ya tiene exceso de contraste.
- **B2** · Fuera · conservar anchura proporcional del tramo central.
- **B3** · Fuera · no hay comprobación nueva de ambas tangentes de empalme.
- **B4** · Entra · contacto medible x1190–1205, sin tocar largo.
- **C1** · Fuera · sin nuevo par homólogo para el giro al tobillo.
- **C2** · Entra · cresta visible, sin ensanchar.
- **C3** · Entra · frente superior separado del retorno.
- **C4** · Entra · vuelta interior x1264–1266, silueta protegida.
- **D1** · Fuera · el cruce compartido exige separar primero cuero y cabo.
- **D2** · Fuera · arco inferior ya coincide en las estaciones válidas.
- **D3** · Fuera · no usar señal de piel como borde del cuero.
- **D4** · Entra · continuidad del pie del plano superior.
- **D5** · Entra · transición del hombro de piel, núcleo protegido.
