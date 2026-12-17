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
