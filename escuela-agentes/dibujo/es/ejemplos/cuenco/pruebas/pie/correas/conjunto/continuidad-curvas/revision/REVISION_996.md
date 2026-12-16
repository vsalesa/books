# Trayectorias y tres bordes 996

18 puntos revisados; tres correcciones A4/C1/C2 juntas en una sola salida, 1.065 píxeles desde 992, sin acortar, añadir trama ni tocar D5 o el nudo. La 996 es otra rama de estudio desde 992, no incluye cambios de 995. Las lecturas se acercan localmente, pero no se aprecia mejora clara en el pie entero. No adoptar 996. 992 estudio retenido, 982 base, máster 452 intacto. 43 cotejos desde la lámina 953.

Seguimiento de transiciones de tono sobre original registrado y 992 limpia: 96 estaciones, 56 pares estables en cuatro combinaciones de suavizado y penalización de saltos. Los huecos se conservan; los puntos no identifican por sí solos material ni miden anchura. Tres máscaras separan la cobertura del borde de la textura de piel; el original no aporta píxeles. La lámina roja marca cambios, no mejoras. F1b (1,10 nominal; rúbrica en b897a27), diagnóstico asistido, sin peso efectivo nuevo ni cambio de nota.

[Pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_PIE.jpg) · [Trayectorias](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAYECTORIAS_992.jpg) · [A4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_A4.jpg) · [C1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_C1.jpg) · [C2](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_C2.jpg) · [CSV 992](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/trayectorias_992.csv) · [CSV 996](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/receptores_996.csv) · [Script 992](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seguir_bordes_992.py) · [Script 996](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_receptores_996.py)

- [ ] (corrección) **A1** · Sin prueba: parcial en 994; no repetir ni importar ese arco a esta prueba.
- [ ] (corrección) **A2** · Sin prueba: 0/20 pares; no confundir cambio de textura con la cresta del cruce.
- [ ] (corrección) **A3** · Sin prueba: no se separa el borde de la banda junto a la piel.
- [ ] (corrección) **A4** · Parcial: y341 pasa de 7 a 4 px frente a la transición de referencia; persiste el borde oscuro en el giro.
- [ ] (corrección) **A5** · Sin prueba: falta confirmar el contacto entre las tres formas.
- [ ] (corrección) **B1** · Sin prueba: el escalón coincide con la sombra bajo A.
- [ ] (corrección) **B2** · Sin prueba: parcial en 994; el borde se deja como control.
- [ ] (corrección) **B3** · Sin prueba: parcial en 994; no se reabre el cambio de pendiente.
- [ ] (corrección) **B4** · Sin prueba: no se sigue la plantilla hasta el remate de forma continua.
- [ ] (corrección) **C1** · Parcial: x1146 y1170 ganan 1 px, con centro x1158 fijo; el arco completo aún no está resuelto.
- [ ] (corrección) **C2** · Parcial: x1202 gana 1 px, pero la caída al nudo conserva su aspecto anterior.
- [ ] (corrección) **C3** · Sin prueba: el nudo oculta la entrada de ambos cantos.
- [ ] (corrección) **C4** · Sin prueba: la 995 ya ensayó la vuelta; no repetir la máscara exterior.
- [ ] (corrección) **D1** · Sin prueba: las dos series de bordes se separan por un hueco en y251–257; no unirlas en pintura.
- [ ] (corrección) **D2** · Sin prueba: el arco bajo ya está dentro de ±1 px; faltan anclas arriba.
- [ ] (corrección) **D3** · Sin prueba: 9/10 pares, casi todos a ≤2 px; falta distinguir el pliegue interior del cuero.
- [ ] (corrección) **D4** · Sin prueba: plantilla y línea de contacto aún no se leen por separado.
- [ ] (corrección) **D5** · Sin prueba: no se ha validado una máscara que conserve la sombra natural.


<a id="caras-c1-c2"></a>

## Caras interior y exterior de C1/C2 · 15:00 Madrid

Se cotejaron tramos limpios y superposición al 50 %. Mediana de cinco columnas, tres escalas (σ 0,85 / 1,3 / 1,7 px) y una ventana por banda. Se descartan los máximos en el límite o sin margen de piel/cara. Se compara la pendiente: pico dividido por el salto entre medianas lejanas (si el salto supera 8 niveles). Para el lado del cuero se comprueba la mediana próxima menos la lejana. Se diagnostican transiciones tonales, no anchuras físicas. L5c (0,59 nominal), evidencia asistida, sin nuevo peso efectivo ni nota.

- **C1:** en x=1146–1164 y σ=1,3, la pendiente dividida por el salto es 0,148–0,213 en el original y 0,215–0,260 en 999 y 1001. La piel intermedia no muestra en la copia la caída tonal previa al contacto que sí se ve en varias secciones del original. No se convierte cada perfil en un borde nuevo.
- (corrección) **C1:** recuperar el giro del tobillo hacia C con una transición pegada a la piel, interpolada entre sus anclas existentes; conservar contorno, cara de cuero y luz exterior. En x=1146–1164, verificar que cae la pendiente concentrada sin halo ni ensanche aparente. No ampliar la sombra a sectores donde no se ve.
- **C2:** en x=1203, 1206, 1209 y 1212, la banda próxima del lado del cuero está −48,5, −40,5, −50,5 y −31,5 niveles respecto a la banda interior en el original; en la 999 y 1001 está −9, +6,5, +28 y +18,5. El bulto queda plano antes de caer hacia el nudo. La posición de la transición es cada vez menos fiable hacia el nudo, donde baja la fuerza del pico. No extrapolar a x≥1218.
- (corrección) **C2:** restituir el giro interior del cuero en el descenso x=1203–1212, enlazándolo con el tramo anterior, sin dibujar un ribete nuevo ni estirar el borde. Conservar su piel vecina, el canto superior y la entrada del nudo C3. Revisar la lectura del giro a escala del pie entero.

A3/A4/A5/B1/C1/C2/C3/D4/D5 se preparan en la misma tanda. Excluir A1/B4/C4 por falta de un enfoque validable tras los giros reservados; A2 sigue sin separar materiales; B2 queda de control y B3 no ofrece tramo continuo suficiente; D1/D3 no se recuentan como cambios nuevos; D2 sin empalme superior. No dibujar con nueve.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_c1_c2_999.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_c1_c2_999.py)
