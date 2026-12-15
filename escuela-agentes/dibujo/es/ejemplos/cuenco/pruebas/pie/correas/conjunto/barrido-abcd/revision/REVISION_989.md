# Perfiles de A a D 989

989 es una prueba: 18 puntos recorridos antes de dibujar, nueve correcciones nuevas y una reversión en una salida (4.345 píxeles frente a 988). Conserva D3 y D5; la 982 y el máster 452 no cambian. Las 18 casillas siguen pendientes.

[Pie entero/rojo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_PIE.jpg) · [A](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_A.jpg) · [B](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_B.jpg) · [C](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_C.jpg) · [D](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_D.jpg) · [Lecturas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/datos/medidas_989.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/scripts/lote_curvas_989.py)

[Mapa numerado A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg)

## Antes de dibujar

- **A1 · ensayo**: arco visible sobre dedos: seguir transición oscura-clara del lado de la piel de x959–986, sin mover el pie.
- **A2 · pendiente**: cresta mezclada con veta; ningún máximo comparable en tres estaciones.
- **A3 · ensayo**: recuperar continuidad de la bajada junto a F1 en y326–351; sin tocar el remate inferior.
- **A4 · ensayo**: trazar el giro exterior visible de A en y337–369; conservar uniones superior e inferior.
- **A5 · pendiente**: se cruzan remate, hueco y suela; en x1058–1078 saltan las transiciones claras.
- **B1 · reversión**: retirar solo los 28 píxeles descartados en 988; la unión en T sigue pendiente.
- **B2 · protegido**: conservar la curva parcial de 987; no repetir el ajuste local.
- **B3 · ensayo**: seguir el tramo inferior x1135–1151 donde se identifica la salida de sombra a piel.
- **B4 · ensayo**: agudizar el giro del contacto en x1192–1207 sin alargar ni acortar B; dejar fija la esquina donde apoya.
- **C1 · ensayo**: curva superior de tobillo: transición negativa comparable en x1162–1202.
- **C2 · ensayo**: continuidad del labio inferior en x1172–1202; máscara distinta de C1.
- **C3 · pendiente**: en el nudo se alternan la arista y el retorno; no se observan dos bordes homólogos.
- **C4 · ensayo**: corregir silueta visible del retorno en x1263–1273, sin prolongarla por detrás del nudo.
- **D1 · pendiente**: no se ve una unión inequívoca entre cabo y cuero en el arranque.
- **D2 · ensayo**: ajustar el arco exterior y el giro conservando tangentes en un tramo más largo que el de 985.
- **D3 · protegido**: conservar la curva interior ensayada en 988; no repetir desplazamiento.
- **D4 · pendiente**: el máximo en x1275 alterna piel/cuero/canto; falta aislar el contacto sin mover toda la suela.
- **D5 · pendiente**: quitar el resto requiere separar piel de sombra de contacto; no repetir aclarado.

## Resultado en una sola salida

- [ ] (corrección) **A1**. Parcial: sube el arco; aún falta la sombra que lo separa de los dedos.
- [ ] (corrección) **A3**. No aceptar: el máximo se acerca, pero el borde sigue difuso y se mueve piel.
- [ ] (corrección) **A4**. Parcial: mejora el giro exterior; conserva el ribete oscuro.
- [ ] (corrección) **B1**. Reversión de 28 píxeles: recupera la 987 en la entrada; el cruce no se da por resuelto.
- [ ] (corrección) **B3**. Parcial: separa un poco la diagonal del doble borde; aún se ve plano.
- [ ] (corrección) **B4**. No aceptar: el claro exterior se acerca, pero el remate todavía parece pegado encima.
- [ ] (corrección) **C1**. Parcial: mejora la trayectoria superior; no resuelve el nudo.
- [ ] (corrección) **C2**. Parcial: se suaviza el borde inferior; todavía falta continuidad hacia el nudo.
- [ ] (corrección) **C4**. No aceptar: falta una lectura válida en x1268 y el remate sigue demasiado recto.
- [ ] (corrección) **D2**. Parcial: giro exterior más continuo; en y279 el desvío baja de 5 a 2 px y en y286 de 4 a 1 px. El extremo alto aún necesita revisión.

No repetir deformaciones locales en A3, B4 ni C4. Separar las capas de piel, cuero y plantilla y comprobar continuidad en los empalmes visibles. Mantener el barrido completo antes de la siguiente ejecución.

Rúbrica: F1b (1,10 nominal) para curvas; P3c (0,50) para el cruce B1; P5a (0,40) para el apoyo B4. Sin nota nueva. CSV: picos orientativos de borde, no dos límites de ancho; huecos indican abstención. Reproducir con el script, original y exportaciones 987 y 988, sin copiar píxeles del original.
