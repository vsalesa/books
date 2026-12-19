# 1030 · 19 dic., 19:00 Madrid · Diez planos 1030 · 28 cotejos desde la 1002 mostrada a las 19:45 (77 desde la lámina 953).

A4 mejora en el recorte, pero A1 conserva dos bordes y A5 deja una mancha en el apoyo. No se adopta: 992 retenida, máster intacto.

[Plan A1–D5](PLAN_1030.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1030_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1030_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_planos_1030.py)

Una sola ejecución con diez correcciones: 3156 píxeles, sin solapes ni cambios en los controles. Original usado solo para medir y cotejar. Borde nuevo en A1: 2/7, 6/7 y 7/7 estaciones (σ .6, 1 y 1.4); A4: 5/7, 7/7 y 7/7. La mejora de pendiente no basta para una unión limpia. No se tocó D4 ni se da por cerrada ninguna de las 42 comprobaciones. Archivado: 23/100.

- (corrección) A1: doble borde residual y oscurecimiento encima.
- (corrección) A2: se ve un parche en vez de un cruce continuo.
- (corrección) A4: el borde se desplaza, queda una franja sombreada.
- (corrección) A5: mancha aislada en el apoyo.
- (corrección) B3: contacto más oscuro, aún desligado.
- (corrección) B4: aparece una banda corta, no una transición continua.
- (corrección) C2: la salida tiene un recorte visible.
- (corrección) C4: pliegue interior más legible; no arregla el giro completo.
- (corrección) D2: valle local legible; el contorno queda intacto.
- (corrección) D5: velo más claro, pero parece un parche.

## Por qué quedaron el doble borde y el parche · 19 dic., 19:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/residuo_1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_residuo_1030.py)

- **A1/A4:** el residuo de alta frecuencia conservado de 992 no era solo grano: mantenía el borde antiguo. En A1 x1022, σ=0,6, el pico antiguo de 1030 vale +29,48; el residuo solo aporta +26,65 en la misma coordenada. Al restarlo para medir, el máximo de la ventana antigua baja a +5,11 y el borde nuevo gana 7/7 estaciones (frente a 2/7). En A4 y342 el antiguo +18,12 baja a +0,25 sin el residuo, pero eso no valida todavía la forma. Sustituir solo el residuo de la frontera vieja por grano de cada material, no difuminar la zona entera.
- **A5:** el parche tiene otra causa. En y369 el corte lateral aparece antes y es más fuerte (x1127,5, −26,49 frente a x1128,5, −12,03 en el original). Sin residuo se acentúa a −28,79. Revisar la continuidad tangencial y el anclaje de la cara de la suela, no aplicar el arreglo de A1.

Son sustracciones de señal para localizar la causa, no dibujos ni pruebas nuevas. 992 retenida, máster intacto, archivado 23/100.

## De dónde tomar grano sin arrastrar otro borde · 19 dic., 20:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/grano_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_grano_pos1030.py)

Seleccioné donantes pequeños dentro de cada cara de 992, lejos de la arista. A σ=0,8, el percentil 95 de la pendiente normal del residuo es **51,77** en el borde antiguo de A1 y **34,56** en A4; los donantes limpios tienen:

- **A1:** cuero x1029–1037/y278–282 (3,02); piel x1033–1041/y311–315 (3,48).
- **A4:** cuero x1101–1107/y337–346 (2,48); piel x1126–1130/y340–346 (3,17).

Las franjas de piel más anchas tienen picos de 13,25 y 15,09: no son donantes limpios. Trasladar solo el residuo centrado, sin trasladar el brillo de la piel ni repetir el mismo mosaico. Mantener el tono reconstruido y usar el original para controlar la transición, no como donante. El test de aceptación une el máximo de pendiente con la lectura visual: no basta con que gane el borde nuevo si aún se ve el viejo.

Sin dibujo ni prueba nueva. 992 retenida, máster intacto, archivado 23/100.

## A5: el contacto cambia de dirección; el parche no · 19 dic., 20:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/costura_a5_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_costura_a5_pos1030.py)

La caída más fuerte en la ventana x1124–1135 migra **x1132,5 → x1134,5 → x1131,5 → x1127,5** en y364/366/368/370 (σ=1). La 1030 deja todas en x1127,5–1128,5 y en y366–370 duplica aproximadamente la profundidad de la pendiente (−21 frente a −10/−12). En y372 el original ya recupera luz en x1131,5 (+13,68); la 1030 solo sube +1,80 ahí cerca.

**A5 (corrección):** reconstruir una transición que se desplace con el apoyo, no retocar la misma franja rectangular. Limitar la caída al rango del original en cada fila y comprobar que la subida en y372 es la transición dominante. Mantener el tramo x1117–1123 como control de empalme. Sin dibujo ni prueba nueva: 992 retenida, máster intacto, archivado 23/100.

## Dos uniones que el parche no sigue: A2 y D5 · 19 dic., 21:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/costuras_a2_d5_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_costuras_a2_d5_pos1030.py)

- **A2 (corrección):** en la fila y302 la cara expuesta de B sube en x1103,5 (+18,57) y cae en x1107,5 (−18,15), σ=1. La 1030 deja la subida en x1100,5 (+8,91) y no recupera la caída. Anclar la separación a esa pareja, no prolongar el ascenso recto desde y297; preservar el labio de A fuera de la pareja.
- **D5 (corrección):** la 1030 crea una caída vertical fija en x1263,5. El original lleva la caída hacia x1265,5 en y263–265 y x1267,5 en y267. En el lado de piel x≤1263, reducir el borde artificial al acercarse a y267; no trasladar, aclarar ni reconstruir la sombra real x1264–1272. Aceptación: ya no domina el corte del parche en x1263,5.

Cinco cambios de enfoque medidos: A1 y A4 sin residuo de borde, A5 con apoyo curvo, A2 con la pareja de aristas y D5 sin costura. Todavía no hay diez; no se repitió el dibujo. 992 retenida, máster intacto, archivado 23/100.

## Tanda 1031: diez cambios en una ejecución · 19 Dec, 21:30 Madrid

[Plan 1031](PLAN_1031.md) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cinco_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_cinco_pos1030.py)
