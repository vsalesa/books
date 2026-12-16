# Una sola cara de A, encaje de B y piel del Aquiles 998

Repasados los 18 puntos. A4, B1 y D5 juntos en una sola salida: 2.554 píxeles desde 992, 60 en D5. Se elimina el doble ribete de la 997, B entra bajo A con más continuidad y se atenúa el borrón. El encaje y la sombra aún no coinciden con el original. 998 candidata, no incorporada; 992 retenida, 982 base, máster 452 intacto. 45 cotejos desde la lámina 953.

B se recompone primero. A usa un mapa continuo y monótono de la cara visible, que reemplaza el borde y cubre B; las zonas de trabajo se cruzan en 183 posiciones discretas, frente a cero píxeles de solape de los cambios en 997 (no son medidas de contacto físico). D5 se interpola en el plano de piel preexistente, a lo largo de la diagonal del apoyo, sin aclarar toda la zona; x≥1271 queda idéntico aunque un control 3×3 que cruza x1270 cambia 1 valor. No se transfieren píxeles del original. Cotejo limpio, rojo y superposición al 50 %. F1b (1,10 nominal), P3c (0,50), L5c (0,59); rúbrica en 61cc4fd. Diagnóstico asistido, sin nuevo peso efectivo ni nota.

[Pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/JUNTA_998_PIE.jpg) · [A4/B1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/JUNTA_998_AB.jpg) · [D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/JUNTA_998_D5.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/junta_998.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_junta_d5_998.py)

- [ ] (corrección) **A1** · Sin prueba: parcial en 994; no repetir ni importar ese arco a esta prueba.
- [ ] (corrección) **A2** · Señal desplazada entre ramas: la cresta del original no corresponde al límite de la 992. No mover por diferencia en y.
- [ ] (corrección) **A3** · Sin prueba: no se separa el borde de la banda junto a la piel.
- [ ] (corrección) **A4** · Parcial: y342 mejora de 7 a 3 px y deja un solo borde en limpio; arriba y309 aún se desvía 10 px.
- [ ] (corrección) **A5** · Sin prueba: falta confirmar el contacto entre las tres formas.
- [ ] (corrección) **B1** · Parcial: continúa bajo A y x1124 pasa de 3 a 2 px; el encuentro aún queda romo.
- [ ] (corrección) **B2** · Sin prueba: parcial en 994; el borde se deja como control.
- [ ] (corrección) **B3** · Sin prueba: parcial en 994; no se reabre el cambio de pendiente.
- [ ] (corrección) **B4** · Sin prueba: no se sigue la plantilla hasta el remate de forma continua.
- [ ] (corrección) **C1** · Parcial en 996, sin cambio nuevo.
- [ ] (corrección) **C2** · Parcial en 996, sin cambio nuevo.
- [ ] (corrección) **C3** · Las ramas del nudo cambian de signo en ambas imágenes. No se halló un empalme único.
- [ ] (corrección) **C4** · La subida hacia la vuelta cruza señales de signo opuesto entre original y 992. No trasladar el contorno externo para compensarlo.
- [ ] (corrección) **D1** · El exterior tiene señal a ambos lados de la hendidura de 992; la rama del cabo dentro de ella cambia de signo y no se distingue como rama separada en el original. No interpolar esa separación.
- [ ] (corrección) **D2** · Sin prueba: el arco bajo ya está dentro de ±1 px; faltan anclas arriba.
- [ ] (corrección) **D3** · Sin prueba: 9/10 pares, casi todos a ≤2 px; falta distinguir el pliegue interior del cuero.
- [ ] (corrección) **D4** · Sin prueba: plantilla y línea de contacto aún no se leen por separado.
- [ ] (corrección) **D5** · Parcial: en (1266,269) mediana 148→164, referencia 165; queda resto difuso a la izquierda sin tocar el borde de la correa.

No repetir el desplazamiento de A4/B1 ni otro aclarado local de D5. Conservar 998 como comparativo y buscar evidencia de encaje para otros puntos del mapa; si se reúnen mejoras independientes, combinarlas sin reejecutarlas.


<a id="hombro-d5"></a>

## Borde exterior de la sombra D5 · 13:30 Madrid

Se cotejaron recortes limpios y superposición al 50 %. Se toman medianas de tres filas y suavizado σ=0,8 px; por fila, el nivel de piel se aproxima por la mediana de x=1253–1259. Se mide el alcance hacia la piel desde el mínimo local cerca de D, con umbrales de 20 %, 50 % y 80 % de su propia profundidad. Se omiten filas cuyo mínimo da en el borde de búsqueda, no tiene recuperación hacia el cuero o no llega a 24 niveles de profundidad. No equivale al ancho de la correa ni a medir el límite físico de la sombra. L5c (0,59 nominal), evidencia asistida, sin actualizar peso efectivo ni nota.

En y=265–270, el alcance conectado al 20 % es 7–8 px en el original y 11–13 en 999 y 1001. Ninguna de las seis filas tiene un segundo valle separado que supere ese umbral en la piel. Debajo no se generaliza la corrección: en y=272–278, el alcance en 999 ya es de unos 5 px, menor que los 7–8 px del original. Comparar desde el propio núcleo, no trasladar posiciones absolutas ni copiar el contraste del original (sus sombras son más profundas).

(corrección) **D5:** retraer sólo el hombro superficial que invade la piel en y=265–270; reconstituir la pendiente de piel entre anclas vecinas y hacer que enlace de forma continua con la sombra pegada. Sin otro aclarado puntual: proteger el núcleo y sus píxeles de cuero, el cabo y el tramo inferior (control desde y=272). Usar el alcance relativo como verificación y revisar al tamaño del pie que no quede ni raya ni halo nuevo. La diferencia localizada no justifica corregir D1, D3 ni mover D.

A5/B1/C3/D5 preparadas, sin ejecutar. A1/B4/C4 sin superar giros reservados; A2 no separa materiales; A3/A4 sin apoyos seguidos; B2/C2 protegidos en el tramo central; B3 sin tramo suficiente; C1 sin ancla nueva; D1/D3 no se recuentan como cambios nuevos; D2 sin empalme visible arriba y D4 sin separar canto y apoyo. Sólo cuatro de diez, sin render.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/hombro_sombra_d5.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/hombro_sombra_d5.py)
