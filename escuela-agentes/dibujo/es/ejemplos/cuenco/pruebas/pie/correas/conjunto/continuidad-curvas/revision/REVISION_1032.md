# 1032 · 20 dic., 00:30 Madrid · Diez tramos 1032 · 30 cotejos desde la 1002 mostrada a las 19:45 (79 desde la lámina 953).

C1 y D3 ganan continuidad local. A4 ya no corta en y350, pero sigue formando un saliente más arriba; D4 conserva una segunda franja. No se adopta: 992 retenida, máster intacto.

[Plan A1–D5](PLAN_1032.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAMOS_1032_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAMOS_1032_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/uniones_1032.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_tramos_1032.py)

Una sola ejecución: 1439 píxeles, diez huellas sin solape, controles intactos. D4 x1242: el primer ascenso mejora de +7,38 a +10,57, pero queda en y332,5 y no en y334,5; el ascenso tardío y348,5 empeora de +17,08 a +23,59 (original +7,91). C2 aún no lleva la subida de y237 a x1230,5. Ninguna de las 42 comprobaciones se cierra. Archivado: 25/100.

- (corrección) A3: cara interior más visible, transición estrecha.
- (corrección) A4: se suaviza y350; sigue el saliente superior.
- (corrección) B1: valle visible al final, unión aún plana.
- (corrección) B2: aparece relieve local en la rampa.
- (corrección) C1: continuidad local bajo el empeine.
- (corrección) C2: la salida aún no alcanza el nudo.
- (corrección) C4: pliegue alto más definido, exterior intacto.
- (corrección) D1: sombra interior más legible.
- (corrección) D3: se atenúa el ascenso falso.
- (corrección) D4: primer ascenso algo mejor; la franja tardía se refuerza.

## Por qué dos remates todavía parecen pegados · 20 dic., 01:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_pos1032.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_remates_pos1032.py)

- **A4 (corrección):** el problema ya no está en y350, sino en el retorno longitudinal. En x1120, entre y344–351, el original pierde 11,60 de luz y la 1032 gana 56,79; el máximo artificial es +17,10 en y348,5. En x1118 sí debe haber un ascenso; en el original ocurre en y345,5 y no en y348,5. Corregir el final por columnas siguiendo el límite cuero/piel, no multiplicar todas por el mismo desvanecimiento.
- **D4 (corrección):** en x1242/y346–351 el aumento acumulado pasa de +36,04 en 992 a +55,71 en 1032; la referencia solo gana +11,72. En x1240 incluso debe perder −7,51 en vez de ganar +65,92. El corte en y350 no elimina el rebote. Ajustar la sección completa con dos anclas y controlar el cambio acumulado al final, no añadir otra banda oscura aislada.

Ambas hipótesis se pueden distinguir con estas pruebas de señal. Sin dibujo ni prueba nueva: 992 retenida, máster intacto, archivado 25/100.

## Anclas a ambos lados de la unión · 20 dic., 01:30 Madrid

[Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_pos1032.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_anclas_pos1032.py)

- **C2 (corrección):** en y237 la subida neta x1229–1231 es +65,61 en la referencia y +2,86 en 1032. Más allá, x1232–1236 baja −28,43 en el original y sube +43,10 en el estudio. No basta con mover el borde un píxel. Medir y ajustar hombro y cara del nudo juntos; no usar x1232–1236 como ancla fija. En y243 cambia el signo antes de la unión (+14,40 de referencia frente a −39,52): la rampa necesita girar.
- **D4 (corrección):** no hay un ancla distal común. Entre y351–355, el original se mantiene casi plano en x1242 (+2,45) y cae en x1246 (−30,27); la caída de x1242 llega entre y355–360 (−49,01). En 1032 el último tramo aún sube +14,47. Antes de extender la edición, localizar la frontera del tejido por columna y separar ese descenso real de la sombra del apoyo.

Lecturas con σ=0,6 px; el CSV también conserva σ=1 y 1,4. Diagnóstico sin dibujo: 992 retenida, máster intacto, archivado 25/100.
