# Empeine, talón y suela 587–589

**14 dic., revisión manual iniciada a las 06:39 Madrid.** La 589 rompe parte del brillo en A, separa parcialmente el cuero del talón y quita uniformidad al canto de la suela. A escala del pie aún se leen bandas en el talón y la suela; en A el desgaste no parece cuero natural. Se mantiene la 452; la 585 sigue como control de volumen.

[Empeine, talón y suela 587–589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_COTEJO.jpg`) · [Vista separada: cambios en rojo frente a 585 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_CAMBIOS.png`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_cuero_suela.py`).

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

[Bordes partidos en empeine, talón y suela 590–592 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_COTEJO.jpg`) · [Vista separada: cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_CAMBIOS.png`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_bordes_material.py`).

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

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_MICRORRECORTES.png`) · [Cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_planos_de_contacto.py`).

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

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_MICRORRECORTES.png`) · [Cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_plantilla_contacto.py`).

- [x] **Controles técnicos:** talón, plantilla delantera y canto separados. La 597 cambia 163, 600 y 1.227 píxeles, respectivamente, frente a 589. El rojo identifica cambios, no aciertos. La piel, la correa A, sus dos cantos cosidos y C quedan intactos; el original solo se usa como referencia.
- [ ] **596 · Solo planos receptores:** el claro se ve en recorte, pero queda como ribete encima del pespunte. Al reducir no aporta peso a los dedos.
- [ ] **597 · Plano más canto:** el refuerzo intermitente evita el nuevo surco oscuro de 594; todavía no consigue ni la rugosidad de la suela original ni el apoyo del talón.
- [ ] **598 · Más contraste en el canto y talón:** el cambio apenas gana lectura a tamaño de pie. El 50 % deja ver que el área clara del original tiene más profundidad entre dedos y pespunte, no solo más blanco. Sin integración.

Rúbrica v2: L5c (0,59 nominal), P5a (0,40), M1b y M2c (0,80 cada uno). FTS5 fijado, recortes y pie entero cotejados; sin QMD. Sin pesos efectivos calculados ni doble penalización, nota sin cambio.

**Siguiente:** Después de dos enfoques sin mejora conjunta en D y suela, rotar a la salida de B y al cosido de A, en capas separadas. D y suela quedan pendientes: identificar puntos de apoyo reales antes de extender luces; A y C conservan su forma.

Preparar `pie-correas` en directorio externo vacío (`30b63214f2a52c0ce899565317ba0eba27a8d7e3`).

    python /path/to/estudio_conjunto_plantilla_contacto.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py

## Anclajes del hilo de A y solape de B 599–601

**14 dic., tanda 08:30 Madrid.** La 600 separa las entradas del hilo en los dos cantos de A, pero parecen perforaciones, no puntadas que unen el cuero. Al oscurecer B aparece una cuña junto al cruce; en el pie entero no desaparece el filo claro de A. Ninguna variante sustituye la 452.

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_COSTURA_SOLAPE_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_COSTURA_SOLAPE_MICRORRECORTES.png`) · [Cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_COSTURA_SOLAPE_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_costura_y_solape.py`).

- [x] **Controles técnicos:** máscaras separadas para B y los dos cantos de A. La 600 cambia 854 píxeles en B, 207 en el canto interior de A y 175 en el exterior, frente a 589. Cara de A, C, D, piel, suela y contornos intactos; el rojo marca cambios, no aciertos.
- [ ] **599 · Anclajes emparejados y sombra en B:** se distinguen los dos cantos al ampliar, pero los extremos oscuros del hilo dominan sobre su tramo visible.
- [ ] **600 · Más relieve del cosido y menos sombra en B:** es la prueba del recorte. Mejora la visibilidad de las perforaciones, no la unión del hilo con el cuero; no se integra.
- [ ] **601 · Sombra más profunda en B:** la sombra forma una cuña más evidente. El 50 % muestra que los puntos donde B desaparece bajo A no están alineados con el original. Oscurecer solo B no corrige el solape.

Rúbrica v2: A, M2c y M2d (0,80 nominal cada uno); B, P3a (0,50), L2d (0,67) como diagnóstico del giro. FTS5 fijado; la información de B y sus controles, omitida por el presupuesto del perfil, se abrió directamente. Sin QMD, pesos efectivos ni doble penalización; no se cambia nota.

**Siguiente:** En A, dibujar primero el pequeño puente del hilo que une dos orificios y su sombra de contacto. En B, registrar las uniones en T por ambos lados del cruce antes de repartir valores entre las dos caras; no profundizar la cuña. Suela y D mantienen sus pendientes.

Preparar `pie-correas` en directorio externo vacío (`5793e23fd3db5b98ef79f3444c6ffd6d83cae0ba`).

    python /path/to/estudio_conjunto_costura_y_solape.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py

## Puentes del hilo y anclas del cruce 602–604

**14 dic., tanda 09:00 Madrid.** En la 603 el hilo se lee como un tramo entre anclajes al ampliar, pero se pierde al ver el pie entero. El cruce evita la cuña oscura anterior, aunque queda una línea clara entre las dos correas. Ninguna variante sustituye la 452.

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PUENTES_CRUCE_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PUENTES_CRUCE_MICRORRECORTES.png`) · [Cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PUENTES_CRUCE_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_puentes_y_cruce.py`).

- [x] **Controles técnicos:** en 603, respecto a 589, cambian 225 y 179 píxeles en los cantos de A, 108 en su borde próximo al cruce y 738 en B; máscaras separadas. C, D, piel, suela y contornos intactos; el rojo marca cambios. El registro local del original usa dos anclas aproximadas y solo sirve para el cotejo.
- [ ] **602 · Puentes sin fibras extras:** la unión del hilo es más continua que en 600 de cerca, pero no se distingue al tamaño del pie.
- [ ] **603 · Puentes y hebras cortas:** las hebras adicionales se confunden con el borde al reducir. Es la prueba del recorte, no candidata para integración. Al aclarar la cara de B ya no aparece la cuña de 601, pero el filo claro entre las máscaras sigue desplazando la unión.
- [ ] **604 · Más valor en ambos planos:** refuerza el borde de A sin recuperar el volumen observado en el cruce. No se repinta el tramo oculto ni se integra la variante.

Rúbrica v2: A, M2b y M2d (0,80 nominal cada uno); cruce A–B, P3a (0,50), L5c (0,59). FTS5 fijado; se verificaron directamente control y cotejos de B omitidos por presupuesto. Sin QMD, pesos efectivos ni doble penalización; no se cambia nota.

**Siguiente:** Dejar el cosido y el cruce abiertos: ampliar el estudio del cuero a toda la cara visible de A y a la mitad distal de B, sin repetir líneas ni puntos. Separar desgaste de contraste de forma y comprobarlo en el pie entero antes de volver al hilo. D y suela siguen pendientes.

Preparar `pie-correas` en directorio externo vacío (`1be26596a9e25a4c67cc64c7e41914ce79a505c1`).

    python /path/to/estudio_conjunto_puentes_y_cruce.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_costura_y_solape.py

## Desgaste en las caras vistas de A y B 605–607

**14 dic., tanda 09:30 Madrid.** Por primera vez en estas dos caras el cambio de acabado se ve claramente al reducir, pero en A parece un parche oscuro y en B una zona salpicada. El original reparte el desgaste por el giro y deja tramos tranquilos. Ninguna variante sustituye la 452.

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CARAS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CARAS_MICRORRECORTES.png`) · [Cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CARAS_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_desgaste_caras.py`).

- [x] **Controles técnicos:** en 606 cambian 2.062 píxeles de A y 1.063 de B frente a 589. Cara interior y punta de B no se inventan; cosido, contornos, piel, C, D y suela intactos. Se comprobó el recorte, el 50 % y el pie entero. El rojo indica cambios, no aciertos.
- [ ] **605 · Tonos y grano sin arrugas:** identifica la superficie trabajada, pero A ya queda demasiado delimitada por el borde de la máscara.
- [ ] **606 · Roce con pequeñas arrugas orientadas:** quita el acabado uniforme, pero el relieve de A parece un parche agregado. B pierde parte del brillo liso a costa de un punteado difícil de asociar al giro.
- [ ] **607 · Más textura, menos modelado:** el grano destaca aún más que el volumen. No se integra ninguna prueba.

Rúbrica v2: A, M1b y M3b (0,80 nominal cada uno); B, L2d (0,67) y M2b (0,80). FTS5 fijado; se verificaron directamente control y cotejos de B omitidos por presupuesto. Sin QMD, pesos efectivos ni doble penalización; no se cambia nota.

**Siguiente:** Trabajar primero la extensión del desgaste: mapear hombro, giro y arranque de A y B con contornos de luz que no coincidan con el borde de la máscara. Después probar marcas de tamaño medio que expliquen el roce; usar grano fino solo como remate. Se conservan las costuras, C y los pendientes de D y suela.

Preparar `pie-correas` en directorio externo vacío (`f2bef7d965d32d249f3840de2d03e525c0cf9f4c`).

    python /path/to/estudio_conjunto_desgaste_caras.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_costura_y_solape.py

## Desgaste siguiendo el giro de A y B 608–610

**14 dic., tanda 10:00 Madrid.** La 609 elimina el parche oscuro de las pruebas anteriores, pero lo sustituye por un reflejo continuo que parece cuero pulido. En B el brillo también recorre demasiada longitud. No mejora la correspondencia con el original en el pie entero y se mantiene la 452.

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CURVATURA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CURVATURA_MICRORRECORTES.png`) · [Cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CURVATURA_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_desgaste_curvatura.py`).

- [x] **Controles técnicos:** en 609, 2.203 píxeles cambian en A y 1.182 en B frente a 589. Las máscaras no se cruzan y los cantos cosidos, piel, C, D y suela están protegidos. El rojo identifica cambios, no aciertos.
- [ ] **608 · Desgaste sin grano:** las marcas intermedias no rompen el reflejo largo; de lejos parece un material más liso.
- [ ] **609 · Desgaste y grano leve:** se eliminan el parche de A y las salpicaduras de B de 606. En el recorte aún domina una franja clara sobre el giro; la lectura no mejora al reducir.
- [ ] **610 · Tonos más contenidos:** reduce la intensidad, no resuelve la continuidad del claro. El 50 % muestra que en el original hay claros breves interrumpidos por zonas mates, no un brillo longitudinal. Ninguna prueba se integra.

Rúbrica v2: A, M1b y M3b (0,80 nominal cada uno); B, L2d (0,67) y M2b (0,80). FTS5 fijado; se verificaron directamente control y cotejos de B omitidos por presupuesto. Sin QMD, pesos efectivos ni doble penalización; no se cambia nota.

**Siguiente:** Después de dos enfoques en las caras, rotar a suela y talón sin añadir franjas ni ruido: situar primero los contactos claros y oscuros reales con tres secciones transversales. Dejar pendientes los claros cortos y apagados del cuero de A y B y conservar los recorridos y costuras.

Preparar `pie-correas` en directorio externo vacío (`eccbd8b8c44019a251b3a55b139ef70076aa97b3`).

    python /path/to/estudio_conjunto_desgaste_curvatura.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_costura_y_solape.py /path/to/estudio_conjunto_desgaste_caras.py

## Suela de fibra, cuero gastado y puntadas cruzadas 611–613

**14 dic., revisión en directo desde las 10:27 Madrid.** Partí de la 589 que señaló Víctor. En 612 aclaro las sombras amplias del empeine y el talón, dibujo puntadas curvas que se cruzan y sustituyo parte de las bandas de la suela por fibras. El canto ya no es tan plano, pero las fibras todavía forman recorridos demasiado largos y el cuero no tiene el desgaste del original. 452 sigue como base.

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CANA_CUERO_COSTURA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CANA_CUERO_COSTURA_MICRORRECORTES.png`) · [Cambios en rojo frente a 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CANA_CUERO_COSTURA_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_cana_cuero_y_costura.py`).

- [x] **Controles técnicos:** en 612 cambian frente a 589 2.657 píxeles de la cara de A, 378 en sus zonas de cosido, 1.457 en el canto delantero de la suela y 314 en el cuero del talón. Piel, contornos, C y puntada de la suela se preservan. El rojo marca cambios, no aciertos.
- [ ] **611:** aclara A y añade relieve de fibra al frente; el talón no se modifica.
- [ ] **612:** recupera valor en el talón sin aclarar la piel. Los cruces de A se distinguen en detalle pero aún no parecen un hilo que entra y sale del cuero. La suela gana textura a tamaño de pie, pero el grosor y la dirección de las fibras siguen demasiado parejos.
- [ ] **613:** más luz en cuero y talón no mejora la separación en el apoyo. Sigue sin haber sustituta de 452.

Rúbrica v2: A, L2d (0,67 nominal), M3b y M2d (0,80 cada uno); fibra, M1b y M2b (0,80 cada uno); D, L5c (0,59). FTS5 fijado; control y pendientes abiertos directamente para completar el contexto. Sin QMD, pesos efectivos ni doble penalización, nota y máster sin cambios.

**Siguiente:** En la suela, construir haces cortos de caña con extremos, quiebros y fibras que se pierden en sombra, no más vetas longitudinales. En A, sacar los cruces del hilo de la textura de la cara y unir sus extremos al cuero; trasladar el acabado al resto de cintas con sus propios claros y oscuros.

Preparar `pie-correas` en directorio externo vacío (`a960adbba9aff7ac33a3fa40d9bb31a4d913017a`).

    python /path/to/estudio_conjunto_cana_cuero_y_costura.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py

## Haces cortos y anclaje de las puntadas 614–616

**14 dic., tanda 11:00 Madrid.** En 615 desaparecen las vetas largas de 612: se ven haces cortos incluso en el pie entero, pero sus extremos oscuros parecen muescas demasiado grandes. Las puntadas de A tienen anclajes más definidos al ampliar y siguen sin leerse como hilo a tamaño final. Se conserva 452.

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_HACES_PUNTADAS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_HACES_PUNTADAS_MICRORRECORTES.png`) · [Cambios en rojo frente a 612 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_HACES_PUNTADAS_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_haces_y_puntadas.py`).

- [x] **Controles técnicos:** en 615 cambian 393 píxeles de los dos cantos cosidos de A y 1.345 de la suela frente a 612. Cara de A, talón, las demás cintas, piel y pespunte de suela intactos. Se revisó recorte, 50 % y pie entero; rojo significa cambio, no acierto.
- [ ] **614 · Haces con puntadas poco contrastadas:** el frente pierde la veta única, pero los quiebros destacan más que las fibras de caña.
- [ ] **615 · Anclajes y cruces:** las entradas empiezan a verse en el recorte, no se distinguen en el conjunto. Los haces parecen tallados en el canto en vez de comprimidos en él.
- [ ] **616 · Extremos más marcados y suela más oscura:** pierde detalle de fibra al reducir y vuelve a alejarse del valor claro solicitado. Ninguna prueba se integra.

Rúbrica v2: A, M2c y M2d (0,80 nominal cada uno); suela, M1b y M2b (0,80 cada uno). Controles del repositorio y referencia verificados directamente. Sin QMD, pesos efectivos ni doble penalización, nota y máster sin cambios.

**Siguiente:** En la suela reducir contraste y tamaño de los extremos, agrupar varios haces bajo un mismo plano y recuperar el canto superior sin tocar el pespunte. En A dejar algunos cruces parcialmente tapados por el cuero y variar su luz, no oscurecer todos los anclajes. Talón y B siguen pendientes.

Preparar `pie-correas` en directorio externo vacío (`82d6ba8d33c399d9a7a2d035c3dd6d3b36d105d3`).

    python /path/to/estudio_conjunto_haces_y_puntadas.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py /path/to/estudio_conjunto_cana_cuero_y_costura.py

## Canto completo de la suela de punta a talón 617–619

**14 dic., revisión en directo desde las 11:10 Madrid.** Víctor vio la franja oscura y pidió extender el tejido a toda la suela. En 618 aclaré el canto visible desde la punta hasta el talón y extendí los haces cortos al centro y a la curva trasera. El cambio se ve en el pie entero, no solo en el recorte. Aún se lee demasiado regular en el talón, no se integra; 452 sigue retenida.

[Cotejo a escala de pie y 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANTO_COMPLETO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANTO_COMPLETO_MICRORRECORTES.png`) · [Cambios en rojo frente a 612 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANTO_COMPLETO_CAMBIOS.png`) · [Script reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_suela_canto_completo.py`).

- [x] **Controles técnicos:** 618 cambia 4.056 píxeles frente a 612 dentro del canto delimitado. Se corrigieron límites de la primera prueba con secciones del tramo de apoyo. Se conservan las cintas y no se pinta la cara oculta de la suela. Los recortes muestran punta, centro y talón a igual escala dentro de cada comparación.
- [ ] **617 · Corrección de valor moderada:** ayuda a leer el tejido a lo largo del canto, pero aún queda más peso oscuro debajo.
- [ ] **618 · Corrección más decidida:** es la muestra elegida para distinguir el cambio de valor de la textura local. En punta y centro tiene continuidad; el tramo posterior sigue más nítido y uniforme de lo deseable.
- [ ] **619 · Más relieve, menos claridad:** las fibras se distinguen al ampliar, pero se recupera parte de la franja que Víctor quería quitar.

Rúbrica v2: L5c (0,59 nominal), P5a (0,40), M1b, M2b y M2c (0,80 cada uno). Controles del repositorio y referencia verificados directamente. Sin pesos efectivos calculados ni doble penalización, nota y máster sin cambios.

**Siguiente:** Romper el claro continuo del talón y recuperar allí haces con espesores y direcciones distintas sin volver a oscurecer toda la base. Separar el plano tejido de la sombra de apoyo. Cuero y cosido de las cintas siguen pendientes y no se tocaron en esta revisión.

Preparar `pie-correas` en directorio externo vacío (`a2ac590778168762fe4fd8f7d90210cce8b7ba58`).

    python /path/to/estudio_suela_canto_completo.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py /path/to/estudio_conjunto_cana_cuero_y_costura.py /path/to/estudio_conjunto_haces_y_puntadas.py

## Fibra y apoyo de la suela 620–622

**14 dic., tanda de las 11:30 Madrid.** Se ven haces más cortos en el centro y el talón bajo ampliación, pero en el pie entero persisten el ribete continuo y la línea paralela bajo el pespunte. No cambié la silueta ni volví a oscurecer el canto. Mantengo 618 como control de suela y 452 como base retenida. Siguiente: dibujar por separado la cara tejida y dónde toca de verdad el suelo; no sumar otra capa de grano al ribete.

[Cotejo y superposición al 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_FIBRA_Y_APOYO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_FIBRA_Y_APOYO_MICRORRECORTES.png`) · [Rojo frente a 618 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_FIBRA_Y_APOYO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_suela_fibra_y_apoyo.py`).

- [x] **Controles técnicos:** 944 / 3.750 / 3.837 píxeles cambian respecto a 618 para 620 / 621 / 622, siempre dentro del canto visible, por debajo del pespunte. Nada del original se usó como pintura. El rojo se compara con 618, no con el original.
- [ ] **620 · Talón:** separa localmente la fibra y reduce parte del claro. No rompe la línea continua en el pie.
- [ ] **621 · Centro y talón:** haces de menor longitud y sombras intercaladas. Se ven al ampliar, pero con dos bandas al reducir.
- [ ] **622 · Transición:** extiende el cambio hacia la punta sin borrar el tejido de 618. En el conjunto sigue pareciendo un ribete; no se integra.
- [ ] **Pendiente:** rehacer lectura de contacto versus canto; cuero y cosido de las correas no intervenidos.

Rúbrica v2: borde tonal L5c (0,59); orientación, compresión y continuidad M2b/M2c/M2d (0,80 cada uno); P5a (0,40) y L3g (0,40) son controles de contacto, sin penalizar el mismo fallo dos veces. Pesos nominales, efectivos no calculados, sin cambios de nota.

Preparar el grupo `pie-correas` en un directorio externo vacío. Añadir los ocho scripts explícitos desde el mismo commit o el de esta revisión y ejecutar allí:

```bash
python estudio_suela_fibra_y_apoyo.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png estudio_a_cara_y_anclaje.py estudio_a_masas_tonales.py estudio_conjunto_cuero_suela.py estudio_conjunto_bordes_material.py estudio_conjunto_planos_de_contacto.py estudio_conjunto_cana_cuero_y_costura.py estudio_conjunto_haces_y_puntadas.py estudio_suela_canto_completo.py
```

## Suela clara y cinchas en medio tono 623–631

**14 dic., revisión en directo desde las 11:49 Madrid.** Se aclaran por separado el canto tejido de punta a talón y la plataforma visible bajo los dedos y el talón. Las cuatro caras visibles de cuero suben de tono, pero quedan por debajo de ambos planos de la suela. 631 es una prueba de valores, no un acabado: el cuero aún queda demasiado liso, faltan los brillos rotos del desgaste y los cruces del hilo. Conservar 452 y no cambiar el máster; el siguiente paso es recuperar esas señales sin oscurecer otra vez las masas.

[Cotejo y superposición al 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_MICRORRECORTES.png`) · [Rojo frente a 618 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_CAMBIOS.png`) · [Nueve pruebas · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_VARIANTES.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_jerarquia_tonal.py`).

- [x] **Cotejo técnico:** nueve pruebas inspeccionadas; 26.604 píxeles cambian entre 618 y 631 en las máscaras trazadas. Superposición del original al 50 % solo diagnóstica.
- [x] **Jerarquía de valores de la prueba:** medianas de luminosidad en máscaras (0–255), canto 158→178 y plataforma 137→172; cuero A 134→161, B 140→161, tobillo 142→159 y talón 112→153. No implica correspondencia de textura.
- [ ] **623–624:** canto solo, luego canto y plataforma. La primera deja una masa oscura sobre el canto.
- [ ] **625–627:** aislar A, cruzar A/B y revisar por separado talón y tobillo. La diferencia se ve, pero tratar solo un grupo deja negrura en el otro.
- [ ] **628–631:** al corregir en conjunto, 628–629 dejan el cuero plano; 630 preserva mejor el relieve, pero la plataforma queda debajo de A. 631 restablece la jerarquía sin mover contornos. Retenerla solo como estudio tonal.
- [ ] **Pendiente:** cuero con desgaste y brillos discontinuos, puntadas cruzadas y trama del canto en el giro. No aprobado ni integrado.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59), M2b/M2d y M3b (0,80 cada uno); P5a (0,40) como control de apoyo, no duplicado. Pesos efectivos no calculados y notas sin cambio.

Preparar el grupo `pie-correas` en un directorio externo vacío. Añadir los ocho scripts explícitos desde el mismo commit o el de esta revisión y ejecutar allí:

```bash
python estudio_sandalia_jerarquia_tonal.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png estudio_a_cara_y_anclaje.py estudio_a_masas_tonales.py estudio_conjunto_cuero_suela.py estudio_conjunto_bordes_material.py estudio_conjunto_planos_de_contacto.py estudio_conjunto_cana_cuero_y_costura.py estudio_conjunto_haces_y_puntadas.py estudio_suela_canto_completo.py
```

## Desgaste y cruces de las cinchas 632–642

**14 dic., tanda 12:00 Madrid y continuación en directo.** Se ven más marcas de roce en empeine, cruce y talón sin oscurecer las cinchas ni tocar la suela. A escala del pie, varias marcas se leen como arañazos y los cruces no llegan a parecer un cosido. Mantener 631 como control tonal, 452 como base y el máster intacto. Siguiente: probar parches anchos de desgaste mate en lugar de más trazos, y rehacer pocos cruces desde dos perforaciones con sombra de contacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_DESGASTE_Y_CRUCES_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_DESGASTE_Y_CRUCES_MICRORRECORTES.png`) · [Rojo frente a 631 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_DESGASTE_Y_CRUCES_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_desgaste_y_cruces.py`).

- [x] **Controles:** 11 variantes juzgadas con original, 631 y pie entero; la 642 cambia 6.561 píxeles dentro de las máscaras de cuero. La luminosidad media no cae en ninguna cincha. La suela no se editó. El original del cotejo anterior solo se usa como referencia y para la superposición; su registro no valida cambios de contorno.
- [ ] **632–634:** rasguños de desgaste y pruebas de cruces. Variar contraste mejora el recorte, no cambia la lectura del cosido.
- [ ] **635–637:** ensayar superficies de roce en A, luego B/D y después juntas. Se distinguen mejor, pero con bordes demasiado lineales.
- [ ] **638–642:** aislar los cosidos de A y B/D antes de combinar desgaste y cruces. 642 conserva el claro del cuero, pero los hilos siguen demasiado discretos en B y en D domina la línea previa.
- [ ] **Siguiente:** reconstruir una pequeña cara mate y un cruce en relieve en dos zonas. No añadir arañazos ni aclarar el hilo de manera uniforme.

Rúbrica v2: L2g (0,45 nominal), M2d y M3b (0,80 cada uno); no se estiman pesos efectivos ni se cambian notas. FTS5 fijado; el control de conjunto que faltaba por presupuesto se abrió directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y el script de máscaras:

```bash
python estudio_sandalia_desgaste_y_cruces.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py
```

## Anclaje de hilo y desgaste mate 643–650

**14 dic., tanda 12:30 Madrid.** Tres cruces ensayados en A ya parten de perforaciones definidas; la hebra inferior se interrumpe en la intersección real. El desgaste mate de B y D se lee mejor en recorte; a escala del pie aún parece una banda y las puntadas de A no forman un cosido legible. Retener 631 como control tonal, 452 como base y el máster intacto. Siguiente: reconstruir dos tramos de costura continua a partir del ritmo del original y romper la banda de desgaste redistribuyendo sus masas antes de añadir grano.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HILO_CONTINUO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HILO_CONTINUO_MICRORRECORTES.png`) · [Rojo frente a 631 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HILO_CONTINUO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_hilo_continuo.py`).

- [x] **Controles:** 8 variantes inspeccionadas con original, 631 y pie entero; la 650 cambia 2.256 píxeles solo en A, B y D. C y suela intactos. Superposición al 50 % para diagnóstico; no se utilizaron píxeles del original para pintar.
- [ ] **643–645, hilo A:** comparar cruces sin y con oclusión inferior; revisar tres parejas de puentes. Se resuelve dónde se interrumpe la hebra, pero el hilo todavía no se encadena a escala final.
- [ ] **646–648, cuero B/D:** los parches mates se ensayan aislados y juntos. Los claros explican mejor el giro en recorte, pero en conjunto se vuelven una banda.
- [ ] **649–650, integración:** no se adopta ninguna variante. Se conserva la jerarquía clara de la 631.
- [ ] **Siguiente:** reconstruir el ritmo del cosido en dos tramos visibles y variar anchura, borde y orientación de las masas mates. Se dejan abiertos C, suela, dedos, manta y pedregal.

Rúbrica v2: M2d (0,80 nominal) para continuidad y oclusión; L2g (0,45) para luces del relieve; M3b (0,80) y L5c (0,59) para reflejo y bordes, sin doble penalización. Pesos efectivos no calculados y notas sin cambio. FTS5 fijado; se abrió directamente el control de conjunto que faltaba.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y el script de máscaras:

```bash
python estudio_sandalia_hilo_continuo.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py
```

## Ritmo de costura y grano direccional 651–657

**14 dic., tanda 13:00 Madrid.** La 657 cambia el cuero liso de A, B y talón por una superficie con luces y sombras pequeñas orientadas al giro, visible también en el pie entero. Conserva la suela más clara y añade tramos de costura irregulares en los dos bordes de A y en B/D. La textura empieza a leerse como desgaste, pero aún queda cosido por definir y en D quedan brillos demasiado redondos. 631 sigue como control tonal, 452 como base y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RITMO_COSTURA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RITMO_COSTURA_MICRORRECORTES.png`) · [Rojo frente a 631 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RITMO_COSTURA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_ritmo_de_costura.py`).

- [x] **Controles:** 7 variantes inspeccionadas con original, 631 y pie entero. Se verificaron máscaras de A, B y D; C y la suela no cambiaron. Superposición al 50 % solo diagnóstica, sin usar píxeles de la referencia para pintar.
- [ ] **651–653, costura:** separar A de B/D y después combinar los recorridos con cruces y puntadas que se apagan en sombra. Mejor ritmo, aún poco relieve en el conjunto.
- [ ] **654–656, material:** el cambio se ve en el pie entero, pero con textura más fuerte el reflejo toma aspecto de moteado de acuarela.
- [ ] **657, candidato de estudio:** surcos claros/oscuros cortos orientados y menos mancha difusa que 656. No se integra ni se puntúa.
- [ ] **Siguiente:** integrar hilo y cuero sin engordar el cordón: definir salidas aisladas y romper los brillos redondos del talón; revisar de nuevo recorte y conjunto. C, suela, dedos, manta y pedregal siguen abiertos.

Rúbrica v2: M2d (0,80 nominal) para continuidad y oclusión; L2g (0,45) para luces del relieve; M3b (0,80) y L5c (0,59) para reflejo y bordes, sin doble penalización. Pesos efectivos no calculados y notas sin cambio. FTS5 fijado; se abrió directamente el control de conjunto que faltaba.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y el script de máscaras:

```bash
python estudio_sandalia_ritmo_de_costura.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py
```

## Raíces de puntada y luces del talón 658–663

**14 dic., tanda 13:30 Madrid.** Las puntadas de A y B tienen entradas oscuras y hebras cortas en recorte. En D se redujeron los puntos redondos sin borrar el canto. El cambio no basta a tamaño del pie: algunos puntos de D aún se leen como cuentas y en B la puntada no se distingue del grano. 657 queda como candidata de textura; no se cambia nota, base 452 ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RAICES_PUNTADA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RAICES_PUNTADA_MICRORRECORTES.png`) · [Rojo frente a 657 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RAICES_PUNTADA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_raices_de_puntada.py`).

- [x] Inspeccionadas seis pruebas, original, 657 y superposición al 50 %. Solo se modifican A, B y D; C y la suela no cambiaron.
- [ ] 658–659: atenuación de las luces puntuales de D, sin extender una banda oscura.
- [ ] 660–661: diferenciar perforación, sombra y hebra en A/B; el cambio se aprecia en recorte pero es irregular en el conjunto.
- [ ] 662–663: unir condiciones y reemplazar algunos brillos de D por hebras cortas. No se adopta una nueva base.
- [ ] Siguiente: en D tratar el borde cosido como una tira de cuero que se dobla, con huecos para el hilo; en B aislar el grano de la franja de unión antes de repintar el cosido. Mantener todos los demás pendientes.

Rúbrica v2: M2d (0,80 nominal), L2g (0,45), M3b (0,80) y L5c (0,59); sin doble penalización, pesos efectivos no calculados, calificaciones sin cambio. FTS5 fijado y control de conjunto abierto directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y los dos scripts previos:

```bash
python estudio_sandalia_raices_de_puntada.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py
```

## Canto reconstruido y cosido de talón 664–672

**14 dic., tanda 14:00 Madrid.** En el talón de la 672 ya no domina la hilera de puntos blancos: corregí primero su posición en el mapa y repinté el cuero entero en ese tramo antes de coser. En B separé el canto de la cara sin tocar la suela ni A. La diferencia se aprecia en el pie entero, pero el hilo de B aún queda tenue. La 672 es una prueba; se conserva 657 como control de textura, 631 de tono, 452 como base y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_CANTOS_COSIDO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_CANTOS_COSIDO_MICRORRECORTES.png`) · [Rojo frente a 657 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_CANTOS_COSIDO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_cantos_y_cosido.py`).

- [x] Nueve variantes inspeccionadas con original, 657 y superposición al 50 %. Solo se modifican B y D, sin píxeles de la referencia ni cambios de piel, suela o contorno.
- [ ] 664–666: repintar el canto de B y D sin hilo, primero aislados y luego juntos. La primera banda en D queda de 5 a 10 píxeles fuera de la hilera que buscaba eliminar.
- [ ] 667–669: ensayar hebras sobre los planos nuevos. Queda una línea paralela y no se adopta esa geometría.
- [ ] 670–672: volver al recorte al 700 % para situar las luces antiguas en el estudio; cubrirlas con cuero reconstruido y rehacer el cosido más discreto. Conservar 672 solo como evidencia de estudio.
- [ ] Siguiente: en B desplazar los puntos de entrada hasta la unión efectiva y probar más separación de valor entre cara y canto sin crear doble raya. Mantener todos los demás pendientes.

Rúbrica v2: L2d (0,67 nominal), L2g (0,45), L5c (0,59), M2d y M3b (0,80 cada uno); sin doble penalización, pesos efectivos no calculados, calificaciones sin cambio. FTS5 fijado y control de conjunto abierto directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y los dos scripts previos:

```bash
python estudio_sandalia_cantos_y_cosido.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py
```

## Perforaciones en el canto del cuero 673–678

**14 dic., tanda 14:30 Madrid.** Se colocaron las ranuras de B junto al canto observado y se probaron por separado la sombra, el hilo corto y el cruce. D conserva el cuero repintado y recibe solo acentos. En recorte las perforaciones se distinguen, pero a tamaño del pie el hilo de B aún no se lee de forma convincente. Se conserva 672 para B/D, 657 como control de textura, 631 de tono, 452 como base y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_PERFORACIONES_CANTO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_PERFORACIONES_CANTO_MICRORRECORTES.png`) · [Rojo frente a 672 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_PERFORACIONES_CANTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_perforaciones_de_canto.py`).

- [x] Seis variantes inspeccionadas con original, 672 y superposición al 50 %. Solo se modifican B y D, sin píxeles de la referencia ni cambios de piel, suela o contorno.
- [ ] 673–675: orificios irregulares en B sin hilo, con hebra, y con un segundo hilo que queda por debajo en cruces seleccionados. Se distinguen mejor los puntos de contacto al ampliar, no se valida la lectura a tamaño final.
- [ ] 676: entradas y salidas discretas en D sin reconstruir el talón de nuevo.
- [ ] 677–678: comparación conjunta; las puntadas de B no forman todavía un cosido legible a escala final, por lo que conservamos 672.
- [ ] Siguiente: dejar de reforzar puntos sueltos en B; reconstruir el recorrido de una hebra más larga por dos o tres uniones reales, tomando como señal el giro de la cinta. Si reaparece la raya, rotar a A manteniendo los pendientes.

Rúbrica v2: L2g (0,45 nominal), L5c (0,59), M2d (0,80) y M3b (0,80); sin doble penalización, pesos efectivos no calculados, calificaciones sin cambio. FTS5 fijado y control de conjunto abierto directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y los tres scripts previos:

```bash
python estudio_sandalia_perforaciones_de_canto.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py
```

## Hebras entre uniones del cuero 679–684

**14 dic., tanda 15:00 Madrid.** Probé arcos más largos entre perforaciones en A y B, dejando que el hilo se pierda tras el cuero y reaparezca. En recorte las hebras tienen mejor continuidad, pero en el pie entero vuelven a perderse en el tono de la cinta. Se conserva 672 para B/D, 657 como control de textura, 631 de tono, 452 como base y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HEBRAS_ENCADENADAS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HEBRAS_ENCADENADAS_MICRORRECORTES.png`) · [Rojo frente a 672 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HEBRAS_ENCADENADAS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_hebras_encadenadas.py`).

- [x] Seis variantes inspeccionadas con original, 672 y superposición al 50 %. 683 cambia 356 píxeles solo en A/B; D, C, la piel y la suela están intactos.
- [ ] 679–681: aislar arco en A, hilo simple en B y después cruce de B con interrupción en la intersección.
- [ ] 682–684: cotejar dos grupos de hebras sobre el cuero, con variación de anchura y contraste. El recorte gana continuidad, pero no se adopta una nueva base.
- [ ] Siguiente: rotar al volumen del cuero de A y a la trama de caña en el canto claro. Mantener el cosido abierto; no seguir ensayando puntos o rayas en B hasta que se distinga mejor el plano que los recibe.

Rúbrica v2: L2g (0,45 nominal), L5c (0,59) y M2d (0,80); sin doble penalización, pesos efectivos no calculados, calificaciones sin cambio. FTS5 fijado y control de conjunto abierto directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y los tres scripts previos:

```bash
python estudio_sandalia_hebras_encadenadas.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py
```

## Volumen del empeine y trama de caña 685–690

**14 dic., tanda 15:30 Madrid.** La 690 hace visible la trama cruzada en el canto claro, sobre todo de punta a centro, y da más volumen al giro del cuero de A sin añadir otra raya. Se aprecia en recorte y pie entero. El cruce aún es demasiado regular y pierde lectura en el talón. Se mantiene la suela más clara, B/D de 672, 657 como control de textura, 631 de tono, 452 como base y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_TRAMA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_TRAMA_MICRORRECORTES.png`) · [Rojo frente a 672 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_TRAMA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_planos_y_trama.py`).

- [x] Seis variantes inspeccionadas con original, 672 y superposición al 50 %. 690 cambia 10.296 píxeles, 3.406 del canto. Las medianas de suela y A quedan en 181 y 165; la plataforma y la sombra de asiento no se intervienen.
- [ ] 685–686: comparar dos distribuciones anchas de luces y sombras en A antes de pintar textura. Se lee mejor el giro; no se modifican las puntadas.
- [ ] 687–688: comparar dos intensidades de haces alternos en el canto, sin editar cuero. Mejora la lectura del entramado, aún regular.
- [ ] 689–690: integrar ambas señales. Guardar 690 como estudio; no se toca el máster ni se sube la nota.
- [ ] Siguiente: romper el patrón de retícula con haces anchos y estrechos, extremos hundidos y grupos de caña orientados a las curvas de punta y talón. Sigue pendiente el cosido de las cinchas.

Rúbrica v2: L2d (0,67 nominal), L2g (0,45), L5c (0,59) y M2d (0,80); sin doble penalización, pesos efectivos no calculados, calificaciones sin cambio. FTS5 fijado y control de conjunto abierto directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y los cuatro scripts previos:

```bash
python estudio_sandalia_planos_y_trama.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py
```

## Haces de caña en punta y talón 691–696

**14 dic., tanda 16:00 Madrid.** Se ensayaron haces de ancho desigual y vueltas distintas en punta y talón sin tocar el centro de la suela ni el cuero. Se rompe algo la retícula en el recorte, pero el pie entero aún muestra un ribete regular, no la caña estratificada del original. 690 se conserva como estudio; no se toca el máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_HACES_IRREGULARES_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_HACES_IRREGULARES_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_HACES_IRREGULARES_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_haces_irregulares.py`).

- [x] Seis variantes inspeccionadas con original, 690 y superposición al 50 %. 696 cambia 1.972 píxeles solo en los extremos del canto. Medianas punta 179, talón 182, canto total 181; sombra de apoyo y plataforma intactas.
- [ ] 691: probar punta aislada; la trama se dobla, pero aún recuerda a un tejido regular.
- [ ] 692–693: en talón, variar profundidad de remates y fuerza. El tejido se distingue en recorte, pero todavía se pierde a tamaño de pie.
- [ ] 694–696: combinar extremos sin mover el centro. Conservar 690; ninguna variante sustituye al control.
- [ ] Siguiente: abandonar la retícula y dibujar haces longitudinales apilados con cruces cortos de atado y extremos partidos, sobre todo en el giro del talón. Mantener el tono claro y el cosido pendiente.

Rúbrica v2: L2g (0,45 nominal), L5c (0,59) y M2d (0,80); sin doble penalización, pesos efectivos no calculados, calificaciones sin cambio. FTS5 fijado y control de conjunto abierto directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y los cinco scripts previos:

```bash
python estudio_sandalia_haces_irregulares.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```

## Caña apilada y atados 697–702

**14 dic., tanda 16:30 Madrid.** Se ensayaron haces longitudinales y atados cortos por separado en punta y talón. Las capas se ven en el recorte, pero al quitar el trenzado de los extremos la punta queda demasiado lisa y el talón no gana lectura en el pie entero. Se conserva 690, sin cambios de nota ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANA_APILADA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANA_APILADA_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANA_APILADA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_cana_apilada.py`).

- [x] Seis variantes inspeccionadas con original, 690 y superposición al 50 %. 702 cambia 2.262 píxeles de los dos extremos del canto. Las medianas de punta, talón y canto completo se mantienen cerca de 179, 182 y 181; suela clara, plataforma y apoyo intactos.
- [ ] 697–699: haces por capas, primero aislar punta y talón, luego unir, sin atados.
- [ ] 700–702: añadir cruces cortos de atado y cotejar. Se lee mejor la dirección longitudinal en detalle, no la unión del material a escala final.
- [ ] Siguiente: conservar una parte del trenzado de 690 y superponer fibras partidas en dos grupos de cada extremo. Colocar los atados en las transiciones de capa, no sobre un tramo liso. Quedan abiertos el cosido y los demás pendientes.

Rúbrica v2: L2g (0,45 nominal), L5c (0,59) y M2d (0,80); sin doble penalización, pesos efectivos no calculados, calificaciones sin cambio. FTS5 fijado y control de conjunto abierto directamente.

Ejecutar en un directorio temporal con el PNG de 631, su lámina y los cinco scripts previos:

```bash
python estudio_sandalia_cana_apilada.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```


## Fibras partidas y atados ocultos 703–708

**14 dic., tanda 17:00 Madrid.** Se probaron fibras partidas y atados parcialmente ocultos sobre la trama de 690. En el pie entero el canto sigue demasiado uniforme y no se leen los atados como uniones; se conserva 690. La suela sigue más clara que las cinchas. Sin cambios de nota ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/imagenes/PIE_SUELA_FIBRAS_PARTIDAS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/imagenes/PIE_SUELA_FIBRAS_PARTIDAS_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/imagenes/PIE_SUELA_FIBRAS_PARTIDAS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/scripts/estudio_sandalia_fibras_partidas.py`).

- [x] Se cotejaron seis pruebas distintas con original y 690, incluida la superposición al 50 %. 708 cambia 523 píxeles, solo 5 fuera del canto en la franja de unión con la plataforma. Medianas: canto 181, punta 180, talón 182, correa A 165. Sin cambios en piel, correas, silueta ni sombra de apoyo.
- [ ] 703–705: probar extremos partidos por separado en punta y talón, y después combinarlos. Se notan cambios en detalle, no a tamaño del pie.
- [ ] 706–708: ocultar parte de los atados y combinarlos con las fibras. Las marcas no enlazan de forma legible los dos planos a escala final.
- [ ] Siguiente: rotar a B para separar el relieve del hilo del giro del canto de cuero. Dejar abierta la trama del talón, sin repetir pequeños añadidos a la misma retícula.

Rúbrica v2: L2g (0,45 nominal), L5c (0,59) y M2d (0,80). Sin doble penalización ni cambio de nota; pesos efectivos no calculados. FTS5 fijado al commit inicial.

Desde un directorio temporal, pasa el PNG de 631, su cotejo y los scripts de las series anteriores:

```bash
python estudio_sandalia_fibras_partidas.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```


## Planos de luz en suela y cinchas 709–716

**14 dic., tanda 17:30 Madrid.** La 716 da más espesor a la suela a tamaño de pie, pero la luz delantera aún parece un ribete continuo y el giro de las cinchas B y D sigue demasiado liso. Se conserva 690; 716 queda solo como estudio de luz. Sin cambios de nota ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_DE_ASIENTO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_DE_ASIENTO_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_DE_ASIENTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_planos_de_asiento.py`).

- [x] Observación previa a la pintura: el original tiene una luz interrumpida en la plataforma, una sombra corta justo debajo y una cara ancha que gira hacia la parte inferior. B y D cambian de valor con el giro del cuero, no reflejan uniformemente.
- [x] Se cotejaron ocho pruebas distintas con original y 690, incluida la superposición al 50 %. 716 cambia 13.427 píxeles. Medianas (0–255): plataforma 183, canto 176, A 165, B 168, D 160. Piel, contorno, sombra de apoyo, A y C intactos. Sin grano ni hilo nuevos.
- [ ] 709–712: aislar plataforma, canto, B y D. Las pruebas aisladas no conectan los planos del material.
- [ ] 713–716: combinar los planos de valor. En 714 se acercan demasiado los tonos de canto y B; 715 levanta el canto pero lo aplana. 716 muestra el grosor en punta y conserva la jerarquía, pero las uniones no tienen suficiente irregularidad a escala final.
- [ ] Siguiente: unir la cara clara y la que gira con un borde perdido a tramos y una sombra corta localizada, por separado en punta y talón. En B, reconstruir un pliegue definido donde apoya en la suela antes de volver al cosido.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59) y M2d (0,80). Sin doble penalización ni cambio de nota; pesos efectivos no calculados. FTS5 fijado al commit inicial.

Reproducir desde un directorio temporal con las entradas de 631 y los cinco scripts previos:
    
```bash
python estudio_sandalia_planos_de_asiento.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```


## Bordes interrumpidos entre planos 717–722

**14 dic., tanda 18:00 Madrid.** La 721 rompe el ribete claro en punta y marca un pliegue en B, pero las nuevas franjas apagan la caña y las manchas oscuras parecen pintadas encima. Se conserva 690. La 719 aísla la dirección del pliegue de B como referencia. Nota y máster intactos.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_BORDES_ENTRE_PLANOS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_BORDES_ENTRE_PLANOS_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_BORDES_ENTRE_PLANOS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_bordes_entre_planos.py`).

- [x] Observación previa: en la punta del original la cara clara se interrumpe en grupos que se solapan; en el talón los giros son más cortos y algunos bordes se pierden bajo la plataforma. B tiene un pliegue diagonal hacia la unión.
- [x] Se cotejaron seis pruebas distintas con original y 690, incluida la superposición al 50 %. 721 cambia 13.253 píxeles. Medianas (0–255): plataforma 183, canto 172, A 165, B 169, D 158. Piel, silueta, sombra proyectada, A y C intactos; el canto queda más claro que B pero con poco margen.
- [ ] 717–719: aislar punta, talón y B. La diagonal de B se entiende mejor como volumen, pero aún no como cuero cosido.
- [ ] 720–722: combinar caras cortas trazadas a mano y sombras de giro. 721 interrumpe el claro de la punta sin las manchas más marcadas de 722, pero el canto pierde bastante apariencia de caña a tamaño del pie.
- [ ] Siguiente: conservar el tejido de 690 bajo los cambios amplios de tono. Pintar cara lateral y plataforma con trazos distintos y una sombra compartida justo en la unión; cotejar la continuidad del pliegue de B aislado antes de añadir hilos.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59) y M2d (0,80). Sin doble penalización ni cambio de nota; pesos efectivos no calculados. FTS5 fijado al commit inicial.

Reproducir desde un directorio temporal con las entradas de 631 y los seis scripts previos en la misma carpeta (el de planos de asiento llama por nombre al de 690):

```bash
python estudio_sandalia_bordes_entre_planos.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py
```


## Uniones de la suela a partir del original 723–728

**14 dic., tanda 18:30 Madrid.** La 728 conserva la trama clara y añade uniones oblicuas cortas en punta y talón. Se distinguen ampliadas, pero el pliegue de B queda estrecho y los atados no conectan con claridad los planos a tamaño de pie. Se conserva 690, sin cambios de nota ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNIONES_OBSERVADAS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNIONES_OBSERVADAS_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNIONES_OBSERVADAS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_uniones_observadas.py`).

- [x] Se abrió el original del manifiesto a 1820×864. Se alineó el pie con el recorte anterior mediante transformación afín (correlación de luminancia 0,998). El original alineado solo se usa como diagnóstico. Presenta costuras oblicuas con retornos cortos en sombra y fibras longitudinales debajo, no una hilera de puntos.
- [x] Se cotejaron seis pruebas distintas con original y 690, incluida la superposición al 50 %. 728 cambia 2.803 píxeles. Medianas (0–255): plataforma 171, canto 181, A 165, B 167, D 157. Piel, silueta, sombra proyectada, A, C y D intactos.
- [ ] 723–725: aislar punta, talón y B. Se conservan los extremos claros, pero B necesita algo más que un filo acentuado.
- [ ] 726–728: combinar uniones con sombra corta de asiento y mantener la trama clara. En el pie entero el perfil interior de la suela todavía parece uniforme.
- [ ] Siguiente: medir en el recorte nativo la profundidad visible de las caras unidas y probar una transición con otra forma, no otra fila de claros pequeños. Si sigue sin leerse, rotar a D.

Rúbrica v2: L2g (0,45 nominal), L2d (0,67) y M2d (0,80). Sin doble penalización ni cambio de nota; pesos efectivos no calculados. FTS5 fijado al commit inicial.

Reproducir desde un directorio temporal con las entradas de 631, los seis scripts previos en la misma carpeta y original.png del manifiesto pie-correas:

```bash
python estudio_sandalia_uniones_observadas.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```


## Giro y asiento de las cinchas B y D 729–736

**14 dic., tanda 19:00 Madrid.** La 736 separa los planos y da más volumen en el talón, pero el brillo de B sigue demasiado largo y D aún parece pulida. Se conserva 690; 736 solo sirve de control de volumen. Sin cambios en canto de suela, nota ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_GIRO_CUERO_BD_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_GIRO_CUERO_BD_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_GIRO_CUERO_BD_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_giro_cuero_bd.py`).

- [x] Diagnóstico previo en dos recortes nativos. B gira hacia abajo en el apoyo, sobre una cuña oscura. D tiene un labio interno claro y fino con canal oscuro hacia la piel y una cara ancha hacia fuera. Son señales distintas del cosido.
- [x] Se cotejaron ocho pruebas distintas con original y 690, incluida la superposición al 50 %. 736 cambia 3.896 píxeles. Medianas (0–255): plataforma 171, canto 182, A 165, B 168, D 161. Fuera del cuero solo cambia una sombra corta de asiento en la plataforma. Piel, silueta, sombra proyectada bajo la suela, A y C intactos.
- [ ] 729–731: aislar las caras de B y D y ensayar la sombra de asiento de B.
- [ ] 732–734: combinar los anchos variables de las caras. Quedan brillos demasiado largos.
- [ ] 735–736: atenuar la cara de D, interrumpir la luz del borde interior y profundizar el giro de B. El espesor se lee mejor, pero aún no parece cuero gastado y cosido.
- [ ] Siguiente: conservar las sombras de apoyo y giro, probar por separado desgaste mate en planos anchos y claros cortos de hilos anclados. No dar a las dos piezas la misma textura uniforme.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59) y P5a (0,40). Sin doble penalización ni cambio de nota; pesos efectivos no calculados. FTS5 fijado al commit inicial.

Reproducir en un directorio temporal con las entradas de 631, los seis scripts previos en la misma carpeta y original.png del manifiesto pie-correas:

```bash
python estudio_sandalia_giro_cuero_bd.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```


## Desgaste mate y puntadas cortas en B y D 737–744

**14 dic., tanda 19:30 Madrid.** La 744 rompe tramos de brillo y ancla puntadas en B y D, pero al reducir todavía parecen arañazos. Se conserva 690, con 736 como control de volumen. Sin cambios en suela, nota ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_DESGASTE_Y_COSTURA_BD_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_DESGASTE_Y_COSTURA_BD_MICRORRECORTES.png`) · [Rojo frente a 736 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_DESGASTE_Y_COSTURA_BD_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_desgaste_y_costura_bd.py`).

- [x] Observación en el original alineado: el desgaste cruza la cara iluminada; el hilo es más fino y termina en agujeros junto a la unión. Se pintaron ambas señales por separado.
- [x] Ocho pruebas inspeccionadas frente al original nativo y a 736, incluida superposición al 50 %. 744 cambia 1.843 píxeles respecto a 736. Medianas (0–255): plataforma 171, canto 182, A 165, B 164, D 157. Solo se intervino B y D.
- [ ] 737–740: aislar desgaste mate por cincha y probar puntadas cortas sin desgaste.
- [ ] 741–744: combinar desgaste e hilo, y probar marcas direccionales más largas con sombra propia y espaciado desigual. Perforaciones y desgaste no se distinguen bien a tamaño de pie.
- [ ] Siguiente: medir el ancho y la posición del cosido respecto al giro del cuero en el original nativo. Si las dos señales no caben bien, ensayar en otra cincha en lugar de subir el contraste.

Rúbrica v2: L2g (0,45 nominal), M2d (0,80) y M3b (0,80). Sin doble penalización ni cambio de nota; pesos efectivos no calculados. FTS5 fijado al commit inicial.

Reproducir en un directorio temporal con las entradas de 631, los siete scripts previos en la misma carpeta y original.png del manifiesto pie-correas:

```bash
python estudio_sandalia_desgaste_y_costura_bd.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_giro_cuero_bd.py original.png
```


## Anchos de los planos en cinchas A y B 745–750

**14 dic., tanda 20:00 Madrid.** La 749 estrecha el oscuro de A y ensaya una sombra de solape distinta en B, pero A aún parece una banda pulida a tamaño de pie. Se conserva 690; 749 es solo un estudio de ancho de planos. Sin cambios en suela, nota ni máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_ANCHO_TONAL_AB_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_ANCHO_TONAL_AB_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_ANCHO_TONAL_AB_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_ancho_tonal_ab.py`).

- [x] Se leyeron dos cortes del original nativo alineado antes de pintar. En y330 el paso de canto interior a cara va aproximadamente de x1062 a x1068; en y360, de x1070 a x1076, en coordenadas del estudio. En 631 la banda oscura ocupa unos 12–13 px en lugar de unos 6. Son medidas locales, no permiso para mover contornos. B tiene una sombra oblicua continua bajo A.
- [x] Se cotejaron seis variantes frente al original nativo y a 690, incluida superposición al 50 %. 749 cambia 4.228 píxeles respecto a 690: 3.541 en A y 687 en B. Medianas (0–255): plataforma 171, canto 182, A 167, B 161, D 157. Solo se intervino A y B; piel, silueta, C y D intactos.
- [ ] 745–747: aislar el ancho del canto de A y el solape de B.
- [ ] 748–750: combinar valores de cara y canto con los anchos observados. Se estrecha la franja, pero la luz todavía no parece cuero gastado.
- [ ] Siguiente: conservar el canto estrecho y dividir la cara en zonas irregulares de oscuro, medio y claro según el desgaste observado, en vez de añadir otro brillo ancho al mismo eje. Cotejar ambos cantos visibles por separado.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59) y M2d (0,80). Sin doble penalización ni cambio de nota; pesos efectivos no calculados. FTS5 fijado al commit inicial; se abrió directamente el control de todas las correas para completar el contexto.

Reproducir en un directorio temporal con las entradas de 631, los seis scripts previos en la misma carpeta y original.png del manifiesto pie-correas:

```bash
python estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Masas asimétricas y sombra de giro en A y B 751–756

**14 dic., tanda 20:30 Madrid.** La 755 interrumpe el brillo de A con una zona mate ancha y una cuña oscura baja; en B ensaya una sombra corta bajo el solape. En el pie entero aún se leen como cintas lisas, no como cuero cosido. 755 queda de estudio; 690, control general. Suela, C/D, calificaciones y máster intactos. Siguiente: cotejar el borde de retorno de B y dónde se pierde su cara detrás de A; la oclusión dibujada puede dejar marca sin explicar el volumen. Si no mejora, rotar a la separación de plataforma y caña en el talón.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_MASAS_AB_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_MASAS_AB_MICRORRECORTES.png`) · [Rojo frente a 749 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_MASAS_AB_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_masas_ab.py`).

- [x] Se comparó el original nativo y 690 a escala de pie, recorte y superposición al 50 %. En el original A no tiene un brillo continuo centrado: hay claros oblicuos arriba, una cara mate amplia y un retorno inferior más oscuro. B se mete bajo A con borde oblicuo y oscuro, no con una raya paralela de lado a lado.
- [x] 751 aisló la masa mate; 752, la cuña oscura de A; 753, la oclusión corta de B. 754 combinó cinco zonas de A; 755 las unió con B; 756 probó mayor amplitud. Las seis se inspeccionaron. La 756 ensucia el retorno y la 755 distingue más valores, pero B sigue pareciendo una cinta curva sin canto convincente y A todavía no parece cuero cosido al reducir.
- [x] 755 cambia 4.068 píxeles desde 749 (3.413 en A, 655 en B). Medianas en 0–255: plataforma 171,2, canto 181,8, A 164,2, B 161,6, D 157,1. No se repintó la referencia y el dif no afecta C/D, piel, suela ni silueta.
- [ ] La unión B/A y el material completo quedan abiertos. No añadir puntadas ni grano para tapar un fallo de volumen.
    
Rúbrica v2: L2d (0,67 nominal), L5c (0,59), M2d (0,80), M3b (0,80). Sin doble penalización, cambio de nota o cálculo de pesos efectivos. FTS5 sincronizado al commit inicial y control de las correas leído directamente para cubrir lo omitido.

Reproducir con los mismos archivos de la prueba 749 en un directorio temporal; anteponer el script 749 a sus argumentos.

```bash
python estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Unión de B y planos del talón 757–762

**14 dic., tanda 21:00 Madrid.** En 761 la sombra de B sigue su borde inferior en vez de cruzarle la cara por el medio; en el talón se distinguen los planos ampliados, pero el pie entero aún muestra un ribete. 761 es estudio, 690 sigue de control y el máster no se tocó.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNION_B_TALON_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNION_B_TALON_MICRORRECORTES.png`) · [Rojo frente a 755 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNION_B_TALON_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_union_b_talon.py`).

- [x] Se compararon el pie entero, B aislada, el talón y la superposición al 50 %. En el original el canto bajo B tiene relieve visible y converge con A; en el estudio el arco deja un hueco distinto. El borde de la suela original parece construido por capas; la banda clara del estudio es continua.
- [x] 757 probó cara y borde relativo a la forma real de B; 758 añadió el contacto localizado con A. 759 aisló plataforma y sombra; 760 añadió haces a la cara del talón. 761 combinó las dos zonas y 762 ensayó más contraste: endurece el ribete, no recupera el tejido.
- [x] La 761 cambia 2.716 píxeles desde 755: B 1.506, plataforma 709 y flanco 501. Las medianas de plataforma y flanco (171,9 y 181,2) siguen sobre A/B/D (164,2 / 162,5 / 157,1). A, C/D, piel, punta y máster intactos.
- [ ] Pendiente: localizar en el solape cuáles separaciones corresponden a contacto y cuáles a que la geometría difiere. El tono solo no resuelve ese hueco. En el talón, ensayar los haces como unidades con terminación y retorno, no añadir contraste a la banda continua.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59), M2d (0,80) y P5a (0,40). Sin doble penalización, nota nueva ni estimación de pesos efectivos. FTS5 fijado al commit inicial y checklist y control de las correas abiertos directamente.

Reproducir con los mismos archivos que en 755 en un directorio temporal; pasar ambos scripts previos en el orden indicado.

```bash
python estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Haces del talón y mapa del solape de B 763–768

**14 dic., tanda 21:30 Madrid.** 766 distingue varios haces en el recorte del talón, pero en el pie entero aún manda el ribete. El mapa de B muestra que el canto y el apoyo convergen en el original; en la copia se cruzan antes de llegar al retorno. No se repintó la correa. 766 queda como estudio, 690 sigue de control y el máster queda intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_MICRORRECORTES.png`) · [Rojo frente a 761 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_CAMBIOS.png`) · [Mapa de contacto de B · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_MAPA_SOLAPE.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_suela_haces_talon.py`).

- [x] Se leyó el original nativo ampliado antes de pintar. El claro del talón se alterna con cantos cortos y alguna terminación que cruza al plano superior; la 761 tiene un claro continuo debajo. En B se marcaron dos anclas homólogas por separado (entra bajo A y retorno) y se siguió el borde bajo B y el apoyo; no se deformó la pintura ni se calcó sobre ella. El diagrama es una lectura aproximada, no una medición de distancia.
- [x] Se cotejaron 763 (caras de cuatro haces), 764 (+ flancos en sombra), 765 (+ vetas cortas y extremos), 766 (+ una transición en la punta), 767 (mayor amplitud: vuelven a parecer marcas repetidas) y 768 (relieve moderado sin punta). En 766 los extremos se individualizan al ampliar, pero no rompen el ribete a escala de pie. El intento en punta oscurece la costura, sin crear más espesor aparente.
- [x] 766 cambia 1.062 píxeles desde 761 (462 de plataforma, 600 de flanco). Medianas: 172,2 / 181,0 (plataforma / flanco), 164,2 / 162,5 / 157,1 (A/B/D). Sin cambios en correas, piel, silueta, nota ni máster.
- [ ] Pendiente: sustituir un tramo claro continuo en vez de superponerle más fibras. Cotejar también el anchísimo plano claro junto al talón. El hueco bajo B no se corrige con otra sombra interior; distinguir su geometría de la pequeña unión tonal válida.

Rúbrica v2: L2g (0,45 nominal), L5c (0,59), M2d (0,80), P5a (0,40). Sin doble penalización, nota nueva ni estimación de pesos efectivos. FTS5 fijado al commit inicial; se consultaron checklist y control de correas.

Reproducir en un directorio temporal con los mismos archivos que en 761 y este script; pasar los tres scripts previos en el orden indicado.

```bash
python estudio_suela_haces_talon.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Reconstrucción del canto del talón 769–774

**14 dic., tanda 22:00 Madrid.** En 773 se sustituyó parte del canto con valores locales y se ensayó una sombra más ancha en la plataforma. La línea más clara quedó fuera de esa sustitución: en el pie entero aún manda el ribete. 773 queda en estudio; 690, control general. No cambiaron las correas ni el máster.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_RECONSTRUIR_CANTO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_RECONSTRUIR_CANTO_MICRORRECORTES.png`) · [Rojo frente a 761 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_RECONSTRUIR_CANTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/scripts/estudio_suela_reconstruir_canto.py`).

- [x] Se compararon el pie entero, el recorte de talón y la superposición al 50 %. En el original la luz superior se rompe cuando el material gira y se ata; la 761 tiene un claro corrido y una junta oscura casi paralela. La plataforma de la copia además parece plana al lado del talón.
- [x] 769/770 sustituyeron una banda usando tonos adyacentes del mismo flanco de la 761 (sin píxeles de la referencia). 771 probó cuatro tramos nuevos en esa banda; 772 aisló la sombra de plataforma; 773 combinó las dos zonas y 774 aumentó amplitud. Las seis se inspeccionaron. La 773 contiene dos zonas distinguibles ampliadas, pero la cresta clara verdadera sigue encima de la banda sustituida; aumentar fuerza en 774 no la corta y oscurece la plataforma.
- [x] Frente a 761 hay 1.895 cambios de píxel: 1.440 en plataforma y 455 en flanco. Medianas: 170,0 y 182,0, frente a A/B/D 164,2 / 162,5 / 157,1. Piel, punta, silueta y correas sin cambios.
- [ ] Pendiente: localizar la cresta tonal por separado del cosido y verificar que la futura máscara cubra la causa, no la zona vecina. Rotar a D antes de repetir otra prueba de la misma banda.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59), M2d (0,80). Sin doble penalización, nota nueva ni estimación de pesos efectivos. FTS5 fijado al commit inicial y cotejado con las fichas del caso.

Reproducir en un directorio temporal con los mismos archivos que en 761 y el script nuevo; pasar los tres scripts previos en el orden indicado.

```bash
python estudio_suela_reconstruir_canto.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Giro de la correa D y asiento en el talón 775–780

**14 dic., tanda 22:30 Madrid.** 779 rompe parte del brillo de D y coloca una sombra corta bajo el apoyo. El cambio se lee ampliado, pero a tamaño de pie D todavía parece una curva lisa, sin el canto de cuero del original. 779 queda en estudio, 690 sigue de control general y el máster no se tocó.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/imagenes/PIE_CORREA_D_ASIENTO_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/imagenes/PIE_CORREA_D_ASIENTO_MICRORRECORTES.png`) · [Rojo frente a 761 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/imagenes/PIE_CORREA_D_ASIENTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/scripts/estudio_correa_d_asiento.py`).

- [x] Se compararon el pie entero, el giro alto de D, su asiento y la superposición al 50 %. En el original el canto interior estrecho se oscurece donde vuelve hacia el talón; la cara iluminada es ancha a tramos. En 761 el claro de cara y el de apoyo se unen en una curva lisa.
- [x] 775 probó la cara mate; 776, la separación de facetas de giro; 777, solo la sombra de asiento. 778 combinó giro y sombra; 779 añadió un reflejo corto sobre la plantilla; 780 aumentó amplitud y volvió a endurecer el borde. Las seis se inspeccionaron. La 779 separa cara y asiento en recorte, sin recuperar el carácter del cuero en el pie entero.
- [x] 779 cambia 1.630 píxeles desde 761 (1.295 en D, 335 en plantilla). Medianas: 171,5 y 181,2 (plataforma/flanco) frente a 164,2 / 162,5 / 158,1 (A/B/D). Se conservaron A/B/C, piel, silueta y canto de caña. No se usaron píxeles del original.
- [ ] Pendiente: ubicar y medir de forma independiente la franja del canto interior en varios cortes del giro. No añadir cosido sobre el brillo regular que queda.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59), M3b (0,80) y P5a (0,40). Sin doble penalización, nota nueva ni estimación de pesos efectivos. FTS5 fijado al commit inicial y cotejado con las fichas del caso.

Reproducir en un directorio temporal con los mismos archivos que en 761 y el script nuevo; pasar los tres scripts previos en el orden indicado.

```bash
python estudio_correa_d_asiento.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Cortes de luz en D y en el talón 781–786

**14 dic., tanda 23:00 Madrid.** Los cortes del talón encuentran máximos a ambos lados de la junta: no hay una sola cresta que se pueda quitar de una pasada. La 785 quiebra algunos tramos, pero el pie entero aún muestra un ribete. En D persiste una diferencia de perfil, no solo de sombra. 785 queda en estudio; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_MICRORRECORTES.png`) · [Rojo frente a 779 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_CAMBIOS.png`) · [Mapa de cortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_MAPA.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_cortes_d_y_suela.py`).

- [x] Se cotejaron tres cortes transversales de D (arriba, centro y retorno) en original, 761 y 779. Los dos primeros alcanzan fondo claro en la copia mientras aún recorren el cuero de la referencia. La misma posición en el lienzo no equivale al mismo lugar de la pieza. En D solo se ensayó la sombra interior donde ya había material.
- [x] Se tomaron seis cortes verticales en torno a la junta de la 779. El máximo local cae +4, −2, +4, −3, −3 y +4 px respecto al límite de plataforma, de izquierda a derecha (x1198/1213/1228/1243/1258/1273). Los puntos rojos señalan máximos; no son una línea de cosido ni deben unirse como una única cresta.
- [x] Se inspeccionaron 781/782 (sustitución estrecha de valores del estudio), 783 (rellenos cortos de luz), 784 (solo D), 785 (ambas zonas) y 786 (mayor amplitud). 785 cambia 979 px frente a 779: 385 en D y 594 en la unión de la suela. Medianas plataforma/flanco 171,5/181,2; A/B/D 164,2/162,5/156,5. Protegidos A/B/C y el máster. No se incorporaron píxeles de la referencia.
- [ ] Pendiente: separar en el diagnóstico los máximos del labio de arriba y los de la cara lateral. No volver a intervenir D para compensar con sombra un contorno que se conserva.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59), M2d (0,80). Sin doble penalización, nota nueva ni estimación de pesos efectivos. FTS5 fijado al commit inicial y cotejado con las fichas del caso.

Reproducir en un directorio temporal con los mismos archivos que en 779 y el nuevo script; pasar los cuatro scripts previos en el orden indicado.

```bash
python estudio_cortes_d_y_suela.py estudio_correa_d_asiento.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Labio superior y plano de punta 787–792

**14 dic., tanda 23:30 Madrid.** 791 corta un tramo del claro superior del talón sin tocar el pico lateral, pero en el pie entero aún se lee el ribete. En la punta oscurece un plano de la caña sin darle el espesor de la referencia. 791 queda en estudio; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_LABIO_Y_PUNTA_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_LABIO_Y_PUNTA_MICRORRECORTES.png`) · [Rojo frente a 779 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_LABIO_Y_PUNTA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/scripts/estudio_suela_labio_y_punta.py`).

- [x] Se usaron los cortes de 781–786 para distinguir dos señales, no interpolarlas. En x1243 y x1258 la máscara cubre los picos del labio a −3 px; las tres muestras a +4 px y todo x1228 tienen cobertura cero. La punta se ensayó aparte como dos caras asimétricas, sin añadir fibras.
- [x] Se inspeccionaron 787/788, reducción del claro superior; 789, reducción con extremo claro corto; 790, dos planos de punta aislados; 791, ambas pruebas; 792, versión más fuerte. Vista ampliada, pie entero y superposición al 50 %. El ribete lateral sobrevive al cambio del labio y la prueba de punta no aumenta el espesor aparente.
- [x] 791 cambia 502 px respecto a 779 (123 en talón, 379 en punta). Medianas plataforma/flanco 171,4/180,9 frente a A/B/D 164,2/162,5/158,1. No se repintaron las correas ni se tomaron píxeles de la referencia.
- [ ] Pendiente: aparcar las correcciones de ribete y estudiar otras zonas del pie. Si se retoma la suela, reconstruir la relación de espesor y de apoyo, no retocar la misma línea.

Rúbrica v2: L2d (0,67 nominal), L5c (0,59), M2d (0,80). Sin doble penalización, nota nueva ni estimación de pesos efectivos. FTS5 fijado al commit inicial y cotejado con las fichas del caso.

Reproducir en un directorio temporal con los mismos archivos que en 779 y el nuevo script; pasar los cuatro scripts previos en el orden indicado.

```bash
python estudio_suela_labio_y_punta.py estudio_correa_d_asiento.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Sombra y flexión entre F1 y F2 793–798

**15 dic., tanda 00:00 Madrid.** 797 prueba giro sombreado en el dedo gordo y flexión corta en el segundo. La sombra aún parece una mancha en el pie entero y el segundo conserva su terminación redonda. 797 queda como estudio; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_CONTACTOS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_CONTACTOS_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_CONTACTOS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_f1_f2_contactos.py`).

- [x] Se verificó el orden con el plan de cinco dedos: F1 es el dedo ancho junto a la correa A, a la derecha del recorte; F2 es su vecino inmediato. En el original la sombra inferior de F1 se pierde hacia la luz; en F2 las marcas de falange se abren y no son paralelas. El montaje 690 conserva un F2 más redondo y marcas rectas.
- [x] Se inspeccionaron 793 (sombra F1), 794 (rebote corto), 795 (flexión F2), 796 (ambas zonas lisas), 797 (reservas de papel dentro de la sombra) y 798 (contraste mayor), con pie entero y superposición al 50 %. La 797 cambia 673 px desde 690: 501 en F1 y 172 en F2; no se tocó uña, silueta, correas, suela ni máster.
- [ ] Pendiente: la máscara de F1 produce una terminación tonal que se percibe como parche. Antes de insistir con textura, distinguir la sombra propia y la sombra proyectada bajo la punta; comprobar por separado el escalón entre F2 y F3 en vez de añadir pliegues a la misma cúpula.

Rúbrica v2: L2d (0,67 nominal), L2g (0,45), L5c (0,59). Sin doble penalización, nota nueva ni estimación de pesos efectivos. FTS5 fijado al commit inicial y cotejado con el plan anatómico y el checklist.

Ejecutar en un directorio temporal con el árbol conjunto/materiales (scripts e imágenes de 631) y original.png del manifiesto.

```bash
python estudio_f1_f2_contactos.py /ruta/a/conjunto/materiales/scripts original.png
```

## Apoyo de F1 y planos de F2 y F3 799–804

**15 dic., tanda 00:30 Madrid.** 803 comprueba la sombra sobre la plantilla y la transición entre dedos por separado. La sombra aún se separa de la punta en parte del recorrido y F2 no gana el perfil del original. 803 queda en estudio; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_APOYO_Y_PLANOS_COTEJO.jpg`) · [Microrrecortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_APOYO_Y_PLANOS_MICRORRECORTES.png`) · [Rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_APOYO_Y_PLANOS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_apoyo_f1_transicion_f2_f3.py`)

- [x] Cotejo diagnóstico: original registrado, 690, seis variantes y superposición al 50 %. F1 queda a la derecha; F2 y F3, a su izquierda.
- [ ] Apoyo de F1: 799 estrecha la proyección; 800 la ensancha; el tramo claro entre punta y sombra sigue leyendo como una separación. El borde de la suela no cambió.
- [ ] Escalón F2/F3: 801 ajusta el flanco; 802 añade luz reflejada corta. No se dibujan más pliegues; la diferencia de contorno sigue visible en la superposición.
- [ ] Integración: 803 combina caída corta y cambio de plano: 1.093 px respecto a 690 (274 de plantilla, 819 de F2/F3). 804 amplía la sombra y la convierte más claramente en una banda. A tamaño del pie ninguna es una mejora suficiente; suela, correas y 452 intactas.
- [ ] Próximo: marcar los puntos de contacto reales de F1–F3 y medir el desplazamiento del borde inferior antes de tocar sombras o grano. Si el perfil no coincide, resolver primero la geometría en una copia de estudio separada, sin alterar el máster.

Rúbrica vigente en `1c0efe6380917857dc59ad1d864de15cda7e2bc2`: P5a 0,40 (contacto), L3e 0,55 (penumbra), L3g 0,40 (continuidad), L2d 0,67 (giro). Pesos nominales, efectivos no calculados; la continuidad no vuelve a penalizar la misma falta de contacto. Sin subida de nota.

Regeneración desde el directorio de trabajo, con el original de diagnóstico y las dependencias de 690: `python /ruta/scripts/estudio_apoyo_f1_transicion_f2_f3.py /ruta/materiales/scripts original.png 803`.

## Anclas del perfil de F1 a F3 805–810

**15 dic., tanda 01:00 Madrid.** 809 acerca el borde inferior del dedo gordo al original, pero lo estira en vez de reconstruir su arco. En el pie entero aún falta el apoyo. 809 queda en estudio; 690, control general; máster intacto.

[Comparación · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_PERFIL_DISTAL_COTEJO.jpg`) · [Anclas, recorte limpio y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_PERFIL_DISTAL_ANCLAS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_perfil_distal_f1_f3.py`)

- [x] Ocho marcas visibles comparadas en la lámina registrada: dos en F3, cuatro en F2 y dos en F1. Coordenadas anotadas a mano, no una segmentación exacta. Respecto a 690, las marcas 7–8 de F1 quedan ≈3–4 px a la izquierda y 4 px más abajo; las marcas 4–5 de F2, 1–2 px más arriba. No convergen con un desplazamiento único.
- [ ] 805 empuja solo la altura de F1 y 806 añade desplazamiento lateral; las dos desplazan también el valor claro ya existente. 807 acorta el extremo de F2 y conserva las uniones laterales; 808 ajusta también el escalón con F3, pero el pie entero sigue mostrando una transición blanda.
- [ ] 809 combina las tres zonas (2.277 px desde 690); 810 exagera el ajuste vertical (2.364 px) y estira más el borde de F1. No se importaron píxeles de la referencia ni se añadieron sombras o grano; no se modificaron las cinchas. El rojo registra áreas alteradas, no aciertos.
- [ ] Siguiente: no seguir deformando el raster. Probar siluetas limpias e independientes de F1/F2 en una copia, con el plano de plantilla separado y sin volver a sombrear hasta verificar ambos arcos. Si esa reconstrucción queda bloqueada, retomar plataforma y canto de caña y giro del cuero en B/D.

Rúbrica del commit de entrada `91fde2b360f96b23668d4e9ed361c21c0b8b1010`: F1a, F1b y F1d (1,10 nominal cada una). P5a (0,40) queda pendiente como dependencia de apoyo, no vuelve a penalizar la misma desviación. Pesos efectivos no calculados; sin subida de nota.

Regeneración desde el directorio de trabajo, con el original de diagnóstico y las dependencias de 690: `python /ruta/scripts/estudio_perfil_distal_f1_f3.py /ruta/materiales/scripts original.png 809`.

## Dos arcos de apoyo F1 y F2 811–814

**15 dic., tanda 02:00 Madrid.** 813 separa los dos arcos y el plano de plantilla, pero el dibujo aún conserva el perfil anterior. Es un mapa de construcción, no una pintura corregida. 690 sigue de control y el máster está intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_COTEJO.jpg`) · [Planos independientes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_PLANOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_arcos_f1_f2.py`)

- [x] Cuatro mapas cotejados con el original, 690 y la superposición al 50 %. Las curvas delimitan solo el tramo visible; el corte superior recto es el límite del mapa, no parte del dedo.
- [ ] 811 sustituye el arco de F1 y deja el de F2; 812 hace lo contrario. En ambos, los puntos del entrante no coinciden (x1003 y x1005). No trasladar un solo arco como si la unión estuviera resuelta.
- [ ] 813 reúne ambos en (1003,387) y separa el plano receptor con una máscara de otro color. 814 baja el encuentro un píxel y aplana más F2. La 813 conserva mejor la curvatura desigual; ninguna es todavía una corrección visible en el pie limpio. No se repintó ni se deformó el raster, ni se incorporaron píxeles de la referencia.
- [ ] Siguiente: aparcar los dedos y volver al talón: separar plataforma, canto de caña y giro de B/D. Al retomar dedos, probar el encuentro de 813 en una copia pintada, no como línea sobre los valores viejos.

Rúbrica en `0713e77905174a368df8f50596116b04bcaf7da5`: F1a, F1b, F1d y F1e (1,10 nominal cada una). P5a (0,40) sigue pendiente: que dos curvas se encuentren en un mapa no demuestra apoyo. Pesos efectivos no calculados, sin subida de nota.

Regeneración desde el directorio de trabajo, con las dependencias de 690 y el original de diagnóstico: `python /ruta/scripts/estudio_arcos_f1_f2.py /ruta/materiales/scripts original.png`.

## Plantilla canto y giro del talón 815–819

**15 dic., tanda 02:30 Madrid.** 818 aclara la plantilla y separa tres masas del talón, pero el filo oscuro sigue continuo y el cuero de D pierde carácter al reducirse. Se archiva como estudio; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PLANOS_INDEPENDIENTES_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PLANOS_INDEPENDIENTES_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_talon_planos_independientes.py`)

- [x] Cotejado el talón de frente y al 50 %: en la referencia los cambios entre planos se interrumpen; en 690 el ribete oscuro cruza el área de forma casi continua. En D diverge también el recorrido hacia el asiento.
- [ ] 815 pinta una cara de plantilla más amplia; 816 cambia por separado las caras del canto; 817 ensaya el giro de D. La costura no se redibujó.
- [ ] 818 combina las tres capas (4.774 px desde 690), 819 modera la plataforma. Medianas locales de 818 sobre máscaras >0,50: 180,4 plantilla, 182,9 canto y 158,9 D. Se mantiene la diferencia de valor, pero en el pie entero persiste la línea continua y D queda más liso. Sin integración.
- [ ] Siguiente: el rojo deja una línea estrecha sin cubrir entre las máscaras de plantilla y canto. Marcar los puntos donde ese filo desaparece en el original; probar una máscara de unión que atraviese esos trechos concretos, no oscurecer toda la base. No corregir con textura el trayecto de D si el desajuste es geométrico.

Criterios del commit de entrada: L2d 0,67 (giro), L5c 0,59 (bordes tonales), M2d 0,80 (ruptura u oclusión en uniones), M3b 0,80 (perfil del reflejo); pesos nominales, efectivos no calculados. Sin subida de nota.

Regeneración desde el directorio de trabajo, con dependencias de 690: `python /ruta/scripts/estudio_talon_planos_independientes.py /ruta/scripts/estudio_f1_f2_contactos.py original.png 818`.

## Pasos de la junta del talón 820–824

**15 dic., tanda 03:00 Madrid.** 823 corta la línea del talón en dos puntos, pero los cortes suaves aíslan los segmentos oscuros y todavía parecen un ribete. El asiento de D tampoco gana el recorrido de la referencia. 690 sigue de control; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PASOS_DE_JUNTA_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PASOS_DE_JUNTA_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_talon_pasos_de_junta.py`)

- [x] Cotejo de original, 690, cinco estudios y superposición al 50 %. En 690 la guía de mínimos de la junta pasa por y347,44 / 345,80 / 334,59 / 330,39 en x1205 / 1215 / 1255 / 1265. Son coordenadas del estudio, no anclas anatómicas del original.
- [ ] 820 prueba x1198–1222; 821 prueba x1249–1271. Cada máscara cruza la junta y toma sus valores de ambos planos de 690. Aparecen dos huecos blandos en el recorte, no un borde de caña convincente a tamaño del pie.
- [ ] 822 prueba solo el asiento de D: baja el reflejo inferior sin cambiar su trayectoria. 823 combina los dos cruces y el asiento (939 px desde 690: 183, 159 y 597 respectivamente); 824 cambia su intensidad relativa. La línea pierde continuidad, pero aún se lee como ribete segmentado. El rojo identifica cambios, no aciertos.
- [ ] Siguiente: no seguir interrumpiendo el mismo ribete. Recortar el talón de la referencia y definir por separado el perfil del canto y el punto en que el cuero lo tapa. Si las geometrías no coinciden, dibujar primero el solape en estudio, sin copiar el raster ni el máster. Alternativa: retomar los arcos F1/F2 en una copia pintada si no se puede resolver el solape.

Rúbrica en `b8688724a267ddb4cbbe83ef3dbf85e0cae3aab5`: L5c 0,59 (bordes tonales), M2d 0,80 (ruptura u oclusión), L2d 0,67 (giro). Pesos nominales, efectivos no calculados. Sin subida de nota.

Regeneración desde el directorio de trabajo, con dependencias de 690: `python /ruta/scripts/estudio_talon_pasos_de_junta.py /ruta/scripts/estudio_f1_f2_contactos.py original.png 823`.

## Solape y espesor del talón 825–828

**15 dic., tanda 03:30 Madrid.** Los seis cortes muestran que el canto del original es más ancho y que D entra en el apoyo por otro recorrido. 827 ajusta el asiento pintado sin cambiar su geometría, pero no resuelve el solape. Estudio solamente; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_SOLAPE_Y_ESPESOR_COTEJO.jpg`) · [Perfiles y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_SOLAPE_Y_ESPESOR_PERFILES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_talon_solape_y_espesor.py`)

- [x] Seis cortes verticales a x1195, 1210, 1225, 1240, 1255 y 1270. Anchos visuales aproximados en el recorte registrado: original 13/15/15/14/16/15 px; 690 12/11/12/13/13/12 px. Son marcas de lo que se ve, no espesores físicos ni mediciones automáticas.
- [ ] La marca dorada de D desemboca aprox. en (1257,324) en original y (1234,320) en 690. La diferencia no es solo de tono. Parte del trayecto observado cae fuera de la máscara actual de D; un arreglo tonal no alcanza el borde adyacente de la piel.
- [ ] 825 prueba perder el borde interno sin rehacerlo; 826 ensaya giro y un apoyo claro corto; 827 combina ambos y cambia 1.074 px frente a 690 (766 en D, 308 en plantilla); 828 ensancha el asiento. En el pie entero aún se ve el tramo oscuro antiguo. No integra ninguna. No hubo pintura fuera de las máscaras previstas ni cambio en A/B/C.
- [ ] Siguiente: aparcar este solape sin más correcciones de tono. Retomar F1/F2 en copia pintada a partir del encuentro 813 con plano receptor independiente, y verificar piel/plantilla antes de sombrear. Cuando se vuelva al talón, resolver la forma en un estudio de contorno antes de añadir fibra al canto.

Rúbrica en `079fb876ddc61a68a213fc15a304df62f237e301`: F1a 1,10 (anclas), F2b 0,80 (ancho por tramo), M2d 0,80 (oclusión), P5a 0,40 (contacto como dependencia, no doble penalización). Pesos nominales, efectivos no calculados. Sin subida de nota.

Regeneración desde el directorio de trabajo, con dependencias de 690: `python /ruta/scripts/estudio_talon_solape_y_espesor.py /ruta/scripts/estudio_f1_f2_contactos.py original.png 827`.

## Arcos pintados de F1 y F2 829–833

**15 dic., tanda 04:00 Madrid.** 832 vuelve a pintar piel y plantilla por separado, sin deformar 690, y acerca el perfil distal de F1 en ampliación. La unión central sigue demasiado clara y el cambio no basta en el pie entero. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_PINTADOS_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_PINTADOS_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_aplicar_arcos_f1_f2.py`)

- [x] Cotejados cinco estudios distintos con el original, 690, recorte 1:1, ampliación y pie entero. Superposición del 50 % para 832; ninguna toma píxeles del original para pintar.
- [ ] 829 pinta F1; 830 pinta F2. La unión al centro no se resuelve con un arco aislado. 831 junta los dos con poca sombra. 832 refuerza el apoyo (925 píxeles frente a 690, 580 a partir de x1003 y 345 a la izquierda). 833 conserva la silueta de 690 con la misma sombra que 832; marca el borde, pero deja al gordo demasiado alto.
- [ ] El triángulo oscuro entre los dedos que conecta con la plantilla en la referencia no sale de oscurecer dos arcos. Trazarlo desde la oclusión entre ambos, con un borde perdido, y comprobar que la sombra no se convierte en otra raya debajo del pie. No ensanchar el oscuro a toda la piel ni tocar uñas, correas y talón.

Rúbrica en `e7761cfbdbae2105b9030d2077fb732edb86787c`: F1a/b/d/e 1,10 por criterio (anclas, curva, puntas y entrantes, borde); P5a 0,40 (contacto); L3e 0,55 y L3g 0,40 (penumbra y continuidad). Pesos nominales, efectivos no calculados. Evitar doble penalización del mismo hueco. Sin subida de nota.

Regeneración desde el directorio de trabajo, con las dependencias de 690 y 813: `python /ruta/scripts/estudio_aplicar_arcos_f1_f2.py /ruta/conjunto/materiales/scripts original.png`.

## Huecos de apoyo de F1 a F3 834–838

**15 dic., tanda 04:30 Madrid.** 837 conecta las sombras entre los dedos con la plantilla en dos huecos, sin oscurecer toda la base. Se leen mejor los dos apoyos al ampliar, pero no queda resuelto el volumen en el pie entero. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_HUECOS_DE_APOYO_COTEJO.jpg`) · [Microrrecortes y rojo frente a 832 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_HUECOS_DE_APOYO_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_huecos_apoyo_f1_f3.py`)

- [x] Cotejadas cinco variantes distintas frente a original, 690 y 832, en pie entero, recorte 1:1 y ampliación. Superposición al 50 % sobre 837. Los claros del original no se trasladaron a la copia.
- [ ] 834 pinta solo el hueco F1/F2; 835, F2/F3. 836 une ambos pares de máscaras. 837 añade dos retornos bajo F2 y F1 (cambian 819 px frente a 832: 338 a la izquierda de x985 y 481 a partir de x985). 838 conserva las sombras receptoras sin oscurecer las paredes entre dedos. Las bases se separan mejor en recorte con ambas capas, pero continúa el contraste insuficiente entre los planos de piel en el pie entero.
- [ ] Pendiente: volumen de piel, grafito y sombras de la sandalia. No repetir otro refuerzo de estos huecos. Rotar a un mapa de los dos cantos cosidos de A y su plano frontal, manteniendo su forma; comprobar en conjunto antes de volver a texturizar.

Rúbrica en `594d0edbb8bf37a9b066ba63d7e572681a671133`: P5a/b/c/d 0,40 cada uno (anclaje, ancho inicial, mínimo y pérdida lateral); L3e 0,55 y L3g 0,40 (penumbra y continuidad). Pesos nominales, efectivos no calculados; no volver a penalizar la misma unión en luz y apoyo. Sin subida de nota.

Regeneración desde el directorio de trabajo, con las dependencias de 832: `python /ruta/scripts/estudio_huecos_apoyo_f1_f3.py /ruta/conjunto/materiales/scripts original.png`.

## Canales de A y asiento de B 839–844

**15 dic., tanda 05:00 Madrid.** 843 da profundidad al arco interior de A y separa el asiento oscuro de B. El borde claro del empeine todavía parece una raya larga y B no se lee como cuero cosido en el pie entero. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CANALES_AB_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CANALES_AB_MICRORRECORTES.png`) · [Estudio 843 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CANALES_AB_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/scripts/estudio_canales_ab.py`)

- [x] Cotejados original, 690, la lámina previa de 755, las seis pruebas y la superposición al 50 %. En el original el oscuro del arco se apoya contra la piel y se pierde bajo A; la copia separa el giro del asiento de B mediante un hueco más claro. No se corrigió esa diferencia de solape con pintura sobre la piel.
- [ ] 839 prueba el giro bajo el arco de A; 840, los dos cantos del empeine; 841, la cara de A; 842, el apoyo bajo B. 843 reúne las cuatro capas (8.707 px frente a 690, 6.810 en A, 1.897 en B); 844 reduce los bordes. El arco oscuro de 843 se lee, pero el largo claro de A sigue pareciendo un ribete, y el apoyo de B no sigue la misma trayectoria que en la referencia.
- [x] No hay cambios fuera de las máscaras de A/B. Medianas de 843: A 160,20, B 163,20; se conservan plataforma y canto de 690 (171,2 y 181,8), ambos más claros.
- [ ] Siguiente: cotejar el tramo donde el canto de A deja de ser visible al cruzar el empeine. Ensayar un claro realmente discontinuo, con desaparición y reaparición de ancho y eje distintos, no otro gradiente en el mismo sitio. El cosido de cada borde y el solape de B siguen abiertos. No cambiar C, D ni suela en esa prueba.

Rúbrica en `8823db6e59217e39291aa9fd451503cb211aa5fb`: L2d 0,67 (giro), L5c 0,59 (bordes tonales), M2d 0,80 (solape), M3b 0,80 (ancho del claro). Son pesos nominales; no se calcularon efectivos ni se cambian notas. FTS5 anclado al commit inicial; el paquete dejó fuera el control de otras piezas por presupuesto y se leyó su ficha directamente.

Regeneración desde el directorio de trabajo, con las dependencias de 690: `python /ruta/scripts/estudio_canales_ab.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Claros perdidos en A y apoyo de B 845–850

**15 dic., tanda 05:30 Madrid.** 849 corta el claro largo del empeine en tres tramos y oscurece el arranque de B bajo A. El recorte gana cambios de dirección, pero en el pie entero A sigue pulida y B conserva un apoyo demasiado regular. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CLAROS_PERDIDOS_AB_COTEJO.jpg`) · [Microrrecortes y rojo frente a 843 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CLAROS_PERDIDOS_AB_MICRORRECORTES.png`) · [Estudio 849 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CLAROS_PERDIDOS_AB_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/scripts/estudio_claros_perdidos_ab.py`)

- [x] Cotejados original, 690, 843, seis variantes y superposición de 849 al 50 %. La referencia tiene claros de distinto ancho que se confunden con la cara; el contacto de B con A queda bajo un borde desplazado respecto a la copia. No se repintó la piel para simular ese contacto.
- [ ] 845 atenúa tres segmentos del claro con tonos de 690; 846 añade planos cortos con direcciones distintas; 847 ensaya cuatro masas en B; 848 reúne los dos cambios de A; 849 combina las tres capas (3.466 px frente a 843: 2.221 A y 1.245 B); 850 reduce su fuerza. El conjunto aún da dos cintas lisas, aunque se percibe algo menos la línea continua.
- [x] Se conserva el oscuro bajo el arco, las formas de A y B y todo lo externo a sus máscaras. Medianas 849: A 161,35, B 163,20; plataforma y canto quedan más claros. Sin puntadas nuevas.
- [ ] Siguiente: aparcar las franjas de A/B y volver a la forma del talón. Usar los seis cortes del canto y el trayecto de D del estudio 825–828, variar el solape visible de D en una copia antes de volver a pintar tono o fibra. Mantener registrados cosido, canto y asiento de A/B.

Rúbrica en `87d0070f82523d29cd1c9c9dfd28230d05a19bee`: L5c 0,59 (bordes perdidos), M3b 0,80 (ancho del claro), L2d 0,67 (giro), M2d 0,80 (solape). Pesos nominales, efectivos no calculados, sin subida de nota. El contexto de otras correas omitido por el presupuesto de recuperación se cotejó en su ficha.

Regeneración desde el directorio de trabajo, con las dependencias de 690 y 843: `python /ruta/scripts/estudio_claros_perdidos_ab.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png /ruta/imagenes/PIE_CANALES_AB_ESTUDIO.png`.

## Reconstrucción del solape de D 851–855

**15 dic., tanda 06:00 Madrid.** 854 corta la cola oscura que invadía la piel y prueba un nuevo asiento para D sobre la plantilla. El perfil nuevo no queda definido: la piel se enfría y aparece un parche que se ve en el pie entero. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_RECONSTRUCCION_D_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_RECONSTRUCCION_D_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/scripts/estudio_reconstruccion_solape_d.py`)

- [x] Cotejados el original, 690 y cinco pruebas al tamaño del pie, en recorte 1:1, ampliación y superposición de 854 al 50 %. El original muestra un borde que continúa hacia la plantilla en lugar de acabar en la cola oscura de 690. Los puntos de 825–828 son guías visuales, no una máscara que pueda copiarse.
- [ ] 851 recupera parte de la piel sobre la huella anterior; 852 añade el nuevo borde de D; 853 ensaya el plano receptor sin el nuevo borde. 854 combina y añade el giro (2516 px frente a 690: 1429 dentro de la máscara antigua de D y 1087 en los planos vecinos delimitados). 855 reduce la amplitud. No se repintó la referencia, ni se cambió el contorno exterior o A/B/C.
- [ ] La extrapolación por canales crea un tinte frío en la piel y tapa el giro. Sustituirla por luminosidad de una rampa sepia muestreada en la piel de 690, con cromaticidad acotada al vecindario. Acortar la máscara de piel al rastro eliminado y probar la arista de D y la sombra receptora con bordes distintos; no oscurecer toda la base.

Rúbrica en `772c4bd820b3e5b1f523d8383f727565203f7ff4`: F1a 1,10 (anclas), F2b 0,80 (ancho aparente), M2d 0,80 (solape), P5a 0,40 (contacto). Pesos nominales, efectivos no calculados, sin subida de nota. Un fallo de contacto no se penaliza dos veces.

Regeneración desde el directorio de trabajo, con las dependencias de 690: `python /ruta/scripts/estudio_reconstruccion_solape_d.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Sepia localizado en el talón de D 856–860

**15 dic., tanda 06:30 Madrid.** 859 elimina el parche frío de la prueba anterior al limitar el repintado al rastro. El borde de cuero todavía parece una curva pegada encima de la plantilla, no un apoyo en el pie entero. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_D_SEPIA_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_D_SEPIA_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/scripts/estudio_solape_d_sepia.py`)

- [x] Cotejados original, 690, el recorte de 854 y cinco pruebas de 856–860 al tamaño del pie, 1:1 y ampliadas. Superposición de 859 al 50 %. La piel de las pruebas nuevas parte de dos muestras de luminosidad en 690, con cromaticidad RGB menos luminosidad de (+7,52; −1,48; −7,48), sin extrapolar canales por separado ni copiar el original.
- [ ] 856 solo repinta el rastro; 857 añade la arista de D y 858 prueba la sombra receptora sin la arista. 859 combina (1.041 px frente a 690: 667 dentro de la máscara antigua de D y 374 fuera); 860 baja intensidad. Se conserva el sepia adyacente, pero la curva nueva no se apoya al reducirla. No se repintó la suela ni A/B/C.
- [ ] Siguiente: aparcar el talón tras dos reconstrucciones del solape. Revisar en la punta y el centro si las hileras de caña se leen como planos que giran y se montan unos sobre otros, empezando por sus bordes y sombras de contacto antes de diseñar fibra. Conservar la suela más clara que el cuero.

Rúbrica en `a5b06b8abb74cef40e3a8aef0b01cd3e685bca47`: C2a 0,40 (temperatura relativa), C5e 0,20 (sepia), L5c 0,59 (bordes tonales), M2d 0,80 (solape), P5a 0,40 (contacto). Pesos nominales, efectivos no calculados, sin subida de nota. Un fallo de contacto no se penaliza dos veces.

Regeneración desde el directorio de trabajo, con las dependencias de 690: `python /ruta/scripts/estudio_solape_d_sepia.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Caña en giro de punta a centro 861–865

**15 dic., tanda 07:00 Madrid.** 864 varía el ancho y la orientación de los haces en punta y centro. El cambio se aprecia en recorte, pero el pie entero aún muestra una tira regular. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_HACES_EN_GIRO_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_HACES_EN_GIRO_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/scripts/estudio_haces_punta_centro.py`)

- [x] Cotejados original, 690 y cinco pruebas en pie entero y recorte, con superposición del 50 % para 864. En la referencia hay claros cortos asimétricos que cruzan el límite entre plataforma y canto; en 690 el claro y la trama corren por franjas.
- [ ] 861 ensaya haces en la punta; 862, en el centro; 863 es control tonal sin haces nuevos. 864 combina ambos grupos y atenúa el patrón repetido bajo ellos (3901 px frente a 690: 2396 antes de x1020 y 1505 a partir de x1020); 865 sube el relieve. Son cambios de modelado, no un tejido terminado.
- [x] Medianas 864: canto 181.2, plataforma 171.2, por encima de las cinchas. Los píxeles cambian solo en las máscaras de caña y plataforma. Sin intervención en piel ni cuero.
- [ ] Siguiente: medir qué claros del labio original pasan al canto y dónde se interrumpe el borde, en vez de insistir con haces solo dentro del costado. Si la unión está mal colocada, ensayar primero el límite en copia, sin modificar la silueta global ni oscurecer toda la base.

Rúbrica en `02784b83b6782120cb95ef96ae4cf19b77b5a95f`: M1b 0,80 (estructura y detalle), M2b 0,80 (giro de trama), M2d 0,80 (solapes), L5c 0,59 (bordes). Pesos nominales, efectivos no calculados, sin subida de nota.

Regeneración desde el directorio de trabajo, con las dependencias de 690: `python /ruta/scripts/estudio_haces_punta_centro.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Junta de caña en punta y centro 866–870

**15 dic., tanda 07:30 Madrid.** 869 admite pintura en la junta entre la plataforma y el canto. Los antiguos oscuros se atenúan en dos tramos, pero las nuevas crestas aún parecen segmentos añadidos y no resuelven la caña en el conjunto. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_JUNTA_PUNTA_CENTRO_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_JUNTA_PUNTA_CENTRO_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/scripts/estudio_junta_cana_punta_centro.py`)

- [x] Cotejados el original, 690, el rojo de 864, cinco variantes y la superposición de 869 al 50 %. Se revisaron 14 cortes verticales registrados. Ejemplos: en x932 la cresta visual del original está cerca de y401, frente al límite de referencia de la máscara en y403,2; en x1061, cerca de y399 frente a y394,9; en x1100, cerca de y387 frente a y381,5. Son marcas de cresta y máscara, no medidas de espesor ni un traslado literal de píxeles.
- [ ] 866 ensaya punta; 867, centro; 868 elimina parte del trazo anterior sin añadir crestas. 869 combina los dos tramos (1744 px frente a 690: 879 punta, 865 centro, incluidos 200 px entre las dos máscaras anteriores); 870 da más amplitud. El corte ahora llega a la junta, pero la caña aún no envuelve el borde de forma convincente. La protección de antiguas máscaras no era el único problema.
- [x] Medianas 869: canto 180.06, plataforma 171.91, ambos más claros que las cinchas. Sin cambios en piel, cuero ni perfil externo.
- [ ] Siguiente: aparcar este borde en vez de añadir otro grupo de claros. Pasar al extremo de uno de los dedos no ensayados en 829–838. Separar boceto, sombra de giro y grano de lápiz duro; validar la forma y el conjunto antes de aplicar la textura.

Rúbrica en `5dc2ccfb6203353f07743f636c671f4479d53179`: L5c 0,59 (bordes), L2d 0,67 (giro), M2d 0,80 (solape), M2b 0,80 (orientación). Pesos nominales, efectivos no calculados, sin subida de nota.

Regeneración desde el directorio de trabajo, con las dependencias de 690: `python /ruta/scripts/estudio_junta_cana_punta_centro.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Reconstrucción integral de cuero, asiento y caña 871–874

874 repinta cuero, apoyo y suela juntos; B y D ensayan extremos que se apoyan, no otra línea sobre el canto. El cambio sí se ve en el pie entero, pero el cuero conserva manchas blandas y los asientos aún no se funden con la plantilla. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/imagenes/PIE_RECONSTRUCCION_INTEGRADA_COTEJO.jpg`) · [Microrrecortes y rojo frente a 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/imagenes/PIE_RECONSTRUCCION_INTEGRADA_MICRORRECORTES.png`) · [Estudio 874 limpio · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/imagenes/PIE_RECONSTRUCCION_INTEGRADA_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/scripts/estudio_apoyos_cuero_cana.py`)

### Ficha de observación anterior al repintado
- **Punta y centro:** cotejé la suela de punta a talón antes de acercarme. En la referencia registrada, x935/x1060/x1100 sitúan el labio aproximadamente en y402/398/389; el control da y403/395/382. No son mediciones anatómicas. El claro superior es más ancho que un hilo y el hilo gira a intervalos. La pared lateral no hereda ese claro en toda su anchura. Preservar el perfil global y la piel de los dedos; revisar la sombra bajo el borde y la relación clara de la suela frente al cuero.
- **A/B y talón:** A tapa B; un canto no debe reaparecer dentro del cruce. Seguí B hasta el tramo cercano a x1190 y D hasta el talón: el descenso del cuero exige un plano receptor, no otra franja. El detalle de la zona tapada no es verificable. Conservar la ruta de A, la vuelta de C y el lazo. Solo se ensayan ajustes de piel al lado del contacto de B/D. La ampliación del recorte permite ver si la sombra local pertenece a la piel, a la plantilla o al terreno.

### Resultado y comprobaciones
- [x] **871 y 872:** integración por tramos frente a tratamiento continuo. Ambas cambian la lectura del color pero suavizan demasiado la fibra y dejan el cuero plano. Es un fallo de ejecución, no evidencia de que haya que devolver toda la oscuridad.
- [x] **873 y 874:** 873 cambia las señales de grafito y las sombras de asiento; 874 reconstruye dos remates y limita sus sombras al plano receptor. En 874 cambian 22.993 píxeles frente a 690, 3.415 en el canto y 5.979 en la plataforma según máscaras de control; medianas Y en RGB de pantalla: 161,56/178,27 y 159,48/159,48/157,38 para A/B/D. Son alcance y jerarquía, no una nota. Se revisó la separación entre capas, el conjunto y la superposición. La reconstrucción todavía no pasa.
- [ ] **Caña y costura:** en el conjunto destacan luces dispersas, no haces que abracen el labio de forma coherente. No reponer otra retícula. Rehacer trazos guiados por la sección de los haces y reducir los claros que no tienen raíz visible.
- [ ] **Cuero y apoyo:** la cara de A sigue moteada sin suficiente carácter de cuero en recorte. En B el remate parece una punta puesta encima, y D no cierra el apoyo de forma natural. Corregir anchura, giro, sombra y continuidad de textura en la misma versión nueva; para aceptar B debe desaparecer el parche cuando se vea junto al talón.
- [ ] **Validación final:** conservar 690 como control, 452 sin modificar, sin nota nueva. Dedos, banda C, nudo y piel fuera de las sombras locales no se repintaron.

Rúbrica v2: L2d 0,67 (giro), L5c 0,59 (bordes), P5a 0,40 (contacto), M1b 0,80 (escalas), M2c/M2d 0,80 cada uno (escorzo y uniones), M3b 0,80 (brillo). Pesos nominales, efectivos no calculados, sin doble penalización. El diagnóstico integral en chat informó este ensayo, no cuenta como prueba ciega.

**Reproducción:** fija entradas a `919f01047948d3b22a965bdd3afbfd7f8ca88857`, prepara el grupo pie-correas y usa el original 30e1717b. Desde un directorio externo:

    python estudio_apoyos_cuero_cana.py <estudio_f1_f2_contactos.py> <conjunto/materiales/scripts> <original.png> <directorio-de-salida>

## Correa B desde el cruce al asiento 875–880

880 prolonga y ensancha B desde el cruce bajo A hasta la plantilla. El extremo gana un oscuro de asiento en recorte, pero el pie entero aún muestra una tira demasiado ancha en la salida de A y una transición blanda en la plantilla. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/imagenes/PIE_B_CRUCE_Y_ASIENTO_COTEJO.jpg`) · [Microrrecortes y rojo frente a 874 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/imagenes/PIE_B_CRUCE_Y_ASIENTO_MICRORRECORTES.png`) · [Estudio 880 limpio · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/imagenes/PIE_B_CRUCE_Y_ASIENTO_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/scripts/estudio_b_de_cruce_a_asiento.py`)

**P-02 · Plan:** la pieza debe salir de debajo de A con espesor y asentarse sobre la plantilla sin halo. Antes de pintar cotejé la zona y sus vecinos; x1140 tiene aristas aproximadas en y281 y y319 y la vuelta cerca de x1180 ocupa y308 a y346 en la referencia registrada. Son anclas de dibujo, no un objetivo de anchura uniforme. La parte de B que queda detrás de A no es verificable. A, C, D y silueta protegidos por máscara.

| Nivel | Control 874 → objetivo → 880 | Estado y corrección |
|---|---|---|
| 1 · Rasgo | 874 termina en punta fina; se quiere una vuelta con cara, filo y cosido. 880 añade la cara, variación local y sombra de giro. 5.348 píxeles cambian; 4.294 en el plano nuevo y 785 en la máscara de plataforma, con solapes entre recuentos. Mediana Y de B 162,48, no una nota. | Parcial: aún faltan entradas claras del hilo y fuentes de luz más definidas en el canto. |
| 2 · Unión | El extremo de 874 se lee añadido. En 875–878 aparece un corte abrupto en la salida bajo A; 879 y 880 moderan ese corte y trabajan el borde del remate, pero el extremo aún se funde de forma blanda. | Desviación: comparar dos cortes de apoyo compartidos entre B y la plataforma y reconstruirlos juntos. |
| 3 · Pie | El cambio se ve más que en 874, pero B gana demasiada presencia debajo de A y no transmite el peso del original. | No pasa: reducir la entrada y marcar el giro que termina en la plantilla, no aumentar ruido. |
| 4 · Escena | No medida esta versión. | Pendiente; no marcar ni cerrar. |

Rúbrica v2: F2b 0,80 (ancho por secciones); L2d 0,67 (giro); L5c 0,59 (bordes); P5a 0,40 (contacto); M2d y M3b 0,80 cada uno (continuidad y brillo). No recalcular pesos efectivos ni subir notas. Próxima comprobación: desde x1100 hasta el punto de contacto, centrar el volumen hacia el plano de B, con A y plantilla como vecinos; volver a mirar el pie, después la composición. FTS5 fijado al commit inicial y cotejo visual.

    python estudio_b_de_cruce_a_asiento.py <estudio_f1_f2_contactos.py> <conjunto/materiales/scripts> <original.png> <estudio-874.png> <output>

## Secciones enlazadas del cruce y apoyos B y D 881–884

884 estrecha la salida de B en el cruce de A y ensaya un apoyo más corto en el talón de D. La costura de B se distingue algo mejor en recorte, pero aún se ve un salto en la salida y el extremo de D sigue pareciendo un ribete. Estudio sin integrar; 690, control general; máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_COTEJO.jpg`) · [Microrrecortes y rojo frente a 880 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_MICRORRECORTES.png`) · [Mapa previo de secciones · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_SECCIONES.png`) · [Estudio 884 limpio · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/scripts/estudio_secciones_receptor_b_d.py`)

**Observación previa.** La vista amplia del cruce permite seguir la cara antes del apoyo; el empalme no es una cinta de ancho uniforme. Para B, marqué pares de bordes cerca de x1092 (y277/309), x1148 (286/322), x1172 (301/341) y x1187 (310/347), no una deformación de la foto. En D, el remate debe girar sobre la cara alta de la suela y la sombra debe caer en ese plano: marqué el tramo de x1245 a x1285 en vista con talón. La cara tapada por A y la parte oculta del remate de D no se infieren. Reabrí los dos lados de cada unión; A, C y la silueta siguen protegidos.

| Acción | Antes → objetivo → resultado de 884 | Estado y próxima prueba |
|---|---|---|
| P-02 · Rasgo | 880 tenía un resalto al salir de A; se pide cara más estrecha, con giro y puntadas ancladas. En 884 se reduce parte del resalto y se notan algunas puntadas en ampliación. | Parcial: aún no se distingue de forma estable el canto del cuero frente al hilo. |
| P-02 · Unión / pie | Se rehízo el plano desde el cruce hasta la plantilla. Persiste un corte visible entre A y B y el contacto queda difuso al ver el pie entero. | No pasa. La marca nueva acompaña la geometría del control más de lo que recompone la oclusión. |
| P-03 · Rasgo / unión / pie | 880 dejaba D pegada al talón. 882–884 acortan el contacto y pintan un receptor con sombra corta y puntadas. En detalle se separan dos caras, pero el filo inferior se lee como una tira clara a tamaño de pie. | Parcial en rasgo, no pasa unión/pie. No reforzar la tira; recuperar relieve de plano y espesor de las fibras. |
| P-02/P-03 · Escena | No medida esta versión. | Pendiente. |

881 es control local de B; 882–884 ensayan ambos receptores, con la misma silueta. En 884 cambian 5.891 píxeles frente a 880 (5.167 en zona B, 724 en zona D; 103 de los anteriores caen en máscara de canto). Mediana Y de plantilla 178,20: comprobación de valores, no puntuación. Rúbrica v2: F2b 0,80, L2d 0,67, L5c 0,59, P5a 0,40, M2d/M3b 0,80 cada uno (nominal; no recalcular efectivo). FTS5 fijado a la entrada y cotejo visual a dos escalas y 50 %; sin QMD. Ninguna nota sube. Como B aún arrastra el mismo defecto, no hacer otra tanda de luces en B: continuar el bloque P-04 con los perfiles, apoyo y luz de dos dedos del borde, y conservar P-02/P-03 pendientes.

    python estudio_secciones_receptor_b_d.py <estudio_b_de_cruce_a_asiento.py> <estudio_f1_f2_contactos.py> <conjunto/materiales/scripts> <original.png> <estudio-874.png> <estudio-880.png> <output>

## Dedos exteriores y valores por material 885–890

889 baja medios tonos del cuero y de la cara de caña sin oscurecer toda la sandalia. 890 mantiene ese ajuste y conserva las uñas mientras trabaja el contacto de los dos dedos exteriores; aún no recupera su encaje natural. 889 queda como control tonal de estudio, no aprobación. 690 sigue de control general y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_COTEJO.jpg`) · [Microrrecortes y rojo frente a 884 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_MICRORRECORTES.png`) · [Control tonal 889 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_CONTROL_VALOR.png`) · [Estudio 890 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/scripts/estudio_dedos_exteriores_y_valor.py`)

**Observación anterior al repintado.** En posición de imagen, el dedo exterior asoma por detrás del vecino: cara frontal corta, uña parcial oblicua, y sombra en el apoyo, no alrededor de ambos. El segundo forma una cuña más adelantada y se separa por abajo del siguiente. Se cotejó el grupo, sus recortes nativos, la plantilla y la suela a tamaño de pie. Por el aviso de Víctor se tomaron muestras en partes homólogas, no un promedio del pie. La mediana es valor Y en RGB de pantalla; R−B informa de calidez relativa, no de pigmento físico. Las caras oscuras de D y caña no están registradas con precisión de un píxel; la gran diferencia señala observación adicional, no una orden de igualar sus valores.

| Zona | Mediana 884 → original → 890 | R−B 884 / original / 890 | Veredicto |
|---|---:|---:|---|
| Cara de A | 177,3 → 156,5 → 158,3 | 15 / 14 / 15 | Más cerca por valor local; conservar trama. |
| Cara de B | 167,3 → 157,3 → 156,3 | 15 / 15 / 15 | Más cerca; no resuelve cruce ni apoyo. |
| Giro de D | 154,5 → 107,3 → 145,2 | 14 / 12 / 14 | Parcial; antes de bajar más, comprobar posición y cara receptora. |
| Piel del tobillo | 212,8 → 203,1 → 212,8 | 9 / 13 / 9 | Sin tocar: separar giro de sombra de banda. |
| Piel de dedos | 195,1 → 192,2 → 191,1 | 13 / 12 / 13 | Valor local más cerca, forma y apoyo aún fallan. |
| Plantilla | 181,5 → 177,3 → 181,5 | 15 / 15 / 15 | Sin tocar; se protege el claro de la superficie alta. |
| Cara de caña en punta | 152,3 → 95,8 → 136,5 | 15 / 10 / 15 | Medios más oscuros; los claros altos se conservan. Falta estructura. |

**Log multinivel.** P-04: 885–888 reconstruyen los dos perfiles pero lavan las uñas y fusionan las formas; 889 aisla valor y 890 prueba contacto y grafito conservando los cortes. Rasgo parcial (las uñas se leen mejor que en 888), unión no pasa (F5 aún parece rodeado por un halo), pie no pasa, escena sin medir. P-01–P-03: control tonal 889, corregir valores no mueve el cruce ni arregla el apoyo del talón; no dar por validados. 890 cambia 13.432 píxeles vs 884 (2.864 región de dedos y 10.568 zonas tonales). Valores de muestra y píxeles no equivalen a nota. Siguiente: boceto de la contraforma exterior F5/F4 y de la piel que apoya antes de resolver el nuevo borde; usar 889 únicamente como comparación de valores, no sumar a 690 sin cotejo. Tobillo queda abierto.

Rúbrica v2: F1d/e 1,10 cada uno (entrantes/silueta), F2b 0,80 (ancho), L2d 0,67 (giro), L3e 0,55 (penumbra), P5a 0,40 (contacto), M2d 0,80 (unión). Pesos nominales: no recalcular efectivos ni duplicar castigos. Control FTS5 fijado y cotejo de fuentes visuales.

    python estudio_dedos_exteriores_y_valor.py <estudio-884.png> <original.png> <output>

## Contraformas y plano receptor de F5 y F4 891–896

896 ensaya dos bordes independientes y una sombra corta sobre la plantilla. El recorte gana un plano más claro en la uña exterior, pero F5 todavía parece rodeado por un halo y el pie entero no muestra un apoyo más natural. Sin integrar; 889 se conserva como control tonal de estudio, 690 como control general y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_COTEJO.jpg`) · [Microrrecortes y rojo frente a 889 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_MICRORRECORTES.png`) · [Boceto de contraformas · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_BOCETO.png`) · [Estudio 896 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/scripts/estudio_contraformas_f5_f4.py`)

**P-04, observación y método.** Se anclaron dos puntas en el recorte nativo: el F5 asoma alto por detrás y termina cerca de (901,365); F4 se adelanta y termina cerca de (927,379) en el croquis registrado. No son puntos anatómicos ni anclas de una deformación. Se amplió el recorte para incluir el plano alto de la plantilla y su borde: el contacto no es una diagonal continua bajo todos los dedos. Anclas de uñas reevaluadas tras el primer cotejo: la placa de F5 estaba dibujada arriba y hacia fuera; en 895–896 se bajó hacia el giro visible. Se protegieron F3 y el borde exterior. Cuero, suela y ajustes por material de 889 no cambian.

| Nivel | Control 889 → objetivo → 896 | Estado |
|---|---|---|
| Rasgo | El reborde antiguo borra el pequeño giro de F5. El boceto separa la contraforma y 896 coloca uñas propias y una sombra más corta para cada dedo. El corte de la uña de F4 se lee más blando que en el original. | Parcial. |
| Unión | Se repinta el receptor donde quedaba el reborde antiguo; 480 píxeles cambian en el apoyo definido. El oscuro queda localizado, pero persiste un claro estrecho en el flanco del pequeño. | No pasa; falta casar su borde con el plano de plantilla. |
| Pie | 3.277 píxeles cambian frente a 889; al alejarse no mejora lo suficiente la lectura del peso. | No pasa. El alcance no es calidad. |
| Escena | No medida para este estudio. | Pendiente. |

891–894 prueban receptor y relleno, 895 desplaza la placa hacia su plano observado, 896 conserva más detalle dorsal y reevalúa el encaje. FTS5 fijado a la entrada y relectura de la ficha de cinco dedos y de la rúbrica. Rúbrica v2: F1d/e 1,10 (arcos/silueta), F2b 0,80 (ancho local), P5a 0,40 (contacto), L2d 0,67 (giro), L3e 0,55 (penumbra), L5c 0,59 (bordes). Son pesos nominales; no subir notas. **Cambio de mecanismo:** ya fallaron el relleno completo y la limpieza local. No sumar otra sombra a F5. Rotar a P-03 y estudiar D/plantilla/canto con tres cortes por cara y lectura cromática separada; conservar P-04 abierto.

    python estudio_contraformas_f5_f4.py <control-889.png> <estudio-890.png> <original.png> <output>

## Caras homólogas y apoyo del talón de D 897–901

901 retira gran parte de la cola oscura que invadía la piel y separa tres caras del talón. La vuelta de D se lee mejor, pero aún no entra en la plantilla con naturalidad y el tramo de terreno junto al talón sigue demasiado claro. Estudio sin integrar; 889 se conserva como control tonal, 690 como control general y el máster intacto.

[Cotejo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_COTEJO.jpg`) · [Microrrecortes y rojo frente a 889 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_MICRORRECORTES.png`) · [Mapa de muestras · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_SECCIONES.png`) · [Estudio 901 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/scripts/estudio_talon_caras_homologas.py`)

**P-03, observación previa.** En recorte amplio, el oscuro viejo se mete en la piel por delante de D; no es una cara de cuero más. Comparé tres secciones por cara visible de D: alta, giro y remate. El marco de 889 es más estrecho en el lado derecho que el original registrado, de modo que no se heredó la silueta de éste ni se trasladaron píxeles. La cara alta no está lavada; el lavado se ve en parte del giro. Separé piel limpia, rastro a corregir, plantilla, canto y terreno. En 901 se preservaron A/B/C, dedos, silueta y terreno fuera del conjunto protegido.

| Cara | Mediana Y 889 → original → 901 | R−B, mismo orden | Veredicto local |
|---|---:|---:|---|
| D alta | 157,5 → 162,8 → 156,3 | 15 / 14 / 14 | No oscurecer por regla global. |
| D giro | 175,3 → 127,4 → 169,3 | 14 / 12 / 14 | Tras reconstruir, parte de la caja antigua ya cae sobre otra cara; diferencia diagnóstica, no objetivo de pigmento. |
| D baja | 154,5 → 135,1 → 138,3 | 15 / 13 / 14 | Más cerca en la muestra, sin acreditar todo el cuero. |
| Piel limpia | 189,6 → 213,3 → 189,6 | 11 / 12 / 11 | Se deja sin toque como control. |
| Rastro sobre piel | 145,5 → 193,6 → 198,3 | 14 / 13 / 14 | Se corrige el oscuro espurio; la nueva luz no debe extenderse más. |
| Receptor | 166,5 → 168,2 → 155,6 | 15 / 15 / 14 | Se enfría y oscurece un poco de más; pendiente recalibrar luz y borde. |
| Canto de caña | 160,5 → 137,1 → 152,3 | 15 / 12 / 14 | Parcial; falta textura con espesor y atados. |
| Terreno | 231,4 → 201,6 → 231,4 | 7 / 11 / 7 | Sin repintar. Revisar la sombra cuando se resuelva el apoyo. |

**Prueba multinivel.** 897–900 prueban ancho de cara, sombra y receptor; 901 retira el tramo residual y retrasa el cambio de valor hacia la cara lateral. Rasgo parcial: la cola oscura desaparece en el recorte, pero las puntadas no se leen suficientemente. Unión no pasa: junto a la plantilla aparece una transición blanda y oscura. Pie parcial: se separa la piel, pero al alejarse aún se ve una cinta pegada; escena no medida. Cambian 3.161 px vs 889, 987 en la cara de D y 798 en receptor según máscaras. Rúbrica v2: F2b 0,80, L2d 0,67, L5c 0,59, P5a 0,40, M2d/M3b 0,80; nominales, efectivos no calculados, notas sin cambios. FTS5 fijado al inicio y fuentes abiertas; no se usó QMD. **Siguiente:** no oscurecer todo el talón. Abrir P-05 para comprobar las dos caras de la banda C y la sombra real del nudo sobre la piel, conservando el retorno; D sigue pendiente y requiere reconstrucción del plano de apoyo, no más valor uniforme.


    python estudio_talon_caras_homologas.py <control-889.png> <original.png> <output>


### Cruce del amarre y contacto con el tobillo 902–906

**Observación previa.** C abraza el tobillo y se pierde bajo el amarre. La vuelta anterior tapa la raíz del cabo y la posterior reaparece a la derecha. El cabo largo se ve desde aproximadamente (1236,229) hasta (1235,317) en las coordenadas del caso; dos valores longitudinales y una sombra corta lo separan de la piel. Detrás del nudo no se ve. La 901 tenía dos U sin masa y la larga terminaba cerca de y=285.

**P-05.** 906 reemplaza los contornos vacíos por un nudo con vuelta y un cabo más largo de dos caras. Se ve en el pie entero, pero el brillo del nudo aún es continuo, queda un resto del lazo viejo y el cuero de la banda sigue regular. 906 queda de estudio sin integrar; 901 de estudio de talón; 889, control tonal; 690, control general; máster intacto.

- [ ] **N1, rasgo · parcial (L2d 0,67; L2g 0,45; M3b 0,80).** 902–905 aún parecen un tubo; 906 separa caras. Medianas por ventana local alineada, 901 → original → 906 (Y′ a 8 bits): nudo 84,8 → 134,6 → 133,1; cabo 187,9 → 142,2 → 138,8 (901 muestreaba piel por falta de cabo); banda 78,6 → 108,1 → 97,6. No equivalen a notas.
- [ ] **N2, unión · no pasa (P3a 0,50; P5a 0,40; M2d 0,80; L3e 0,55).** Se ve la vuelta por delante del cabo, pero queda una marca del contorno viejo junto a la vuelta derecha. La sombra aún no explica de forma limpia la transición banda → nudo → piel.
- [ ] **N3, pie · parcial.** La lazada gana peso a tamaño nativo. 4.279 píxeles cambian (3.495 con diferencia RGB máxima ≥ 6); el recuento no mide calidad. Suela y apoyo inferior de D protegidos; quedan abiertos desgaste y cosido de C y su integración con D.
- [ ] **N4, escena · no medida.** No se reintegró en la composición ni se tocó el máster. Sin cambio de nota. Pesos nominales de la rúbrica v2; pesos efectivos no calculados.

Siguiente: cotejar el encuentro A/B y su apoyo. C queda abierto: comprobar dónde el brillo cambia de dirección al pasar de la banda a la vuelta, sin repasar el contorno.

[Cotejo y superposición al 50 % · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_COTEJO.jpg`) · [Microrrecortes y rojo vs 901 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_MICRORRECORTES.png`) · [Serie inspeccionada · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_SERIE.jpg`) · [Estudio 906 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/scripts/estudio_amarre_c.py`)

**Reproducción desde la raíz de la serie:** python scripts/estudio_amarre_c.py /ruta/base901.png /ruta/original.png imagenes. El original se registra para cotejar y muestrear, no se usa como píxel de pintura.


### Perfil y anchura de la correa C 907–911

**Observación previa.** Se midieron dos bordes y eje en siete rectas perpendiculares al eje visible del original (x1152,1166,1180,1194,1208,1222,1228). En el extremo izquierdo el borde alto queda recortado y a la derecha lo ocluye el nudo; no se extrapoló. La marca clara de la 906 no es el canto: se midió el cambio cuero → piel. El original baja más y los dos bordes curvan con continuidad.

**P-05.** 911 baja y estrecha la banda visible del tobillo preservando nudo, retorno y talón. Se acerca al original en el tramo central, pero sigue demasiado ancha en la entrada al nudo y el cuero aún no tiene su cambio de tono ni su costura natural. El tono medio se pasó de oscuro en una sección y sigue claro en otras. Estudio sin integrar ni subir nota; 906 conserva el amarre de control; 690, control general; máster intacto.

- [ ] **N1, perfil · parcial (F1a/F1b 1,10 cada una; F2b 0,80).** Anchuras dibujadas 906 → original → 911 en px: 27,9→23,3→22,0; 28,8→22,3→22,3; 28,8→21,0→19,9; 27,8→22,4→21,6; 28,2→21,6→20,7; 29,3→24,0→24,2; 30,3→23,2→28,1. El desplazamiento medio absoluto de eje baja de 11,5 a 1,1 px en esas trazas estimadas por observación, no es una segmentación automática ni una nota.
- [ ] **N2, unión y material · no pasa (L2d 0,67; L3e 0,55; M2d 0,80; P3a 0,50).** En x1228 sobra ≈4,9 px, y hay un escalón de piel en el borde alto. Medias caras homólogas Y′ (906→ref→911): x1166 162,5→124,7→157,4; x1194 150,2→146,3→123,1; x1222 134,1→111,1→130,2. Repartir el tono, no bajar o subir la banda entera.
- [ ] **N3, pie · parcial.** Los cambios de contorno son visibles al tamaño nativo; 4.875 px distintos (4.139 con ΔRGB máx. ≥6). No son una puntuación. Persisten piel demasiado plana y textura de cuero poco direccional.
- [ ] **N4, escena · no medida.** No se reintegra ni se toca el máster. Pesos nominales de rúbrica v2; efectivos no calculados.

Siguiente: revisar solo la boca del nudo desde un recorte ancho, separar dónde acaba la banda de dónde empieza la piel y construir la sombra de encaje antes de volver a A/B. No tocar las seis secciones que ya se acercan ni el nudo existente.

[Cotejo y superposición 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_COTEJO.jpg) · [Recortes y rojo frente a 906](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_MICRORRECORTES.png) · [Siete secciones](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_SECCIONES.png) · [Serie inspeccionada](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_SERIE.jpg) · [Estudio 911](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/scripts/estudio_perfil_c.py)

Reproduce desde la carpeta de la serie: python scripts/estudio_perfil_c.py /ruta/base906.png /ruta/original.png imagenes. El original es para medir y cotejar, no se usa en la pintura.


### Encaje de la banda C en el nudo 912–917

**Observación previa.** En el tramo x1220–1233, la vista amplia revela tres señales: termina el cuero, hay una sombra apretada donde entra bajo la vuelta y se abre una cuña corta sobre la piel. No son un contorno único. El extremo queda tapado por el frente del nudo. La 911 tenía un diente alto, cuero abombado en la unión y piel casi lisa debajo. Se reconstruyó solo el tramo visible y se protegió el cabo; no se inventó un retorno.

**P-05.** 917 retira parte del escalón junto al nudo y añade una cuña de sombra debajo de la banda. Mejora el encaje en el recorte, pero el giro todavía parece un tubo liso y la vuelta exterior no se separa bien de D en el pie entero. Estudio 917 sin integrar; 911 como control de perfil, 906 como control de amarre, 690 control general; máster intacto.

- [ ] **N1, perfil y valor · parcial (F1b 1,10; F2b 0,80; L2d 0,67).** El canto alto converge mejor en recorte. Tres normales en x1226/1228/1230 dan de objetivo ≈22 px; son trazas de diseño, no anchos verificados en la pintura final ni comparables directamente con los de 911 de la tanda anterior (cambió la traza). Y′ local de cara central 911→original→917: 125,4→144,2→136,1.
- [ ] **N2, contacto · parcial y no pasa (P3a 0,50; P5a 0,40; M2d 0,80; L3e 0,55).** Y′ en la entrada oscura 123,4→98,0→99,1, pero en la piel bajo la unión 193,0→86,5→122,0 y en el escalón alto 189,2→171,8→203,3. La sombra está más anclada, la piel alta aún queda demasiado clara. Núcleo de la vuelta y cabo congelados.
- [ ] **N3, pie · parcial.** Cambio en recorte más claro que en conjunto. 2.038 px distintos (1.057 con ΔRGB máx. ≥6); no son una medida de calidad. La vuelta exterior aún se pega visualmente a D.
- [ ] **N4, escena · no medida.** No se reintegra ni se toca el máster. Sin cambio de nota; rúbrica v2, pesos nominales, efectivos no calculados.

Siguiente: rotar al cruce A/B. Recuperar C solo con otro planteamiento del giro (dos caras de la vuelta, costura y relación con D), no insistir en oscurecer la misma cuña.

[Cotejo y superposición 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_COTEJO.jpg) · [Recortes y rojo frente a 911](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_MICRORRECORTES.png) · [Serie inspeccionada](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_SERIE.jpg) · [Estudio 917](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/scripts/estudio_encaje_nudo_c.py)

Reproduce desde la carpeta de la serie: python scripts/estudio_encaje_nudo_c.py /ruta/base911.png /ruta/original.png imagenes. El original es para medir y cotejar, no se usa en la pintura.


### Perfil visible y apoyo de la correa B 918–923

**Observación previa.** Bajo A no se ve el nacimiento de B. El tramo alto que sí aparece gira suavemente desde el cruce; abajo hay una cara en sombra que gira hacia la plantilla, con una cuña corta oscura separada del brillo de la suela. La 917 mostraba una arista clara al salir de A y un extremo cortado antes del apoyo de referencia. Se rehicieron perfil visible, oclusión, valores de cuero gastado y sombreado del receptor en una copia, sin rellenar detrás de A.

**Control independiente de exportación.** Las cinco normales se fijaron sobre el eje visual del original antes de pintar: (1117,293), (1134,300), (1151,306), (1168,317), (1185,327). Posiciones aproximadas en px a lo largo de cada normal a partir de la imagen limpia y su tira, con tolerancia visual de ±2–3 px. El primer valor es canto alto, el segundo canto bajo: no son las guías de pintura. «?» = valor dudoso (canto y sombra se confunden). No calcular promedio de anchos con filas sin segundo borde.

| Estación | Original | 917 limpio | 923 limpio |
| --- | --- | --- | --- |
| S1 | −19 / +18 | −9 / +19 | −20 / +19 |
| S2 | −22 / +17 | −15 / +17 | −21 / +19 |
| S3 | −23 / ? | −17 / +18 | −20 / +19 |
| S4 | −25 / ? | −16 / +17 | −23 / +19 |
| S5 | −25 / ? | ≈−15 / ? | ≈−22 / ? |

**P-02.** 923 corrige el inicio bajo A y lleva la cara de B hasta la plantilla. La curva alta se acerca al original en cinco normales tomadas sobre la exportación limpia. La salida aún tiene un claro residual y el apoyo parece un rectángulo pegado en el pie entero; la costura no se lee. Estudio 923 sin integrar ni subir nota; 917 conserva C/D; 690, control general; máster intacto.

- [ ] **N1, perfil/material · parcial (F2b 0,80; L2d 0,67; L5c 0,59).** Se acerca el canto alto, pero no se certifica el ancho hacia el apoyo. Y′ de ventanas alineadas en 917→original→923: alta 179,6→163,8→159,4; cara 151,5→145,5→141,4; vuelta 97,5→124,3→114,4. Una ventana con material desplazado no se interpreta como luminancia media del mismo cuero.
- [ ] **N2, unión · no pasa (P3a 0,50; P5a 0,40; M2d 0,80; L3e 0,55).** Cuña en receptor 167,5→83,4→124,5; aún clara y queda reborde claro fuera de la cara. En el cruce persiste una rendija clara junto a A.
- [ ] **N3, pie · parcial.** Cambio visible de trayectoria y masa, pero el remate parece aplicado. 6.658 px distintos (5.799 con ΔRGB máx. ≥6), no mide calidad; C/D y el recorrido de A protegidos.
- [ ] **N4, escena · no medida.** Pie recortado no equivale a escena; no hay integración ni cambio de nota o máster. Rúbrica v2, pesos nominales; efectivos no calculados.

Siguiente: cotejar el remate de B, su borde casi borrado al girar y la cuña oscura contigua. Medir aparte del brillo de plantilla; el problema no se resuelve añadiendo otro ribete ni ensanchando toda la cara. Preservar el tramo superior y el recorrido de A.

[Cotejo y superposición 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_COTEJO.jpg) · [Recortes y rojo frente a 917](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_MICRORRECORTES.png) · [Tiras de normales](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_NORMALES.png) · [Ubicación de estaciones](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_ESTACIONES.jpg) · [Serie inspeccionada](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_SERIE.jpg) · [Estudio 923](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/scripts/estudio_b_perfil_y_apoyo.py)

Reproduce desde la carpeta de la serie: python scripts/estudio_b_perfil_y_apoyo.py /ruta/base917.png /ruta/original.png imagenes. El original es para medir y cotejar, no se usa en la pintura.

## Giro y asiento de la correa B 924–929

**P-02.** 929 es estudio, no integración. 923 queda como control de perfil B, 690 como control general y 452 sigue intacta.

- **Observación previa.** En el original el canto doblado se pierde en una cuña oscura diagonal; la luz corta del cuero no es la misma franja clara de la suela. En 923 ambas se leen como un ribete doble alrededor de un remate plano. Borde bajo S3–S5 no separable con confianza de la sombra. No se deduce el anclaje tapado.
- [x] **Comprobado, no aprobado:** seis exportaciones 924–929 inspeccionadas a escala de detalle y pie; comparación 50 % y cinco normales fijas de 923, línea alta protegida, no se usan las máscaras como medidas. Todo fuera de la zona x1137–1224/y316–374 permanece idéntico. 2.935 píxeles cambian, 1.755 con ΔRGB máx. ≥6.
- [ ] **N1 · Rasgo, parcial.** Receptor 124,5 → 83,4 → 79,8; vuelta 114,4 → 124,3 → 127,1; remate 104,4 → 91,6 → 84,8 (Y′ mediano, 923 → original → 929). 925/926 empastan la cuña; 929 localiza mejor los valores, pero aún no transmite el canto cosido. S1–S4 altos sin desplazamiento visible; S5 sin cambio apreciable del borde alto, cambia la sombra al pie. F2b 0,80; L2d 0,67; L2g 0,45.
- [ ] **N2 · Unión, no pasa.** El asiento gana algo de sombra; la plantilla sigue plana y el claro del canto receptor separa el remate de la suela. Un valor más cercano no prueba el apoyo. Sigue la rendija bajo A. M2d 0,80; P5a 0,40; L3e 0,55; L3g 0,40.
- [ ] **N3 · Pie, parcial.** Se conserva el perfil de 923 y la jerarquía clara de la suela; en el original hay relieve continuo, aquí siguen pareciendo piezas separadas. [ ] **N4 · Escena:** no medida, el pie entero no es la escena.
- **Siguiente:** rotar a P-01, plantilla/canto, y verificar desde dónde nace el claro que separa cuero de la suela antes de otro repintado de B. Descomponer la plataforma en plano superior, giro y canto tejido; combinar volumen, sombra de contacto, caña y luces a la vez. Comprobar la continuidad cerca de A y B sin reabrir el perfil. Pesos nominales de la rúbrica vigente; no se imputan pesos efectivos.

[Cotejo 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_COTEJO.jpg) · [Recortes y rojo vs 923](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_MICRORRECORTES.png) · [Normales fijas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_NORMALES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_SERIE.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_SERIE_PIE.jpg) · [Estudio 929](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/scripts/estudio_asiento_b.py)

Desde la raíz de dibujo, con el original aparte y Pillow, NumPy y SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/scripts/estudio_asiento_b.py common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes
```

## Canto de caña y apoyo de la plantilla 930–935

**P-01.** 935 es un estudio, no está integrado. Controles: 929 para el asiento B, 923 para el perfil B y 690 general. 452 intacta.

- **Observación previa.** En el original los claros puntuales del labio y los atados cruzan hacia el canto oscuro; este tiene capas de haces, separaciones y huecos. En 929 una franja clara continua separa la plantilla lisa del canto. El recorte abarca punta tardía, bajo A y bajo B; no alcanza todo el talón. Las curvas del script delimitan pintura; no son mediciones del perfil original.
- [x] **Comprobado, no aprobado:** seis exportaciones 930–935 a escala de recorte y pie. 935 combina tres orientaciones/capas de fibra, sombras de haces y atados sobre el giro; respeta piel, recorridos de correas, silueta y cuña receptora. 5.805 píxeles cambian, 4.927 con ΔRGB máx. ≥6. La superposición es diagnóstica, no aporta píxeles al estudio.
- [ ] **N1 · Rasgo parcial.** Hay haces distinguibles en vez de puro ribete; los atados siguen pequeños y no cruzan el labio con el relieve del original. Y′ 929 → original → 935: parte delantera 133,5 → 106,2 → 126,4; centro 165,5 → 175,6 → 144,4 (regresión); bajo B 146,1 → 115,0 → 119,4; cuña 79,8 → 83,4 → 79,8. Coordenadas publicadas en el script. Comparables como muestras registradas, no prueba de igualdad de plano. L2d 0,67, L2g 0,45, L5c 0,59, sin imputar peso efectivo.
- [ ] **N2 · Unión no pasa.** El centro pierde demasiado claro de cara superior; el nuevo canto se lee como pieza colocada y el calado de los atados no conecta el claro de arriba con su sombra debajo. P-02 bajo B no se cierra; M2d 0,80, L3e 0,55.
- [ ] **N3 · Pie parcial.** La textura se ve a escala del pie; punta y talón aún no continúan con este tramo. [ ] **N4 · Escena no medida.**
- **Siguiente:** reconstruir el giro y contacto bajo A con el lado de los dedos y el canto en el mismo recorte; recuperar el claro central de cara superior sin reponer el ribete continuo. Tratar los atados con entradas, salidas y sombras al cruzar el labio. Proteger las formas aprobadas y no sumar más trama a todo el canto. Si no resuelve el encuentro, mantener P-01 abierto y pasar al apoyo F1/F2.

[Cotejo 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_COTEJO.jpg) · [Recortes y rojo vs 929](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_MICRORRECORTES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_SERIE.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_SERIE_PIE.jpg) · [Estudio 935](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/scripts/estudio_cana_plantilla.py)

Desde la raíz de dibujo, con el original aparte y Pillow, NumPy y SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/scripts/estudio_cana_plantilla.py common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes
```

## Labio de la plantilla y atados 936–941

**P-01.** 941 queda en estudio; base inmediata 935, 929 control de asiento B, 923 control de perfil B y 690 control general. 452 intacta.

- **Observación previa.** En el recorte original, la plataforma clara gira hacia el costado oscuro en un labio irregular y las lazadas claras tienen hueco y sombra. Bajo A, el contacto llega más abajo que en 935. En la copia no se pueden comparar punto a punto zonas cuyo plano ha cambiado entre las dos imágenes: un píxel de suela puede caer en cuero del original.
- [x] **Comprobado, no aprobado:** seis exportaciones 936–941 cotejadas en detalle y pie; comparación 50 % de 941. Pincelada solo sobre el pie de la plantilla y banda alta del canto, piel y trayectoria de A protegidas. 3.693 píxeles cambian, 2.494 con ΔRGB máx. ≥6. La referencia entra solo en las láminas de diagnóstico.
- [ ] **N1 · Rasgo parcial.** Labio delantero (985,403) Y′ 153,1 → 191,4 → 168,1; zona centro (1064,399) 144,4 → 175,6 → 160,2 (935 → original → 941), clara recuperación local tras 935. Medidas en muestras registradas de la zona; no prueban espesor. (1066,388) y (1080,391) no se consideran equivalentes por oclusión de A en la referencia; no sirven para justificar un cambio de tono. 938 y 939 arquean el hilo pero apenas interrumpen la cara del canto. L2d 0,67, L2g 0,45, L5c 0,59.
- [ ] **N2 · Unión no pasa.** La separación claro/oscuro deja ver el giro; las lazadas aún no parecen entrar por oclusión y la unión de A con el apoyo tiene demasiado hueco. M2d 0,80, L3e 0,55, P5a 0,40; pesos nominales, no efectivos.
- [ ] **N3 · Pie parcial.** Caña y labio son visibles, pero no resuelven la falta de apoyo de los dedos. Cuña de B protegida: (1179,352) sin cambio. [ ] **N4 · Escena no medida.**
- **Siguiente:** rotar a F1/F2 (P-04). Separar sombra propia, contacto corto y sombra proyectada en la plantilla, y registrar uña, pliegue y cara lateral sin ensanchar el dedo. Antes de tocar el cuero o el labio, comprobar en la superposición qué contornos o contactos originales tienen un vecino distinto en la copia. Mantener P-01/P-02 abiertos.

[Cotejo 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_COTEJO.jpg) · [Recortes y rojo vs 935](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_MICRORRECORTES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_SERIE.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_SERIE_PIE.jpg) · [Estudio 941](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/scripts/estudio_labio_atados.py)

Desde la raíz de dibujo, con el original aparte y Pillow, NumPy y SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/scripts/estudio_labio_atados.py common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes
```

## Apoyo y giro de F1 y F2 942–947

**P-04.** 947 queda en estudio; base inmediata 941, 690 control general, 452 intacta.

- **Observación previa.** F1 es el dedo visible junto a A; F2 está a su izquierda. En el original, borde inferior escalonado, hueco estrecho entre dedos y reborde de uña interrumpido; sombra más ancha cerca del hueco y perdida bajo el dedo. En 941, dos líneas finas de separación caen abruptamente a una base casi recta. Anclas observadas: unión central aproximadamente x1006/y389 en original; donde la raya del estudio cae cerca del apoyo, x1006/y387. Contacto frontal en x1024 está aproximadamente en y392 (original), y384–386 (941), y392 (947); lecturas de imagen, tolerancia visual 2–3 px. El desplazamiento entre caras impide tratar una muestra de contacto como reflectancia de piel.
- [x] **Comprobado, no aprobado:** seis exportaciones 942–947 vistas en detalle y pie y 947 al 50 %. 3.419 píxeles cambian, 2.667 con ΔRGB máx. ≥6. A, resto de correas y labio de la suela preservados. La referencia solo entra en las láminas diagnósticas.
- [ ] **N1 · Rasgo parcial.** 942–946 dejan grano sucio con poco volumen; 947 reduce el ruido y recupera una cara ligera, borde de uña y pliegues, pero las dos uñas se parecen demasiado y el pulpejo de F1 queda redondo. Fila de muestras Y′ 941 → original → 947: frente F1 168,1 → 181,5 → 167,4; región de contacto F1 178,7 → 139,0 → 151,4; región F2 177,5 → 143,1 → 148,9. Son puntos sobre la unión registrada, no medidas de pigmento. F1b (1,10), L2d (0,67), L2g (0,45).
- [ ] **N2 · Unión no pasa.** El oscuro entre dedos se distingue; una franja clara continua en la arista inferior evita que ambas sombras parezcan un apoyo. Reabrir el vecino en plantilla. P5a 0,40; L3e 0,55; L5c 0,59, pesos nominales; no se calculan pesos efectivos.
- [ ] **N3 · Pie parcial.** Contorno local más bajo y uñas visibles, pero no se percibe bien la carga del pie. [ ] **N4 · Escena no medida.**
- **Siguiente:** reconstruir el filo en F1/F2 junto con la cara receptora, sin añadir otra franja. Detectar si el claro vive en piel o plantilla y ligar la sombra a puntos de carga; preservar una sombra lateral respirable. Si se repite el halo, rotar a C y abordar anchura y perfil de forma conjunta. P-01, P-02 y P-04 abiertos.

[Cotejo 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_COTEJO.jpg) · [Recortes y rojo vs 941](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_MICRORRECORTES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_SERIE.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_SERIE_PIE.jpg) · [Estudio 947](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/scripts/estudio_apoyos_f1_f2.py)

Desde la raíz de dibujo, con el original aparte y Pillow, NumPy y SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/scripts/estudio_apoyos_f1_f2.py common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes
```

## Perfil continuo de la correa C 948–953

**P-05.** 953 queda en estudio; base inmediata 947, 906 fue el comparativo que eligió Víctor, 690 control general y 452 intacta. 953 mostrada en chat por petición directa, tras 47 cotejos desde 906.

- **Observación previa.** Víctor confirmó la lámina del original sobre 906 al 50 %. En 947 todavía se ven un escalón arriba en el tramo medio y un ensanchamiento brusco al entrar al nudo. En el original ambos bordes cambian de dirección de manera más continua y la zona desaparece bajo el nudo. El ancho se mide perpendicular al eje del original, no en vertical.
- [x] **Comprobado, no aprobado:** seis exportaciones 948–953 cotejadas, tira con siete normales fijas sobre imágenes limpias. En x1194, bordes visibles aproximados (superior, inferior) en px: original (−14,+12), 947 (−16,+6), 953 (−11,+12); en x1166 aproximadamente (−13,+11), (−14,+6), (−11,+11). Tolerancia visual 2–3 px; subsiste un déficit de anchura aparente, no confundir con el tamaño de la máscara. Cerca del nudo un borde no es separable con confianza del cuero plegado; no inferir ancho oculto. 3.642 px distintos, 2.645 con ΔRGB máx. ≥6. Nudo y resto del pie protegidos. La referencia solo entra en los diagnósticos.
- [ ] **N1 · Rasgo parcial.** Desaparece el salto más evidente; el cuero gana continuidad, pero llega claro. Y′ 947 → original → 953: cara media x1194 123,4 → 135,6 → 134,1; entrada x1222 116,1 → 121,1 → 132,4. F1b (1,10), F2b (0,80), L2d (0,67).
- [ ] **N2 · Unión no pasa.** El encuentro con el nudo parece una vuelta redondeada y clara; las puntadas no se leen. M2d (0,80), L2g (0,45), L5c (0,59); pesos nominales, sin imputar efectivos. [ ] **N3 · Pie parcial.** El perfil corregido se distingue al tamaño del pie, no la unión resuelta. [ ] **N4 · Escena no medida.**
- **Siguiente:** reconstruir el plano de entrada al nudo y su sombra corta; mantener los dos bordes y separar el brillo del cuero de los puntos de costura. No ensanchar todo el tramo. Conservar abiertos P-01, P-02 y P-04.

[Cotejo 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_COTEJO.jpg) · [Recortes y rojo vs 947](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_MICRORRECORTES.png) · [Normales fijas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_NORMALES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_SERIE.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_SERIE_PIE.jpg) · [Estudio 953](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/scripts/estudio_perfil_continuo_c.py)

Desde la raíz de dibujo, con el original aparte y Pillow, NumPy y SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/scripts/estudio_perfil_continuo_c.py common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes
```

## Entrada al nudo y cosido de C 954–958

**P-05.** 958 recupera la sombra bajo el pliegue sin mover el perfil de 953; el nudo sigue redondo y la puntada no se lee en el pie entero. Estudio local sin integrar; 452 intacta y nota sin cambios.

- **Antes de pintar.** Separar la cara oblicua del cuero, el oscuro bajo la vuelta, el brillo quebrado de la cuerda y el contacto corto. En el original no hay una línea clara uniforme: las fibras visibles salen de pequeñas entradas más oscuras y la cuerda corta el perfil. El borde tapado no se puede medir.
- [x] **Prueba ejecutada, no aprobada:** 954 prioriza el plano, 955 el asiento, 956 el desgaste y cosido, 957 equilibra los tres y 958 añade dos planos a la vuelta visible del nudo. Se inspeccionaron las cinco exportaciones en recorte y pie entero; la 958 queda como evidencia. 1.072 píxeles cambian (671 con ΔRGB máx. ≥6). Fuera del recuadro local hay igualdad exacta. La referencia solo entra en los cotejos.
- [ ] **N1 · Rasgo parcial.** Y′ mediana de muestras 5×5, 953 → original → 958: frente 132,4 → 116,0 → 120,3; bajo el pliegue 125,4 → 86,5 → 84,1; cara del giro 149,0 → 138,1 → 143,0; apoyo 151,0 → 133,9 → 132,1. Son muestras de registro, no una medición de anchura ni prueba de oclusión. L2d (0,67), L3e (0,55).
- [ ] **N2 · Unión no pasa.** El oscuro se lee como entrada, pero la vuelta aún parece tubular y los puntos no parecen hilos anclados. M2d (0,80), L2g (0,45), L5c (0,59); pesos nominales, efectivos no imputados. Las cinco normales alejadas mantienen el perfil aparente y las dos de entrada conservan incertidumbre en el borde oculto.
- [ ] **N3 · Pie parcial.** Se aprecia el oscuro localizado, no un nudo o un cosido resueltos.
- [ ] **N4 · Escena no medida.** No se generó una composición temporal completa.
- **Siguiente:** dejar P-05 y su unión abiertos y rotar a F1/F2. Rehacer apoyo, frente iluminado y sombra propia juntos, sin convertir el halo en un ribete. Mantener P-01, P-02 y P-03 pendientes.

[Cotejo 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_COTEJO.jpg) · [Microrrecortes y rojo vs 953](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_MICRORRECORTES.png) · [Normales fijas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_NORMALES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_SERIE.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_SERIE_PIE.jpg) · [Estudio 958](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/scripts/estudio_entrada_cosido.py)

Desde la raíz de dibujo con Pillow, NumPy y SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/scripts/estudio_entrada_cosido.py common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes
```

## Posición de C sin ensanchar 983

Barrido de 114 secciones limpias con las mismas normales interpoladas en ambos dibujos: 11 centros conservan los dos bordes a ambos lados en tres secciones consecutivas (B: 5, C: 3, D: 3; A: 0). En B/D se protegieron las medidas ya logradas y la zona de la diagonal pendiente de aclaración. Las tres secciones de C son vecinas, no tres evidencias independientes del conjunto.

**(corrección) C, tramo central:** el centro medido pasa de +0,2 a +3,1 px en la misma normal, frente a +3,1 en referencia; el ancho se conserva (23,5 → 23,6 px; referencia 23,5). La exportación gana un doble borde claro y una ondulación en el extremo de la corrección. La coincidencia numérica local no justifica conservar el cambio como mejora visual.

**Estado:** 983 es una prueba de 336 píxeles cambiados, no integrada; no sube nota. No se toca el empeine ni se recorta una diagonal sin referencia homóloga; 982 permanece como base de estudio y 452 como máster intacto. N1 parcial en C; N2/N3 no aceptados, N4 sin medir.

F1b (1,10) y F2b (0,80), pesos nominales de la rúbrica v2; sin pesos efectivos, sin calificación nueva.

**Siguiente:** reconstruir el plano receptor que queda expuesto al mover ambos bordes, en lugar de repetir el mismo desplazamiento o tocar el ancho. Mantener el tramo diagonal congelado hasta saber cuál se señala.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_C_CENTRO_SIN_ENSANCHE_PIE.jpg) · [Correa C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_C_CENTRO_SIN_ENSANCHE_C.jpg) · [Medidas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medida_983.csv) · [Barrido](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/barrido_982.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_983.py) · [Detector de tramos](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/buscar_tramos_medibles.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_983.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png /path/output
```

## Anchura de B y posición de D 982

**Estado:** ambas correcciones en una sola salida, 607 píxeles cambian. La mejora está verificada en las estaciones medidas, no en toda la correa ni en el pie entero. Estudio 982, sin integración ni cambio de nota; máster 452 intacto. N1 parcial, N2/N3 no cierran el fallo, N4 sin medir.

1. (corrección) B2: el ancho pasa de 36,1 a 40,5 px; 41,6 en la referencia registrada. El centro medido no se mueve. Se atenúa el déficit de anchura, pero la unión con A conserva su reborde.
2. (corrección) D4: el centro pasa de −4,3 a −1,4 px en su normal; −1,2 en la referencia registrada. Se mantiene la anchura: 18,2 → 18,3 px. El borde interior aún lee una línea oscura y no se cierra el apoyo.

**Plan y control:** anchura proporcional objetivo de B2 (centros B2–D4) ≈40,6 px al tamaño de la 981; se amplía cada borde sin trasladar el eje. D4 se coloca respecto al registro existente, sin ensancharla, y se reconstruye por separado solo el plano descubierto. El rojo identifica cambios; la medición se hizo en limpio, con el mismo detector y normales. D3 mantiene los mismos bordes medidos de 981; no hay un ancho válido del original allí. No se resuelven B1/B3–B5, D1/D2/D5. F1b (1,10) y F2b (0,80), pesos nominales de la rúbrica v2; no se calculan pesos efectivos.

**Siguiente:** no volver a ensanchar B2 ni mover D4 por el valor local conseguido. Buscar una segunda referencia de borde medible en cada correa para resolver continuidad, sin interpretar sombra como límite.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_PIE.jpg) · [Correa B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_B.jpg) · [Correa D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_D.jpg) · [Estudio 982](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png) · [Medidas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_982.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_982.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_982.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_ESTUDIO.png /path/original.png /path/output
```

## Anchura de las cuatro correas 981

Plan: atender solo a anchura y posición de los bordes visibles en A/B/C/D; no imponer un ensanchamiento uniforme, ni estimar el material oculto. Superposición al 50 % y tiras comparables por normal.

**Estado:** cuatro perfiles y sus tramos cotejados en la misma salida 981. Se congelaron cinco normales por correa; la foto limpia manda, no la guía de deformación. Sin textura ni costura nuevas. Estudio sin integrar; ninguna mejora global verificada, máster 452 intacto. 16.226 píxeles cambian. N1/N2/N3 parciales; N4 sin medir.

1. A: el tramo medio se acerca en ancho y posición; la piel contigua se deforma, por lo que no se conserva el desplazamiento del raster.
2. B: en la estación 2 ya tenía un ancho comparable; el retoque añade ondulaciones en otros puntos del canto. No conservar como corrección de anchura.
3. C: el tramo central se ensancha; el ancho se acerca, pero el borde superior gana un quiebro antes del nudo.
4. D: el tramo medio gana ancho en el borde exterior. La boca inferior sigue mal asentada.

**Lecturas aproximadas en imagen limpia, original → 980 → 981; tolerancia ±2–3 px por borde:** A3, bordes −19/+34 → −32/+18 → −29/+25: ancho parecido a la referencia, centro aún desplazado. B2, −21/+17 → −20/+17 → −21/+16: sin diferencia resoluble. C3, −12/+14 → −8/+14 → −11/+17: ancho más cercano, centro a la derecha del original. D3, −8/+13 → −9/+4 → −9/+7: avance de alcance exterior, todavía falta ancho. A4/A5 lado de apoyo, B4/B5 borde bajo y entrada de C se dejan inciertos por fusión u oclusión. F1b (1,10) y F2b (0,80), pesos nominales de la rúbrica v2; sin nota nueva.

**Siguiente:** reconstruir los bordes de cuero y la piel receptora por separado, sin deformar la zona vecina; conservar en B los tramos cuyo ancho ya encaja y atender solo un borde medible. Usar las mismas normales para comprobar regresiones.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_PIE.jpg) · [Correa A](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_A.jpg) · [Correa B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_B.jpg) · [Correa C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_C.jpg) · [Correa D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_D.jpg) · [Normales A](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_A_NORMALES.jpg) · [Normales B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_B_NORMALES.jpg) · [Normales C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_C_NORMALES.jpg) · [Normales D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_D_NORMALES.jpg) · [Estudio 981](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_981.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_981.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_ESTUDIO.png /path/original.png /path/output
```

## Catorce encajes en una ejecución 980

Plan: corregir hueco F4/F5 y sombra del talón; agrupar otros doce cambios de forma, oclusión o apoyo. Comparación limpia y al 50 % en recortes y pie entero.

**Estado:** 14 cambios en una ejecución, desde 979, revisados en paralelo sobre la misma salida. 3.644 píxeles cambian. Sin mejora global verificada; 980 es estudio, no se integra ni sube nota. N1/N2/N3 parciales, N4 sin medir, máster 452 intacto.

1. (corrección) Hueco F4/F5: baja el contraste de la mancha, pero el hueco sigue blando.
2. (corrección) Talón: la sombra vuelve a quedar separada; no conservar.
3. Lateral del quinto dedo: el añadido abomba demasiado el borde.
4. Hueco F2/F3: sigue pesando más la raya que la separación real.
5. Cara lateral de F1: gana algo de giro al ampliar.
6. Abertura de A: se vuelve a ver otro escalón; no resuelta.
7. Pliegue distal de B: cara más localizada en recorte.
8. Remate de B: resulta más legible, no queda bien asentado.
9. Cara del nudo C: más volumen local, aún demasiado lisa.
10. Cabo de C: el recorte apenas se distingue.
11. Borde exterior de D: cambio apenas visible.
12. Plantilla delante de D: la separación vuelve a parecer una raya.
13. Cara frontal de caña: se oscurece el plano, pero sigue demasiado uniforme.
14. Borde de plantilla antes de A: claro más localizado, sin mejora clara del conjunto.

**Rúbrica v2:** F1b (1,10), F1c (1,10), F1d (1,10), P4a (0,60), P5a (0,40), P5e (0,40); pesos nominales, sin pesos efectivos ni penalización doble.

**Siguiente:** descartar el halo exterior del talón, replantear el apoyo a partir de la silueta visible y los puntos de contacto, no desde otra curva de sombra. No conservar el abombamiento del quinto dedo. Agrupar con otras zonas en una sola salida.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_PIE.jpg) · [Empeine](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_EMPEINE.jpg) · [Cordón](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_CORDON.jpg) · [Talón](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_TALON.jpg) · [Punta](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_PUNTA.jpg) · [Estudio 980](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_980.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_980.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_ESTUDIO.png /path/original.png /path/output
```

## Doce encajes en una ejecución 979

Plan previo: reconstruir la vuelta del nudo y el límite de D sin una franja clara; añadir diez cambios distintos en bordes, oclusiones y apoyos. Cotejos limpios y al 50 % en recorte y pie entero.

**Estado:** 12 cambios compuestos en una ejecución y revisados por zonas en paralelo sobre la 979, sin variantes. 3.096 píxeles cambian respecto a 978. Se corrigieron dos defectos locales, sin mejora global verificada. 979 sin integrar ni subir nota; 452 intacta. N1/N2/N3 parciales; N4 sin medir.

1. (corrección) Nudo C: recuperé la vuelta cortada; aún queda redonda.
2. (corrección) Correa D: quité la franja clara; sigue sin encajar al pie.
3. Borde inferior de B: se distingue mejor en recorte.
4. Sombra bajo B: más localizada, pero todavía no asienta la correa.
5. Cabo corto de C: bisel apenas visible.
6. Hueco detrás de C: se separa algo mejor del cuero en recorte.
7. Contorno trasero de C: el recorte es demasiado leve para juzgarlo en el pie entero.
8. Canto del talón: sigue confundiéndose con la plantilla.
9. Quinto dedo: la punta se redondeó ligeramente.
10. Hueco entre cuarto y quinto dedos: quedó demasiado oscuro.
11. Piel bajo A: sigue el escalón de la abertura.
12. Sombra del talón: salió separada de la suela.

**Rúbrica v2:** F1b (1,10), F1c (1,10), P4a (0,60), P5a (0,40), P5e (0,40); pesos nominales, sin pesos efectivos ni penalización doble. Los apoyos siguen abiertos.

**Siguiente:** reconstruir el hueco F4/F5 a partir de la geometría visible y comprobar qué parte de la sombra del talón toca realmente el canto antes de pintarla. Agrupar con otras zonas en una sola salida, sin ajustar la intensidad del mismo retoque.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_PIE.jpg) · [Empeine](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_EMPEINE.jpg) · [Cordón](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_CORDON.jpg) · [Talón](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_TALON.jpg) · [Punta](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_PUNTA.jpg) · [Estudio 979](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_979.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_979.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_ESTUDIO.png /path/original.png /path/output
```

## Diez encajes en una ejecución 978

**Estado:** 978 es un estudio de 10 cambios hechos en una única ejecución, con 2.411 píxeles cambiados frente a 973. No hay mejora global verificada, no se integra ni sube nota; máster 452 intacto. N1/N2/N3 parciales, N4 sin medir. Las cuatro láminas de detalle se cotejaron en paralelo, todas derivadas de la misma 978.

1. Salida A/B: el escalón sigue.
2. Arco de B: más continuo en recorte.
3. Remate de B: el pico bajó, pero aún se ve.
4. Entrada de C: no quedó más estrecha.
5. Nudo de C: se cortó demasiado la vuelta.
6. Lazo colgante: cierra, pero queda plano.
7. Borde interior de D: el quiebro sigue.
8. Piel dentro de D: apareció una franja clara.
9. Cuarto dedo: ganó algo de redondez, apenas visible.
10. Punta de la suela: la curva se acerca, pero queda un filo oscuro.

**Controles anteriores, no incorporados:** 974, mancha plana en A/F1; 975, el perfil F3 no mejora en el pie entero; 976, canto del talón pierde definición; 977, la corrección interior de la punta se lee como banda. Son pruebas previas a la aclaración, no el método vigente.

**Rúbrica v2:** F1b (1,10), F1c (1,10), F1d (1,10), P4a (0,60), P5a (0,40); pesos nominales, no efectivos. Un recorte mejor no cierra un apoyo en el conjunto.

**Método fijado por Víctor:** una sola salida para todos los cambios justificados; 10 como objetivo y preferiblemente 20 o más si son compatibles. Cotejar todas las zonas en paralelo sobre la misma salida y después el conjunto. Un fallo no detiene la tanda: se registra y se aborda en el siguiente lote con un cambio distinto, sin repetir variantes.

**Siguiente:** reconstruir el hueco del nudo por planos, no cortar otra franja; recuperar el límite piel–cuero de D sin una banda clara. Agrupar estos arreglos con nuevos cambios de forma localizados antes de volver a ejecutar.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_PIE.jpg) · [B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_B.jpg) · [C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_C.jpg) · [D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_D.jpg) · [Punta y F4](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_PUNTA.jpg) · [Estudio 978](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_diez_encajes.py) · [Controles 974–975](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_CUNA_A_PERFIL_F3_PIE.jpg) · [Controles 976–977](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_TALON_Y_PUNTA_PIE.jpg)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_diez_encajes.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_ESTUDIO.png /path/original.png /path/output
```

## Remate de A, contacto F1 y canto vecino 969–973

**P-01 / P-04.** Las dos formas se probaron por separado y combinadas. Los cambios se cotejaron en limpio y al 50 % en recorte y pie entero.

**Incorporado al estudio 973:**

1. A junto a F1: 968 → 973. Bajé y estreché el remate inferior de cuero hacia la plantilla. Es el cambio más visible en el pie entero; todavía se aprecia un quiebro junto al dedo.
2. Borde interno de plantilla y caña, al otro lado de A: 968 → 973. Desplacé la separación dentro de la suela sin desplazar la silueta exterior. Se distingue mejor la cara superior al ampliar; en el pie entero la transición aún es blanda.
3. Contacto F1/A: 972 → 973. Añadí una sombra corta exclusivamente en la cuña visible, no sobre toda la plantilla. La cuña pierde el claro excesivo en recorte; no equivale a arreglar el apoyo.

**Variantes de diagnóstico no adoptadas:** 969, remate cuadrado; 970, el canto cae demasiado hacia la tela; 971, combina ambos defectos; 972, controla los contornos pero deja la cuña junto a F1 demasiado clara. No se cuentan como cambios distintos de la 973.

**N1/N2/N3 parciales; N4 sin medir.** P-01 y P-04 siguen abiertos. Muestras Y′ 5×5, 968 → original → 973: cuña (1048,385) 169,5 → 77,1 → 114,6; cara de A (1073,386) 151,9 → 88,8 → 136,3; plano vecino (1136,378) 122,1 → 176,3 → 143,3. No son medidas de contorno ni acreditan la unión. El tramo oculto por A no se ha medido.

**Control:** 2.250 píxeles cambian (1.506 con ΔRGB máx. ≥6), sin cambios fuera de las máscaras verificadas. Rúbrica v2: F1b (1,10), P4a (0,60), P5a (0,40), P5c (0,40), pesos nominales; no se calcularon pesos efectivos ni se cambió la nota.

**Pendiente/no intervenido:** continuidad del canto detrás de A y oclusión F1/A; no se añadió costura ni grano, no cambian B/C/D ni el máster 452. 973 es un estudio, no base aprobada. Siguiente: establecer el punto donde el claro de la plantilla se corta de verdad bajo A y cotejarlo con la continuidad del canto, sin repasar la textura.

[A/F1 y rojo vs 968](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_A_F1.jpg) · [Canto y rojo vs 968](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_CANTO.jpg) · [Pie entero y variantes](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_PIE.jpg) · [Estudio 973](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/scripts/estudio_encaje_y_canto.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/scripts/estudio_encaje_y_canto.py common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_ESTUDIO.png /path/original.png /path/output
```

## Dedos y plantilla en planos separados 964–968

**P-04.** 968 recupera el valor de la plantilla bajo las dos yemas y separa el hueco sin repetir la deformación del soporte. Persiste el escalón bajo A y el pie entero aún no se asienta como el original. Estudio sin integrar, sin textura nueva ni cambio de nota; máster 452 intacto.

- **Antes:** repetición exacta de 963 a partir de 958. Sin sombra, la misma deformación deja la plantilla en 156,6 (F1) y 163,7 (F2), por debajo del original 169,6 y 166,4. Con sombra cae a 143,6 y 152,4. El fallo no se arregla bajando una sola sombra; 964 deja el plano receptor fijo fuera de las franjas expuestas o cubiertas.
- [x] **Comprobado, no aprobado:** inspección de 964–968 en recorte y pie entero. 964 geometría; 965 retira el filo de la piel; 966 separa el hueco y dos apoyos; 967 amplía el giro pero oscurece de más el hueco (104,8); 968 conserva la alternativa más contenida. 1.255 píxeles cambian frente a 958, 2.504 frente a 963; 940 tienen ΔRGB máx. ≥6 frente a 963. Correa A y ámbito exterior protegidos; sin píxeles del original en el estudio.
- [ ] **N1 · Silueta parcial.** El perfil de F2 se mantiene en el cotejo, sin cerrar la vuelta de F1 bajo A. El encaje de los bordes se juzgó por inspección; no se midió una nueva traza visible. F1b (1,10) y F1d (1,10), pesos nominales de la rúbrica v2; pesos efectivos no calculados.
- [ ] **N2 · Apoyo parcial.** Medianas Y′ 5×5, 958 → original → 963 → 968: bajo F1 179,4 → 169,6 → 143,6 → 173,4; bajo F2 173,1 → 166,4 → 152,4 → 168,3; hueco 149,4 → 111,6 → 132,3 → 108,6. La unión con A conserva un quiebro: las muestras no sustituyen el encaje. P4a (0,60), P5a (0,40) y L3d (0,60), nominales v2; sin pesos efectivos ni doble penalización.
- [ ] **N3 · Pie parcial.** Se reduce el halo claro, pero los dedos aún quedan montados sobre la plantilla junto a A. No se cierra P-04.
- [ ] **N4 · Escena no medida.** No se generó una composición completa.

Siguiente: conservar 968 como control tonal, cotejar el tramo donde A tapa F1 y reconstruir el plano en esa junta sin volver a oscurecer toda la plantilla. La parte oculta no se mide como contorno.

[Superposición al 50 %](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_SUPERPOSICION.jpg) · [Pie completo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_COTEJO.jpg) · [Rojo frente a 963](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_MICRORRECORTES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_SERIE_SUPERPOSICION.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_SERIE_COTEJO.jpg) · [Estudio 968](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_planos_separados.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_planos_separados.py common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_ESTUDIO.png /ruta/original.png /ruta/salida
```

## Silueta y asiento de F1 y F2 959–963

**P-04.** Con 963, la yema de F2 queda menos plana y el hueco entre dedos se desplaza hacia el original. Persisten un escalón junto a la correa y un ribete claro sobre una plantilla demasiado oscura. Sin textura nueva ni cambio de nota; máster 452 intacto.

- **Antes de intervenir:** F1 es el dedo ancho junto a A; F2 está a su izquierda. Original y 958 registrados al 50 % a la misma escala. En 958, el frente de F2 está más plano, la separación F1/F2 se desplaza visualmente hacia F2 y el arranque de A deja un escalón claro. El final oculto de F1 no es un borde medible.
- [x] **Comprobado, no aprobado:** 959–963 cotejadas individualmente en recorte y pie entero. 959 apenas mueve los frentes; 960–962 exageran algún cambio de caída o asiento; 963 conserva la forma como estudio. Un desplazamiento local del raster existente y una masa plana de apoyo, sin grano, sin brillo nuevo y sin píxeles de la referencia. 2.546 píxeles distintos, 1.041 con ΔRGB máx. ≥6; fuera del área de prueba sin cambios.
- [ ] **N1 · Silueta parcial.** Lecturas aproximadas en la imagen limpia, tolerancia 2–3 px: frente de F2 en x987, original y≈393/394, 958 y≈389/391, 963 y≈392/394. La punta de F1 no necesitaba el mismo descenso. F1b (1,10), F1d (1,10), pesos nominales.
- [ ] **N2 · Apoyo no pasa.** La parte bajo la correa conserva un escalón, el hueco entre dedos aún es blando y el borde claro persiste. Medianas 5×5 de Y′ (958 → original → 963): hueco 149,4 → 111,6 → 132,3; plantilla bajo F1 179,4 → 169,6 → 143,6; bajo F2 173,1 → 166,4 → 152,4. El descenso de valor se pasó: no es evidencia de mejor apoyo. L3e (0,55), L3g (0,40), P5a (0,40), nominales.
- [ ] **N3 · Pie parcial.** Las yemas ganan separación, pero el pie aún parece poco apoyado al tamaño final del recorte. A y el canto trenzado se conservan.
- [ ] **N4 · Escena no medida.** No se generó una composición completa.

Siguiente: reconstruir el contacto de las yemas y el retorno de F1 bajo A, con dos masas planas. No añadir grano ni redibujar uñas hasta que encaje en ambas escalas.

[Superposición al 50 % antes/después](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_SUPERPOSICION.jpg) · [Pie completo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_COTEJO.jpg) · [Rojo frente a 958](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_MICRORRECORTES.png) · [Serie recorte](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_SERIE.jpg) · [Serie pie](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_SERIE_PIE.jpg) · [Estudio 963](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_silueta_asiento.py)

Desde la raíz de dibujo con Pillow, NumPy y SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_silueta_asiento.py common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes
```

## Plano receptor de C 984

**(corrección) C:** reconstrucción de la piel que había quedado expuesta en 983. La cresta clara exterior casi desaparece en las tres normales centrales; queda un resto en el extremo y persiste la ondulación en el pie entero.

**Estado:** 25 píxeles cambian respecto a 983; sin ensanche ni nuevo desplazamiento. 984 no se incorpora ni sube nota. 982 sigue como base; máster 452 y diagonal del empeine intactos. N1 parcial en C; N2/N3 no aceptados, N4 sin medir.

Cinco normales apoyan la máscara del plano receptor, ajustado con píxeles limpios de la 982. El original solo se usa para cotejar. En 42/44/46 px del eje, el máximo gradiente claro exterior (−15 a −9,75 px) baja de 7,21/6,09/9,25 a 0/0,09/0 niveles de luminancia por px; no es una medida general de calidad. Ancho central 23,60 → 23,65 px (original 23,49). F1b (1,10) y F2b (0,80), pesos nominales v2; sin pesos efectivos ni nueva nota.

- [x] Verificado: zona exterior editada, píxeles de cuero en la máscara conservados.
- [ ] Pendiente: contorno sin ondulación en pie entero.

**Siguiente:** no repetir retoques de C. Revisar la continuidad del perfil en otros tramos visibles con medidas estables, sin mover el área pendiente de la diagonal.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/imagenes/PIE_C_RECEPTOR_RECONSTRUIDO_PIE.jpg) · [Recorte C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/imagenes/PIE_C_RECEPTOR_RECONSTRUIDO_C.jpg) · [Medidas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/datos/medida_984.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/scripts/reparar_receptor_c.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/scripts/reparar_receptor_c.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_C_CENTRO_SIN_ENSANCHE_ESTUDIO.png /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/barrido_982.csv /path/output
```

## Perfil exterior localizado de D 985

**(corrección) D, perfil exterior:** acerca el borde en el centro del tramo medible, pero añade un bulto con escalón visible en el pie entero. Se descarta el recorte local como solución.

**Estado:** 197 píxeles cambian respecto a 982; el ancla D4, C y la diagonal quedan intactas. No se mide anchura donde falta el borde interior. 985 es estudio descartado, sin nueva nota; 982 base de estudio y 452 máster intacto. N1 parcial en D; N2/N3 no aceptados, N4 sin medir.

Diez estaciones del carril exterior; no se proyecta un borde interior. Se interpola la posición exterior a igual altura; una máscara une cuero existente y fondo sin copiar píxeles del original. En la estación 32, error exterior: 5,41 → 0,41 px; en la 24 aún queda 5,32 px. La unión superior no sigue la curva del talón. D4 conserva las dos lecturas (−10,61 y +7,74 px). F1b (1,10) y F2b (0,80), pesos nominales v2; sin pesos efectivos ni nueva nota.

- [x] Verificado: D4 y zonas fuera de la máscara intactas.
- [ ] Pendiente: continuidad de la silueta y empalmes de D.

**Siguiente:** no repetir el ensanche local ni variar la rampa. Localizar los dos empalmes visibles con tobillo y apoyo para un contorno continuo antes de tocar D otra vez. Mantener el tramo diagonal sin tocar hasta aclararlo.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/PIE_D_PERFIL_EXTERIOR_PIE.jpg) · [Recorte D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/PIE_D_PERFIL_EXTERIOR_D.jpg) · [Medidas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/datos/medida_985.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/scripts/estudio_perfil_exterior_d.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/scripts/estudio_perfil_exterior_d.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/bordes_982.csv /path/output
```

## Continuidad de D tras 985

En 44 alturas fijas a 2 px, se midió cada imagen limpia sin proyectar lo oculto. La pendiente se calcula solo cuando hay tres lecturas vecinas; el punto detectado puede pertenecer a otro material. No se generó otro dibujo.

- **Corte superior de la 985:** a y=274 y 276, la 982 conserva una transición exterior y la prueba deja de pasar el detector. En y≈278–284 la medida central sí se acerca, pero no compensa la discontinuidad.
- **Empalme superior:** y=262–276 no da borde fiable en el original; la marca aislada a y=260 recae sobre cuero, no en la silueta. No hay un ancla superior que justifique pegar la curva con otra rampa.
- **Tramo inferior visible:** y=304–316 da siete lecturas comparables. Las siluetas casi coinciden en y=310 (0,01 px; por debajo del margen local) y divergen 2,38 px en y=316. Más abajo, el original salta al canto de la suela a partir de y=324, no a otra lectura de D.
- **Decisión:** conservar el control 982. El tramo inferior sirve de control de continuidad, no prueba dónde termina el cuero sobre el apoyo. Correa C y diagonal del empeine no intervenidas; sin nuevos puntos de rúbrica ni cambios en el máster.

[Continuidad del talón](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/CONTINUIDAD_PERFIL_D.jpg) · [Lecturas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/datos/continuidad_d.csv)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/scripts/diagnosticar_continuidad_d.py /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/PIE_D_PERFIL_EXTERIOR_ESTUDIO.png /path/output
```

## Piel de F1 junto a A 986

**(corrección) A/F1:** revertí solo el arrastre de píxeles de la 981 en la piel junto al dedo. Se atenúa la banda borrosa, pero queda una junta triangular y la unión no gana naturalidad a tamaño de pie entero.

**Estado:** 282 píxeles de 982 cambian, todos heredados de 981 en la máscara. No es un ajuste de ancho: no hay dos bordes homólogos. 986 no se incorpora; 982 base de estudio, 452 máster intacto, diagonal sin tocar. N1 parcial, N2/N3 no aceptados, N4 sin medir, nota igual.

La máscara se limita a una franja vertical de 34 píxeles del plano receptor; solo se restauran píxeles 981 que llegaron intactos a 982. Ningún cambio en x≥1063 ni fuera de la máscara. La transición de y=369 reaparece en x=1052,62, igual que en 980; no hay lectura homóloga del original allí. Las lecturas que saltaban a x≈1063,4 en y=371–375 pasan a no medibles; no es una corrección de anchura. F1b (1,10) y F2b (0,80), pesos nominales v2; sin pesos efectivos ni nueva nota.

- [x] Verificado: procedencia de píxeles de 981 y alcance limitado al receptor.
- [ ] Pendiente: unión A/F1/plantilla y dos bordes homólogos.

**Siguiente:** no repetir la restauración de píxeles. Antes de pintar, separar el remate inferior de A, la piel de F1 y el hueco de plantilla como tres formas observables.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/imagenes/PIE_A_REVERSION_PIEL_F1_PIE.jpg) · [Detalle A/F1](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/imagenes/PIE_A_REVERSION_PIEL_F1_A.jpg) · [Lecturas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/datos/medida_986.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/scripts/recuperar_piel_a_f1.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/scripts/recuperar_piel_a_f1.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png /path/output
```

## Curva alta de B y borrón del Aquiles 987

- (corrección) **B2:** se suaviza el quiebro local del borde superior sin tocar el borde opuesto ni la diagonal; el arco completo aún no está resuelto.
- (corrección) **D5:** se elimina la raya oscura más separada de D; queda un resto difuso junto al cuero. La sombra de contacto no se repinta.

**Estado:** 272 píxeles cambian respecto a 982 en una sola salida, 144 en B2 y 128 en D5. Ambos avances son parciales; no hay integración ni nueva nota. 982 base, 452 máster intacto, diagonal sin tocar. N1/N2 parciales, N3 no aceptado, N4 sin medir.

B2: 11 cortes homologados. En la estación 32, error de borde superior 2,47 → 0,13 px; en los extremos 22 y 42 no cambia. Sin medir ancho donde falta una pareja. D5: en x1263, y273/276/279, Y′ 108/122/110 → 187/191/190; original 213/204/218. Los controles de piel vecina x1254 y contacto x1270 a y276 quedan intactos. Se reconstruye la piel desde piel adyacente del estudio, no con píxeles del original. F1b (1,10) y F2b (0,80), pesos nominales v2 para perfil y proporción; sin peso efectivo ni nota nueva, sin penalizar el gris dos veces.

**Siguiente:** no repetir el ajuste local de B2 ni limpiar D5 con otro aclarado. Buscar las entradas y apoyos medibles de B1/B4 y anclar D1/D3 al cuero visible antes de separar el resto de D5.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_PIE.jpg) · [B2](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_B2.jpg) · [D5](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_D5.jpg) · [Lecturas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/datos/medida_987.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/scripts/lote_curvas_987.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/scripts/lote_curvas_987.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/bordes_982.csv /path/output
```
