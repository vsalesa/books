# 1023 · Transiciones ancladas

**18 dic., 21:00 Madrid · Diez transiciones 1023 · 21 cotejos desde la 1002 mostrada a las 19:45 (70 desde la lámina 953).**

C1 y D3 recuperan contraste local, pero D4 parece una mancha bajo el talón. No se adopta: 992 retenida, máster intacto.

Una ejecución, diez cambios desde 992, 3.418 píxeles cambiados, siete puntos de control intactos y huellas significativas sin solape. Mejoran 28/32 sondas de píxel. Archivado: 16/100. Las sondas puntuales no equivalen a las medianas de la planificación.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/transiciones_1023.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_transiciones_1023.py) · [Plan de 18 IDs](TANDA_TRAS_1022.md)

- [ ] **A1 (corrección):** Valle más oscuro, aún demasiado suave en el conjunto.
- [ ] **A3 (corrección):** Recupera parte del flanco; x1071/y359 se aclara demasiado.
- [ ] **A4 (corrección):** Suaviza parte de la transición, pero x1115/y348 se aleja.
- [ ] **A5 (corrección):** Separa el apoyo sin acortar la correa; el pico x1085/y390 se pasa.
- [ ] **C1 (corrección):** La salida distal recupera contraste sin trasladar el canto.
- [ ] **C2 (corrección):** El valle se define algo mejor, todavía demasiado ancho.
- [ ] **C4 (corrección):** Interior más oscuro, pero la unión sigue sin el giro de la referencia.
- [ ] **D2 (corrección):** Dos cortes exteriores mejoran; x1294/y290 se aclara demasiado.
- [ ] **D3 (corrección):** Valle de cuero más legible sin tocar el borde exterior.
- [ ] **D4 (corrección):** Las cuatro sondas se acercan, pero queda una mancha de sombra rectangular visible a escala final.

Rúbrica nominal vigente: F1b (1,10) C4; L5c (0,59) A3/A4/C1/C2/C4/D2/D3; P3c (0,50) A1; P5a (0,40) A5/D4. No se calculan pesos efectivos ni se cambian notas. Detección asistida y cotejo visual a dos escalas.

D4: anclar arriba y abajo no basta si el perfil atraviesa tela que ya no pertenece al apoyo. Pausar esa zona hasta separar la máscara continua de suela de una sombra más estrecha, con límites tangenciales verificados. No repetir oscurecimiento ni usar 1023 como base.

Comando: `python lote_transiciones_1023.py original.png ENCAJES_992_ESTUDIO.png salida_1023`.
