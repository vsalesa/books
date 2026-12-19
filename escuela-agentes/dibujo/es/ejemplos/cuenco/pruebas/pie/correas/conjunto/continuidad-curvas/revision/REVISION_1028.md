# 1028 · Diez correcciones con anclajes

**19 dic., 12:00 Madrid · Diez anclajes 1028 · 26 cotejos desde la 1002 mostrada a las 19:45 (75 desde la lámina 953).**

B1 enlaza mejor y D5 pierde parte del borrón. A1 sigue recta en la unión y D4 todavía parece separado de la suela. No se adopta: 992 retenida, máster intacto.

Diez correcciones aplicadas juntas desde 992, con perfiles tonales suavizados y sin copiar la textura del original. 2.532 píxeles cambiados; 30/30 sondas de intervención se acercan a la referencia, pero no son independientes ni equivalen a aceptación visual. Las huellas significativas no se solapan. Contorno exterior de C4, sombra lateral de D5, D2 y la suela baja de D4 protegidos. Archivado: 21/100.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAJES_1028_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAJES_1028_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAJES_1028_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_anclajes_1028.py) · [A1–D5](TANDA_TRAS_1027.md)

- **A1 (corrección):** Se suaviza el borde duro; la unión aún se lee recta.
- **A2 (corrección):** Relieve interior recuperado en parte, sin cambiar B.
- **A5 (corrección):** Aclara la transición a la suela sin desplazar A.
- **B1 (corrección):** Transición más gradual, sin cortar el parche en x1130.
- **B2 (corrección):** La entrada gana pendiente; no se confunde con el valle final.
- **B4 (corrección):** Se atenúa el doble borde, aún visible.
- **C2 (corrección):** Se insinúa el valle previo al borde; falta continuidad.
- **C4 (corrección):** Se suaviza el giro interior sin mover el contorno.
- **D4 (corrección):** La sombra se integra algo, pero se sigue leyendo separada.
- **D5 (corrección):** Mediana del borrón 190,91→194,63 (original 205,28), sombra protegida.

No repetir esta misma transferencia. Para A1, distinguir el hueco real bajo la correa de la luz del pie y medir su curva antes de ajustar. En D4, y328/x1262 quedó prácticamente igual (138,2→138,3; referencia 125,5): fortalecer las pruebas sobre la entrada al apoyo, no solo el centro de la intervención.

## Por qué siguen fallando A1 y D4 · 19 dic., 12:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/uniones_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/control_uniones_pos1028.py)

- **A1:** En las siete secciones de x1016–1034 (suavizado 0,9), 1028 no desplaza en ninguna la salida luminosa: sigue de 2 a 6 px más abajo que en el original. En x1028 baja su pendiente de +45,14 a +36,94, pero queda en y303,5 frente a y297,5. La caída anterior sí aparece a y290,5, con −6,04 frente a −30,93. El próximo perfil debe apoyar la curva en ambos límites del hueco, no solo apagar el borde que ya estaba.
- **D4:** En x1262 el primer ascenso sube de +3,93 a +8,20, pero no se mueve de y330,5 (el original: y328,5/+20,44); el ascenso tardío y341,5 incluso se refuerza (+19,07→+20,32). Medir ambas pendientes en la misma sección y exigir que no sobreviva el predominio tardío; no aumentar solo el contraste general ni mover la suela baja.

216 lecturas en tres suavizados. Las posiciones son máximos de pendiente en ventanas, no bordes físicos confirmados. Sin repetir el dibujo ni cambiar la puntuación: 992 retenida, máster intacto, archivado 21/100.

## A3 y B3: dos correcciones distintas del remate anterior · 19 dic., 13:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/oclusiones_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_oclusiones_pos1028.py)

- **A3 (corrección):** recuperar el canto interior donde la correa tapa el pie en y329–357, no repetir el retorno inferior y363–376 de 1027. En y333 la referencia forma un par en x1061,5/1065,5 (−22,97/+27,89); en y345 el par prosigue en x1064,5/1068,5 (−24,76/+28,95). La 992 cae antes, en x1055,5/1059,5, con menor contraste. Para dibujar, separar la sombra que cae sobre el pie de la cara de cuero: no ensanchar toda A para forzar esos picos.
- **B3 (corrección):** retirar el pequeño pliegue falso que precede a la sombra de apoyo, no volver a oscurecer la sombra baja en x1165–1176. En x1157 y x1160, 992 cae −17,40/−18,22 en y338,5 y recupera +11,89/+15,42 poco después. La referencia no presenta ese par; su caída sostenida aparece abajo en y353,5/y352,5. Limitar a x1154–1163 y no sobrescribir el valle de B1 ni el apoyo inferior.

Son dos propuestas para sumar a la próxima tanda, no un render. Usar fuera del área editada puntos de control para que mejorar la sonda no esconda una costura. 992 retenida, máster intacto, archivado 21/100.

## C3 y D3: recuperar continuidad sin repetir los remates · 19 dic., 13:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/nudo_talon_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_nudo_talon_pos1028.py)

- **C3 (corrección):** recuperar el doblez luminoso a la izquierda del nudo en y228–240, sin repetir la arista central de y219–225. En y232 la referencia sube +33,48 en x1232,5 y cae −31,40 en x1237,5; 992 apenas sube +3,81 en x1232,5 y su siguiente ascenso se retrasa hasta x1242,5. En y240 ya coinciden dos cambios de signo y posición (x1234,5 y x1237,5); usar esa fila para terminar el ajuste sin redibujar el cordón.
- **D3 (corrección):** recuperar la cara interna del cuero en y293–310 manteniendo su sombra. En y298 la caída de entrada ya comparte posición x1275,5 (−19,53/−24,89), pero en x1280,5 la referencia sube +17,18 mientras 992 sigue cayendo −4,38. Anclar la caída existente y recuperar solo la cara siguiente; no trasladar el contorno D2 ni repetir el hombro inferior y329–337.

Son dos ajustes distintos que se suman a A3 y B3. No se modificó ningún píxel. 992 retenida, máster intacto, archivado 21/100.

## A4 y C1: corregir tramos distintos · 19 dic., 14:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_empalmes_pos1028.py)

- **A4 (corrección):** acotar el tramo medio, sin repetir el retoque de y350–354. En y342 el ascenso al pie sale en x1119,5 en el original y x1113,5 en 992 (+32,06/+38,53); en y345, x1119,5/x1114,5 (+26,88/+42,76). La diferencia es de posición, no solo de contraste. Unir la curva medida a la salida inferior sin desplazar todo el borde. No extrapolar por encima de y339: en y333–336 aparecen candidatos de borde distintos.
- **C1 (corrección):** corregir la entrada bajo la correa de tobillo en x1133–1141, antes del tramo x1144–1164 de 1027. En x1137 el original baja en y201,5 (−27,32) y sale en y204,5 (+26,49). 992 tiene un ascenso previo en y198,5 (+26,76) y solo +7,25 en y203,5. Sustituir ese resalte prematuro por la sombra y su salida, sin tocar el cruce alto ni repetir el ajuste anterior.

Ocho cambios justificados hasta ahora, contando las nuevas soluciones de A1 y D4 sin repetir 1028. Sin dibujo nuevo: 992 retenida, máster intacto, archivado 21/100.

[Plan conjunto A1–D5: diez correcciones medidas, aún sin ejecución](TANDA_TRAS_1028.md).
