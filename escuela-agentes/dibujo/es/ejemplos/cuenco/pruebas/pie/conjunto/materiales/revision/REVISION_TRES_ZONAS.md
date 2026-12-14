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
