# Diez formas juntas 1003

**16 dic., 20:00 Madrid.** Una salida, diez correcciones y 1.840 píxeles desde 999, sin solapes. C3 recupera dos flancos en 10/13 cortes y A5 separa mejor la pestaña. A2 queda despegada, A3 dobla el canto y C4 deja un escalón. 1003 descartada, 992 retenida, máster intacto. 1 cotejo desde la 1002 mostrada a las 19:45 (50 desde la lámina 953).

[![1003](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_RECORTES.jpg) · [Mapa de decisiones previo / Prior decision map](REVISION_1002.md#retorno-a3-d4)

La forma se construyó con secciones continuas, pigmentos de la paleta del estudio y una máscara independiente por punto. La ejecución comprueba que las diez máscaras no se pisan y que el resto de la imagen queda idéntico a 999. El original sólo se usa para la medición y el cotejo. El rojo identifica píxeles cambiados frente a 999, no mejoras.

- [ ] **A1** · Excluida: no separar pliegue de piel y arco inferior sin otra referencia.
- [ ] (corrección) **A2** · La cresta superior domina en 12/27 (base 0, referencia 26); aparece un arco suelto. Fallida.
- [ ] (corrección) **A3** · Valle a x1066 en y346 (base 1062, referencia 1067); quedan dos cantos en el pie entero. Fallida.
- [ ] **A4** · Excluida: no repetir el parche tonal; falta separar el giro del asiento.
- [ ] (corrección) **A5** · Contraste de −13,51 a +41,57 (referencia +54,04); la pestaña cierra mejor, aún cuadrada. Parcial.
- [ ] (corrección) **B1** · La subida pasa de y316 a 318 (referencia 318); el giro queda como un bloque aislado. Fallida.
- [ ] **B2** · Excluida: protegidos ancho y curva central ya medidos.
- [ ] **B3** · Excluida: no extender la sombra de borde sobre una pendiente ambigua.
- [ ] (corrección) **B4** · Desaparece la inversión tras el asiento en 21/36 (base 0, referencia 36); queda un corte recto. Parcial.
- [ ] **C1** · Excluida: no desplazar ni volver a suavizar el borde alto que ya coincide.
- [ ] (corrección) **C2** · Subida de y233 a 239 (referencia 235): se pasa y añade un recorte duro. Fallida.
- [ ] (corrección) **C3** · Dos flancos en 10/13 (base 1, referencia 13); el frente aún termina con un corte horizontal. Parcial.
- [ ] (corrección) **C4** · Borde x1269→1277 en y216 (referencia 1277); el retorno nuevo forma un escalón visible. Fallida.
- [ ] **D1** · Excluida: el cabo se confunde con otra rama del contorno.
- [ ] **D2** · Excluida: arco inferior de control; sin empalme superior homologado.
- [ ] (corrección) **D3** · El flanco interior sube de +4,42 a +7,13 (referencia +16,45); no recupera volumen continuo. Parcial.
- [ ] (corrección) **D4** · Subida de +4,28 a +11,38 (referencia +15,24); se lee mejor cerca del centro, no en toda la unión. Parcial.
- [ ] **D5** · Excluida: conservar la evidencia parcial anterior; no repetir aclarado del borrón.

Rúbrica nominal: F1b (1,10) A2/A3/C2/C4; L5c (0,59) A3/C2/D3; P3c (0,50) B1/C3; P5a (0,40) A5/B4/D4. No se modifican notas ni pesos.

**Decisión: no adoptar 1003.** Los mejores puntos numéricos no compensan los quiebros. No repetir el mismo perfil sintético recortado en un rectángulo. La siguiente hipótesis debe unir las caras existentes con máscaras que lleguen a una junta real, sin dejar un contorno paralelo. Priorizar el empalme de la cresta A2, los flancos C3 y el límite C4. No usar ninguna de estas correcciones como aprobada. 999 candidata anterior, 992 estudio retenido, 982 base de pintura y 452 máster intacto.

[Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1003.csv) · [Cotejo / Comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1003.csv) · [Python estudio / Study](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_formas_1003.py) · [Python cotejo / Metrics](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_formas_1003.py)

<a id="costuras-a2-c4"></a>

## Por qué se separan A2 y C4 en la 1003 · 20:30 Madrid

Se compararon los recortes limpios y la superposición de 1003. Las sondas verticales en original, 999 y 1003 se repiten con desplazamientos laterales −1/0/+1 px y σ 0,7/1,0/1,4. Los gradientes describen cambios de valor dentro de las caras, no una anchura medida.

- **A2:** en x1062–1071 la subida que separa las dos ramas mide +14,20 a +30,27 en las 36 sondas de 1003, frente a +0,12 a +11,53 en las correspondientes del original. La caída inferior se mantiene en las mismas coordenadas que en 999 y los máximos cambios de su gradiente no llegan a 0,02. En x1068 son dos transiciones de distinto signo: subida y262–263, caída y269–272. La nueva cresta no sustituyó el límite anterior; añadió una segunda pieza por encima.
- (corrección) **A2:** sustituir el contorno viejo y el claro intermedio como **una sola cara conectada** al cuero actual. En x1062–1071 la máscara debe atravesar la caída vieja (hasta y278 en las secciones más bajas) y terminar dentro de cuero, donde no queden dos límites aparentes. Entrar y salir del área por juntas visibles, no por una caja estrecha. Conservar piel por encima, ancho no confirmado y x≥1083. Verificar que se atenúa el claro sin crear otro borde al llegar al cuero ni variar B. F1b (1,10 nominal).
- **C4:** en x1270 el máximo de salida de 999 cae en y216; 1003 lo concentra en y220 (+21,99 a +35,31, original +1,92 a +4,99 en la misma ventana). En x1270 y x1273 también aparece una subida temprana en y206. El límite nuevo coincide con el extremo de la máscara, no con una junta del nudo. No queda delimitada otra solución: identificar primero el límite inferior visible de la vuelta frente al nudo, no volver a desplazar el escalón ni forzar una tangente. F1b (1,10 nominal).

Una propuesta nueva para la próxima pasada, no se vuelven a contar las diez de 1003. Sin cambio de nota o pesos efectivos. Siguiente: verificar dónde acaba el frente de C3 y si comparte o no el salto inferior de C4.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/costuras_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/costuras_1003.py)
