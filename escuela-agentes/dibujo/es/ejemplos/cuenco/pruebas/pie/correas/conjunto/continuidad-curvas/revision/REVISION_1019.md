# 1019 · Reconstrucción de bordes y apoyos

**18 dic., 13:30 Madrid · Diez reconstrucciones 1019 · 17 cotejos desde la 1002 mostrada a las 19:45 (66 desde la lámina 953).**

A5, C2 y C3 mejoran localmente; C4/D1 pierden suavidad y D4 queda separado de la suela. No se adopta: 992 retenida, máster intacto.

Una ejecución, diez cambios diferentes, desde 992. 4.369 píxeles cambiados, seis zonas de control idénticas y ningún solape significativo. Se acercan 28 de 30 sondas seleccionadas; no equivale a una mejora global. Archivado: 12/100.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECONSTRUCCION_1019_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECONSTRUCCION_1019_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECONSTRUCCION_1019_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/reconstruccion_1019.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_reconstruccion_1019.py) · [Mapa / Plan](TANDA_RECONSTRUCCION_TRAS_1018.md)

- **A1 (corrección):** Sombra de contacto más legible en recorte; todavía plana en el pie.
- **A3 (corrección):** Se aclara piel sin arista nueva, pero falta volumen.
- **A5 (corrección):** Se distinguen mejor el remate oscuro y la cara clara.
- **B1 (corrección):** Mejora arriba, el extremo x1120 pierde continuidad.
- **B4 (corrección):** Cara de apoyo local más clara, aún poco ligada a la suela.
- **C2 (corrección):** Se recupera parte de la cuña oscura tras el valle.
- **C3 (corrección):** Gana relieve en la cresta y se separa el flanco.
- **C4 (corrección):** Sin la isla anterior; curva escalonada arriba.
- **D1 (corrección):** El borde se desplaza, pero aparecen dos pequeños escalones.
- **D4 (corrección):** Desciende el error tonal, pero la cara dibujada sigue flotando.

C4/D1 remuestrean el borde viejo una sola vez, con coordenada donante monótona y extremos fijos. El original guía geometría y medición, no aporta píxeles al estudio. D4 toma un plano donante de la propia suela, pero el pie completo muestra que la tira no conecta. No repetir el mismo desplazamiento o sombreado: delimitar la suela completa con dos aristas ancladas antes de usar otro donante; verificar continuidad de tangente en C4/D1 y nunca sustituir 992 solo por ganar sondas.
