# Microestudio · el dedo gordo junto a la tira de la sandalia

**Recorte observado antes de intervenir:** original x1290–1490 / y450–569; estudio x966–1043 / y327–400. Son recortes de contexto, no medidas fisiológicas: las dos ilustraciones tienen distinta proyección. Tomar como anclas el dedo vecino, la tira y el borde de la suela.

| Variable | Qué se ve en el original y qué falla en el estudio |
|---|---|
| F1 · forma | El dedo se arquea desde el empeine y el extremo se retrae bajo el dorso. La punta conserva un pequeño plano redondeado, no una esfera. En el estudio el extremo es más ancho, redondo y proyectado que en la referencia. |
| F2 · unión | El surco con el dedo vecino se oscurece donde se juntan abajo y se pierde al subir. En el estudio parece una línea arqueada larga. Mantener el dedo vecino como ancla. |
| L2 · falange | El cambio de plano se lee con una media tinta angosta y pliegues cortos donde se flexiona. No dibujar bandas alrededor del dedo ni extender la sombra al empeine. |
| M1/L2 · uña | La uña es pequeña y asimétrica, desplazada hacia el borde que mira al dedo vecino. Tiene un claro propio y un borde corto en sombra, no un óvalo brillante con contorno completo. |

**Orden:** primero retraer y curvar solo este dedo; comparar con el anterior. Solo después, en una segunda capa lógica, añadir la oscuridad de unión, dos marcas cortas de falange y un contraste leve de uña. Conservar tira, empeine, dedo vecino y borde de la suela. No extrapolar las mismas medidas a los otros dedos. Reutilizar [bucle de revisión](../../../../../../../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md), F1/F2 antes de L2 y M1.

**Resultado de la microprueba:** la forma A retrae visualmente la punta, pero deja un reborde claro artificial junto a la suela. B distingue mejor la uña, pero no corrige ese reborde. No se adopta el retoque. Para la próxima prueba, reconstruir explícitamente el contorno conjunto dedo–suela en vez de deformar la mancha de luz existente; luego repetir las tres marcas pequeñas con la forma ya resuelta. No propagar este fallo a otros dedos. En A cambian 1.493 píxeles de la zona; en B, 859 respecto a A. El alfa del montaje y todos los píxeles fuera de la zona delimitada se mantienen. No se integra ninguna capa.

Regenerar desde el montaje sepia fijado en `3c08de5f1df80d54031f039529b3152bcd3b2790`: `python estudio_un_dedo.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`. Usa los ensayos previos de `estudio_nudo_y_dedos.py` y `estudio_cuerda_pie_sepia.py`.

## Reservas de papel en F1 524–526

13 dic., tanda 20:30 Madrid. La referencia alterna pequeñas reservas de papel y depósitos de lápiz con densidad desigual, sin borde blanco continuo. El control 452 suaviza esa transición. La superposición al 50 % orienta la zona pero no registra el contorno con precisión de un píxel. Solo se ensayó la media tinta lateral con media tonal conservada; sin retocar proporciones, uña ni correas.

[Reservas de papel en F1 524–526](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/imagenes/PIE_F1_SOMBRA_RESERVAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/scripts/estudio_f1_reservas_papel.py).

- [x] **Verificado:** 481, 543 y 619 píxeles cambian respectivamente; todos los píxeles fuera de la máscara son idénticos al control.
- [ ] **524, descartado:** reservas imperceptibles a escala del pie.
- [ ] **525, descartado:** grano en recorte sin mejora del flanco en conjunto.
- [ ] **526, descartado:** se lee como punteado claro, no papel entre trazos.
- [ ] **Pendiente:** orientar la carga por el plano, no como óvalo. Uña y apoyo siguen abiertos.

Rúbrica v2: M1c (0,80 nominal), distribución; M1d (0,80), grano frente a mancha; L2g (0,45), coherencia de luz en el giro, sin volver a penalizar la distribución. Sin peso efectivo calculado. F1 sigue en 1/4. Comparación asistida por FTS5 fijado, recorte, superposición y pie entero; no se necesitó QMD.

Preparar el grupo pie-correas en un directorio externo vacío, fijando ad48444951c448430374dd6e0b4a3008cdb1bcdc.

    python /path/to/estudio_f1_reservas_papel.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Grafito siguiendo el giro de F1 527–529

13 dic., tanda 21:00 Madrid. Se mantuvo 452 y solo se modificó la media tinta lateral: una franja abierta protegida junto a la uña, con el grano orientado tangente a las líneas de igual valor del estudio. Se conservó su media de luminancia y no se usó el original como materia prima, solo como diagnóstico anclado al 50 %.

[Grafito siguiendo el giro de F1 527–529](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/imagenes/PIE_F1_GRAFITO_DIRECCION_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/scripts/estudio_f1_grafito_direccion.py).

- [x] **Verificado:** cambian 392, 431 y 449 píxeles, sin cambios fuera de la máscara.
- [ ] **527, descartado:** la trama corta no modifica la lectura del flanco en el pie entero.
- [ ] **528, descartado:** el claro localizado se alarga como un rayón sobre una media tinta todavía lisa.
- [ ] **529, descartado:** los claros alargados compiten con la lectura de la curva y desaparecen al reducir.
- [ ] **Pendiente:** rehacer la transición tonal antes de repetir la textura. El apoyo y la uña siguen abiertos.

Rúbrica v2: M1c (0,80 nominal), distribución; M1d (0,80), papel frente a pigmento; L2g (0,45), coherencia con el plano sin duplicar la penalización. Sin cálculo del peso efectivo; F1 sigue en 1/4. FTS5 sobre la revisión fijada; sin QMD.

Preparar el grupo pie-correas en un directorio externo vacío, fijando a0f888ee2c183fb78094975dc9b594f83f3bf051.

    python /path/to/estudio_f1_grafito_direccion.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Plano de la uña F1 572–574

**14 dic., tanda 05:00 Madrid.** La uña de F1 se distingue algo mejor en el recorte, sobre todo con el borde corto, pero en el pie entero aún se confunde con un claro de la piel. No se incorpora ninguna variante; se conserva 452.

[Plano de la uña F1 572–574](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/imagenes/PIE_F1_PLANO_UNA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/scripts/estudio_f1_plano_una.py).

- [x] **Verificado:** cambian 197, 210 y 202 píxeles dentro de la máscara. El perfil del dedo, el vecino, la suela y las correas quedan intactos.
- [ ] **572, descartado:** el claro del plano se parece a un brillo de piel.
- [ ] **573, descartado:** el borde libre corto se distingue al ampliar, pero se pierde al reducir.
- [ ] **574, descartado:** el lateral ayuda en recorte, pero el centro sigue pareciendo un óvalo luminoso.
- [ ] **Pendiente:** probar el límite de la uña hacia el dedo vecino y perder el borde opuesto dentro de la piel, manteniendo el claro central más bajo.

Rúbrica v2: L2g (0,45 nominal), caras coherentes del microrelieve; L5c (0,59), borde firme, suave o perdido. Sin doble penalización, cálculo de pesos efectivos ni cambios de nota o máster.

Preparar el grupo pie-correas en un directorio externo vacío, fijando `3a3b80f83f3128a94666d427d4bff7ee45613166`.

    python /path/to/estudio_f1_plano_una.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Borde lateral de la uña F1 575–577

**14 dic., tanda 05:30 Madrid.** El borde lateral de la uña se distingue al ampliar, pero se confunde con el pliegue del dedo en el pie entero. No se incorpora ninguna variante; se conserva 452.

[Borde lateral de la uña F1 575–577](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/imagenes/PIE_F1_BORDE_PERDIDO_UNA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/scripts/estudio_f1_borde_perdido_una.py).

- [x] **Verificado:** cambian 155, 151 y 167 píxeles de la máscara interior. El perfil del dedo, el vecino, la suela y las correas quedan intactos.
- [ ] **575, descartado:** el borde discontinuo es demasiado tenue al reducir.
- [ ] **576, descartado:** la sombra lateral y el plano se distinguen en el recorte, pero el pie entero no muestra mejor la uña.
- [ ] **577, descartado:** el giro oscuro corto se lee más como un pliegue que como el límite de la uña.
- [ ] **Pendiente:** mantener F1 abierto después de dos hipótesis sin mejora en el conjunto. No intensificar este borde sin revisar su ubicación respecto a la base y al lateral de la uña.

Rúbrica v2: L5c (0,59 nominal), borde firme, suave o perdido; L2g (0,45), coherencia del microrelieve, sin doble penalización. Pesos efectivos no calculados y sin cambios de nota ni máster.

Preparar el grupo pie-correas en un directorio externo vacío, fijando `e72f86e8052612d66e39c482f40e25ced196cddf`.

    python /path/to/estudio_f1_borde_perdido_una.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
