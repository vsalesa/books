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
