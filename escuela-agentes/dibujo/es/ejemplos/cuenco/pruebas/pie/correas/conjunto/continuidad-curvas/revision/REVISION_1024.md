# 1024 · Remates sin D4

**18 dic., 23:00 Madrid · Diez remates 1024 · 22 cotejos desde la 1002 mostrada a las 19:45 (71 desde la lámina 953).**

B3 y D5 mejoran en recorte, pero A1/A3 dejan marcas y B2 endurece la entrada. No se adopta: 992 retenida, máster intacto.

Una ejecución, diez cambios desde 992, 1.995 píxeles cambiados, siete puntos de control intactos y huellas significativas sin solape. Mejoran 28/30 sondas de píxel. D4 intacta en todo el rectángulo de control. Archivado: 17/100. Las sondas puntuales no equivalen a las medianas de la planificación.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_1024.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_remates_1024.py) · [Plan de 18 IDs](TANDA_TRAS_1023.md)

- [ ] **A1 (corrección):** Se recupera contraste, pero la salida deja una junta clara.
- [ ] **A3 (corrección):** El relieve aparece, pero el giro se lee como una raya nueva.
- [ ] **A5 (corrección):** La cara izquierda se acerca; la unión aún no tiene continuidad.
- [ ] **B1 (corrección):** El frente se distingue algo mejor del valle, sin mover el labio.
- [ ] **B2 (corrección):** Se recupera el valle distal, pero x1192/y306 se oscurece de más.
- [ ] **B3 (corrección):** Baja el resalte de piel sin tocar el centro del valle.
- [ ] **C2 (corrección):** Aflora luz a x1229; a x1225 la pieza se aclara demasiado.
- [ ] **C3 (corrección):** El canal inferior se separa parcialmente sin añadir hebra.
- [ ] **D1 (corrección):** Oscurece el plano interior, sin mover la silueta.
- [ ] **D5 (corrección):** Atenúa el borrón alto y mantiene el contacto; no se tocó el tramo inferior.

Rúbrica nominal vigente: F1b (1,10) B2; L5c (0,59) A3/B3/C2/C3/D1/D5; P3c (0,50) A1/B1; P5a (0,40) A5. No se calculan pesos efectivos ni se cambian notas. Detección asistida y cotejo visual a dos escalas.

Siguiente: comprobar en A1 si la antigua línea de contacto y la nueva rampa persisten como dos superficies. En A3, comprobar el giro completo antes de volver a pintar el flanco. No repetir D4 hasta distinguir suela, sombra y tela.

Comando: `python lote_remates_1024.py original.png ENCAJES_992_ESTUDIO.png salida_1024`.
