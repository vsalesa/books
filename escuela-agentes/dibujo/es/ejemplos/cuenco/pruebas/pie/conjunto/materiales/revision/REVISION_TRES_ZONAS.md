# Empeine, talón y suela 587–589

**14 dic., revisión manual iniciada a las 06:39 Madrid.** La 589 rompe parte del brillo en A, separa parcialmente el cuero del talón y quita uniformidad al canto de la suela. A escala del pie aún se leen bandas en el talón y la suela; en A el desgaste no parece cuero natural. Se mantiene la 452; la 585 sigue como control de volumen.

[Empeine, talón y suela 587–589](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_COTEJO.jpg) · [Vista separada: cambios en rojo frente a 585](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_CAMBIOS.png) · [Microrrecortes](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_MICRORRECORTES.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_cuero_suela.py).

1. **587 · Empeine:** sombras y claros de desgaste quiebran parte del reflejo. Todavía quedan como marcas blandas sobre una cara lisa.
2. **588 · Talón y suela:** recuperé un plano en la tira de atrás, separándolo de la plantilla. En la suela marqué variaciones debajo del pespunte. A escala final aún hay una franja clara en el talón y bandas debajo en la suela.
3. **589 · Las tres juntas:** se ve el cambio del empeine en el pie entero, pero ninguna zona alcanza el acabado del original. No se integra.

- [x] **Verificado:** máscaras disjuntas y geometría fija. En 589, 1.881 píxeles cambian en A, 288 en el cuero del talón, 198 junto al apoyo y 728 en el canto inferior. El rojo se calcula contra 585, no contra 452 ni contra el original.
- [ ] **A:** planos y textura; cosido y fibras por separado.
- [ ] **D:** distinguir cuero, plantilla y apoyo sin delinear la parte tapada.
- [ ] **Suela:** capas, textura, espesor y pespunte diferenciados.
- [ ] **Lectura conjunta:** no se aprueba ninguna variante.

**Siguiente:** Reducir la línea clara del talón, convertir las marcas de A en planos irregulares y llevar un borde roto a la suela sin repintar el pespunte. Los hilos y las demás correas siguen pendientes.

Rúbrica v2: A, L2d (0,67 nominal), M3b (0,80); D, L5c (0,59), P5a (0,40); suela, M1b/M2c (0,80 cada uno). Solapamientos no se penalizan dos veces; pesos efectivos no calculados y notas sin cambio. FTS5 fijado; el criterio faltante por límite se abrió directamente en la rúbrica. Se revisó el original y la lámina con superposiciones al 50 %; sin QMD.

Preparar `pie-correas` en directorio externo vacío (`d97c366ccc8bf524d24527daa15c1f2c71b1815b`).

    python /path/to/estudio_conjunto_cuero_suela.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py

## Bordes partidos en empeine, talón y suela 590–592

**14 dic., tanda 07:00 Madrid.** En la 591 el brillo del empeine se fragmenta, pero las sombras parecen manchas. Atenuar la línea del talón y romper el canto de la suela se nota al ampliar, no en el pie entero. No se integra ninguna variante; 452 sigue como base.

[Bordes partidos en empeine, talón y suela 590–592](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_COTEJO.jpg) · [Vista separada: cambios en rojo frente a 589](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_CAMBIOS.png) · [Microrrecortes](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_MICRORRECORTES.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_bordes_material.py).

- [x] **Verificado:** máscaras disjuntas; sin cambios en el cosido de A, la silueta, la piel ni fuera de las tres zonas. La 591 cambia 1.828 píxeles en A, 361 en el talón y 818 en la suela frente a 589.
- [ ] **590:** se interrumpe parte del claro de D y se reconstruyen segmentos bajo el pespunte. La separación no mejora a escala de pie.
- [ ] **591:** se añaden los planos de A a las dos otras zonas. El claro es menos uniforme, pero las manchas de A no siguen bien la forma; no se acepta.
- [ ] **592:** aumentar la corrección del talón y la suela no elimina la banda al ver el conjunto; las roturas finas se siguen perdiendo.
- [ ] **Pendiente:** rehacer el mapa de superficies antes de añadir más acentos, cotejando de nuevo el original.

**Siguiente:** Cambiar de método: mapear antes de pintar la unión visible de D con la plantilla y las dos capas completas de la suela; en A separar desgaste de sombra de forma, sin aumentar la fuerza de las manchas. Mantener el cosido protegido.

Rúbrica v2: A, L2d (0,67 nominal), M3b (0,80); D, L5c (0,59), P5a (0,40); suela, M1b/M2c (0,80 cada uno). No se calcula peso efectivo, no hay doble penalización, nota o máster sin cambios. FTS5 fijado; se verificaron las fuentes que el perfil no pudo entregar directamente, el original, la superposición al 50 % y el conjunto. Sin QMD.

Preparar `pie-correas` en directorio externo vacío (`1695318f68926da58727295d84ee1310eeebff84`).

    python /path/to/estudio_conjunto_bordes_material.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py

## Planos de contacto en talón y suela 593–595

**14 dic., tanda 07:30 Madrid.** El nuevo mapa separa talón y canto de la suela. En 594 la separación se nota en el pie entero, pero la sombra en D aún se lee como una junta dibujada y el canto delantero como una franja clara; las fibras no lo resuelven. 452 sigue como base.

[Cotejo a escala de pie y 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_COTEJO.jpg) · [Microrrecortes](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_MICRORRECORTES.png) · [Cambios en rojo frente a 589](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_CAMBIOS.png) · [Script reproducible](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_planos_de_contacto.py).

- [x] **Control técnico verificado:** el mapa del original guía pero no entra en la pintura; máscaras disjuntas, A y sus dos cantos cosidos intactos y ningún cambio fuera del contacto de D y el canto delantero. En 594 cambian 233 y 1.416 píxeles, respectivamente, frente a 589. La máscara roja indica cambios, no aciertos.
- [ ] **593 · Valores sin fibra:** dibuja un contacto más oscuro en D y una cara de espesor en la suela. La sombra queda demasiado continua; el plano receptor no gana lectura.
- [ ] **594 · Valores y fibra orientada:** el acento entre capas ya se ve en el pie entero, pero como una franja. La fibra distingue algunos segmentos al ampliar y se pierde al reducir. Es la prueba del recorte, no candidata para integración.
- [ ] **595 · Más diferencia entre planos:** oscurecer más el contacto y aclarar el espesor acentúa la junta e intensifica el aspecto de banda.
- [ ] **Correspondencia con el original:** el original tiene plantilla clara antes del cosido y un canto rugoso sin una franja nueva tan dominante. El 50 % señala que el registro del talón es aproximado: faltan anclas del apoyo, no solo del extremo de la suela. Las tres se quedan en estudio. Las demás zonas mantienen su estado.

Rúbrica v2: D L5c (0,59 nominal), P5a (0,40); suela M1b y M2c (0,80 nominal cada uno). Sin peso efectivo calculado ni doble penalización, sin cambios de nota. FTS5 fijado, recorte anclado, comparación al 50 % diagnóstica y pie entero; sin QMD.

**Siguiente:** En D, corregir el registro local y recuperar la superficie receptora de luz antes de oscurecer el contacto. En la suela, reconstruir el plano superior que recibe los dedos y el canto como dos planos, dejando de insistir solo debajo del pespunte. El empeine A y su cosido no se tocaron y siguen pendientes.

Preparar `pie-correas` en directorio externo vacío (`dfef425106deb43e2ca13a0327bb51a47e8b48e4`).

    python /path/to/estudio_conjunto_planos_de_contacto.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py

## Planos receptores bajo talón y dedos 596–598

**14 dic., tanda 08:00 Madrid.** La 597 separa la plantilla del canto al ampliar, pero el claro queda demasiado bajo respecto al apoyo de los dedos. En el talón casi desaparece a escala de pie y no ancla la tira como en el original. Ninguna variante sustituye la 452.

[Cotejo a escala de pie y 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_COTEJO.jpg) · [Microrrecortes](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_MICRORRECORTES.png) · [Cambios en rojo frente a 589](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_CAMBIOS.png) · [Script reproducible](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_plantilla_contacto.py).

- [x] **Controles técnicos:** talón, plantilla delantera y canto separados. La 597 cambia 163, 600 y 1.227 píxeles, respectivamente, frente a 589. El rojo identifica cambios, no aciertos. La piel, la correa A, sus dos cantos cosidos y C quedan intactos; el original solo se usa como referencia.
- [ ] **596 · Solo planos receptores:** el claro se ve en recorte, pero queda como ribete encima del pespunte. Al reducir no aporta peso a los dedos.
- [ ] **597 · Plano más canto:** el refuerzo intermitente evita el nuevo surco oscuro de 594; todavía no consigue ni la rugosidad de la suela original ni el apoyo del talón.
- [ ] **598 · Más contraste en el canto y talón:** el cambio apenas gana lectura a tamaño de pie. El 50 % deja ver que el área clara del original tiene más profundidad entre dedos y pespunte, no solo más blanco. Sin integración.

Rúbrica v2: L5c (0,59 nominal), P5a (0,40), M1b y M2c (0,80 cada uno). FTS5 fijado, recortes y pie entero cotejados; sin QMD. Sin pesos efectivos calculados ni doble penalización, nota sin cambio.

**Siguiente:** Después de dos enfoques sin mejora conjunta en D y suela, rotar a la salida de B y al cosido de A, en capas separadas. D y suela quedan pendientes: identificar puntos de apoyo reales antes de extender luces; A y C conservan su forma.

Preparar `pie-correas` en directorio externo vacío (`30b63214f2a52c0ce899565317ba0eba27a8d7e3`).

    python /path/to/estudio_conjunto_plantilla_contacto.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py
