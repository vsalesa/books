# Correa A · Lista de la revisión de cantos y material

**Estado: ABIERTA · 1/7 comprobaciones verificadas.** Activa tras los cotejos 497–499 de la tanda de las 15:00 Madrid. Que una prueba termine no aprueba la correa. [Volver al tablero](../../../../../../TABLERO_DE_PROGRESO.md).

- [x] **Cobertura del empeine, sin regresión** · **Verificada**. El contorno de la base 452 se mantiene; el script comprueba que la piel y la suela quedan fuera de la zona modificada. [Cotejo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_COSTURAS_POR_CANTO_COTEJO.jpg).
- [ ] **Canto hacia los dedos: raíz y paso del hilo** · **Candidato no aceptado**. Después de la hilera 470, se probaron perforaciones 473 y arco de hilo 474; el arco apenas se distingue a tamaño del pie. [Evidencia](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_ANCLAJES_HILO_COTEJO.jpg).
- [ ] **Canto exterior: tramos visibles y pérdida en el giro** · **Candidato no aceptado**. La 471 se pierde al reducir. Distinguir el cosido del brillo del canto; no rellenar los tramos ocultos.
- [ ] **Hebras deshilachadas junto al apoyo** · **Candidato no aceptado**. La 475 no mejora la lectura del apoyo. Mantener abierto y no intensificar el hilo antes de corregir las masas del cuero.
- [ ] **Cuero: degradado ancho, brillo roto y desgaste** · **Candidatos no aceptados**. Las 497–499 no corresponden a escala de entrega. Conservar 452. [Detalle del cotejo](#luz-de-cara-y-roce-497499).
- [ ] **Unión cuero/suela sin borde doble ni hueco** · **Pendiente**. Comparar sección y sombra de contacto con las hebras apagadas sobre el control.
- [ ] **Lectura conjunta a tamaño de entrega** · **Pendiente**. Los materiales y costuras deben ser legibles juntos, sin tocar C ni promover una prueba que solo funciona al ampliar.

[Observaciones por canto](OBSERVACION_COSTURAS_A.md) · [Código reproducible](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_correa_a_costuras_por_canto.py). El diagnóstico del doble cosido es asistido; no es una prueba de detección autónoma.

[Comparativo 473–475](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_ANCLAJES_HILO_COTEJO.jpg) · [Código de anclajes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_correa_a_anclajes_hilo.py).

## Giro y desgaste 476–478

13 dic. de 2026, tanda de 11:30 Madrid. Control 452; comparación con el original anclado, recorte, mezcla al 50 % usada solo para el diagnóstico y vista a escala del pie. [Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_MASAS_DESGASTE_COTEJO.jpg) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_correa_a_masas_desgaste.py).

- **Contorno y piel** · **Verificado sin cambio**. Las tres propuestas alteran solo el interior de A y mantienen su cobertura. Se protege la costura, la suela y el resto del pie.
- **Giro** · **476 descartada**. Una transición ancha aclara la cara cercana, pero no desmonta el borde oscuro, liso y continuo. El apoyo no mejora al reducir. L2d (0,67 nominal), L5c (0,59).
- **Roce** · **477 descartada**. Los grupos irregulares se intuyen al ampliar; son demasiado débiles al tamaño del pie y no distinguen cambios de superficie. M4a (0,50), M3b (0,80).
- **Compatibilidad de giro y roce** · **478 descartada**. Juntar ambos suaviza el parche, pero deja un plano uniforme y no cambia cómo se asienta. L2d y M4a no se cuentan dos veces.
- **Cosido, suela y otras correas** · **Pendientes sin intervención**. Se conservan las comprobaciones y evidencias del [control conjunto](../../../conjunto/revision/CONTROL_CORREAS.md).

Sin peso efectivo fijado, nota nueva ni modificación del máster. El original presenta pequeños cambios contiguos de plano y valores rotos en el canto; el 452 sigue pareciendo una cuña lisa. En lugar de intensificar la misma mancha o añadir poros, probar otra zona del pie según la regla de rotación y volver a A con un mapa independiente de grupos de valor del original.

## Luz de cara y roce 497–499

**13 dic., tanda 15:00 Madrid.** [Original encima al 50 %, control y pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_LUZ_ROCE_CLAROS_COTEJO.jpg) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_correa_a_luz_roce_claros.py). Ejecutar `python ruta/al/estudio_correa_a_luz_roce_claros.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` desde el directorio preparado con `pie-correas` en `200572afcc9b255b90bd368a3217a0c1ff8c1b88`.

El paquete del RAG confirmó 452 como control, 1/7 verificaciones de A y 1/30 del grupo. Recuperó la regla de separar el reflejo del cuero, el brillo del hilo y la luz del canto; la decisión visual se tomó con el original y el control. En el original los claros son cortos y se interrumpen en el mismo relieve; en 452 la cara es muy lisa. No se toca el hilo ni se copian píxeles de la referencia.

- [x] **Zonas protegidas:** ninguna diferencia fuera de la máscara interior. Piel, suela, costuras, recorridos y C intactos.
- [ ] **497, giro sin detalle:** se lee una zona clara más ancha, pero demasiado blanda y regular en el conjunto. L2d (0,67 nominal).
- [ ] **498, desgaste agrupado:** se distinguen cambios locales en el recorte, sin que parezcan roce del cuero a escala de entrega. M4a (0,50 nominal).
- [ ] **499, giro, roce y pares de microclaro/microsombra:** contraste visible en el pie, pero la cara parece pulida y no cuero gastado. M3b (0,80 nominal); no sumar la misma pérdida a L2d.
- [ ] **Siguiente:** probar un mapa de asperezas a dos escalas y atenuar la mancha clara ancha antes de volver a coser. Mantener el recorrido de A y ambas costuras pendientes.

Pesos efectivos sin determinar. Conservar 452; notas y máster sin cambios.
