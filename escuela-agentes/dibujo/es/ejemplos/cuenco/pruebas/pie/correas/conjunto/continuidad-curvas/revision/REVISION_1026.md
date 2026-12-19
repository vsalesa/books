# 1026 · Empalmes acotados

**19 dic., 04:00 Madrid · Diez empalmes 1026 · 24 cotejos desde la 1002 mostrada a las 19:45 (73 desde la lámina 953).**

A4 y D3 mejoran localmente, pero C1 pierde continuidad y D1 deja un halo. No se adopta: 992 retenida, máster intacto.

Una ejecución desde 992, diez cambios y 1.284 píxeles. Sondas: 26 más cerca, una intacta y tres más lejos. Huellas significativas disjuntas, nueve controles intactos y ningún cambio en D4. Archivado: 19/100. Las sondas no miden anchura ni calidad global.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1026_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1026_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1026_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1026.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1026.py) · [Plan A1–D5](TANDA_TRAS_1025.md)

- **A2 (corrección):** Pliegue algo más oscuro sin mover silueta.
- **A4 (corrección):** Baja el salto en el empalme inferior, sin reabrir el superior.
- **B1 (corrección):** La cara gana luz, pero x1102 se excede.
- **B2 (corrección):** La sombra interior se distingue; entrada intacta.
- **B3 (corrección):** Cruce más oscuro con exceso en el centro.
- **C1 (corrección):** Recupera caída y salida, pero rompe la continuidad de la cara.
- **C2 (corrección):** Se rebaja el labio sin desplazarlo; contraste de cara aún insuficiente.
- **D1 (corrección):** El oscurecimiento se lee como halo exterior.
- **D2 (corrección):** Cambio interior leve; borde de control intacto.
- **D3 (corrección):** Giro superior más legible; el inferior queda intacto.

En A4 y350, x1115→1116 pasa de +78,6 a +37,6 frente a +4,9 en ese punto del original; el máximo cercano del original es +46,6 un píxel después. No confundir la caída de pendiente con que el contorno ya coincida. C1 debe integrarse desde la cara de la correa y no como un canal local; antes de retocar D1 distinguir el borde de la sombra exterior. C4 y D4 siguen en pausa.

## Cotejo de continuidad · 19 dic., 04:30 Madrid

Sin dibujo nuevo. [288 muestras de 18 cortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/halos_1026.csv) · [Script de lectura](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_halos_1026.py)

- **C1:** La mejora en sondas normales no se conserva al seguir la cara. En y208 y x1144→1145, la pendiente del original/992/1026 es −13,8/−7,7/−42,7; al salir, x1157→1158 es −9,4/+4,0/−33,0. A la altura y214 esa misma salida pasa de +4,7 a +28,7 frente a −0,8 en el original. Son cortes longitudinales, no ancho. El siguiente diseño debe seguir el plano de cuero entre los dos extremos y comprobar los saltos en la dirección tangente antes de pintar otro perfil.
- **D1:** En y262 la cresta ascendente de 992 cae en x1286. La 1026 oscurece −48 en x1287 y todavía −8 seis píxeles por fuera de esa cresta. La referencia sí necesita una depresión en x1287, pero viene **después** de una cara más clara en x1282–1283 y sube con fuerza en x1288→1289 (+28,1; la 1026 solo +7,4). Oscurecer toda la franja mejora niveles aislados pero aplana la salida. Antes de otro ensayo, reconstruir cara, valle y salida en el mismo perfil; no usar la cresta de 992 para etiquetar todo lo exterior como fondo físico.

Se mantienen la 992, el máster y el contador 19/100.

## Comprobaciones antes de repetir C1 o D1 · 19 dic., 05:00 Madrid

[22 lecturas de pendiente](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_perfiles_1026.csv) · [Control reutilizable](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/control_perfiles_1026.py)

- **C1:** Medir entrada y salida por separado. Error mediano frente a referencia: entrada 7,45→10,05; salida 9,30→26,50. El peor error de entrada pasa de 10,3 a 33,5. En el siguiente ensayo, exigir que no empeoren la mediana ni el máximo en ninguno de los dos empalmes; cotejar además la continuidad visual, porque los cortes son solo sondas.
- **D1:** Medir el valle respecto a la cara, no sus niveles por separado. En cinco filas el original baja de la cara al valle (−8,7 a −37,6), pero 992 y 1026 suben en las cinco (+39,6 a +97,2 y +26,6 a +57,2). La mediana del error del valle baja de 116,5 a 72,5 y la de la salida de 33,3 a 28,3, pero el relieve sigue invertido. No aceptar otra franja que solo baje el error medio: comprobar la caída relativa y la salida positiva en los cinco cortes, sin halo en vista completa.

Control específico de este estudio, no puntuación ni ajuste de rúbrica. No se ha modificado la imagen.

## Transiciones candidatas tras 1026 · 19 dic., 05:30 Madrid

[30 cortes, 740 muestras](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/transiciones_1026.csv) · [Script de lectura](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_transiciones_1026.py)

- **A1, salida x1044–1048:** En x1048 las subidas y302 (original, +30,2) y y303 (992, +48,2) están próximas. El problema no es desplazar toda la forma: en y305 la 992 queda 82 niveles por encima y se pierde la caída que precede a la subida. Corregir el par en el tramo nuevo, conservar el borde de entrada y no repetir x1031–1035.
- **A3, retorno bajo y367–373:** En y367 la 992 aún sube donde el original cae (x1073→1074, +13 frente a −17,9); en y370, x1078 sigue 55 niveles demasiado claro. La sombra cambia de posición: seguir el retorno hacia x1075–1078, no bajar uniformemente toda la cara ni repetir y329–333.
- **C3, giro central y221–224:** En y222, la subida a x1240 queda a una posición de la existente; el contraste original es +42,5 frente a +27,6. Tratar solo esa pequeña arista. En y225 cambia el máximo dominante y hay que dejar el retorno inferior intacto hasta confirmar que es la misma cresta.
- **D3, hombro inferior y331–336:** En y333/x1267 el original está 53 niveles por encima y cae en x1268→1269 (−32,5). Se puede comprobar un resalte seguido de caída dentro del plano, separado de los ajustes y303–309 y y318–324. No llegar a y339: cambia la transición hacia la suela.
- **A5 y B4:** Reservas, no correcciones aprobadas. En A5 cambia qué pico domina de x1107 a x1119. En B4 distal la subida superior en x1218–1224 está 10–12 px antes que la subida dominante del estudio; sin separar cuero y suela ese desfase no es un ancho medido.

Sin render. Esta lectura añade cuatro tramos candidatos; con C1 y D1 hay seis, todavía por debajo de diez. No cambia la 992, el máster ni el contador 19/100.

## Comprobación de cuatro reservas · 19 dic., 06:00 Madrid

[20 cortes, 400 muestras](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/reservas_pos1026.csv) · [Script de lectura](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_reservas_1026.py)

- **B1, x1121–1127:** La caída original recorre y308 (−33,5 a −47,9) y la cresta de salida y316–317. En la 992, la subida dominante está en y313–315, y en x1127/y308 el original es 77 niveles más claro. Reconstruir caída y salida conjuntamente; no alargar el recorte x1096–1102 de la 1026.
- **B2, x1207–1216:** En x1207 la 992 baja/sube en y308/309, cuando el original baja en y316 y recupera en y319. En x1216 ambos ya bajan en y320. La transición puede hacerse en el extremo con un empalme inferior fijo, sustituyendo la doble cresta, no oscureciendo toda la franja. Proteger x1183.
- **A2, x1068–1080, reserva:** La diferencia alcanza 90–110 niveles muy por encima del último pliegue. En recorte, parte de esa banda se lee como material en el original pero como espacio claro en 992. No es un mero ajuste de tono: localizar el límite de la correa y el del cruce antes de cambiarlo.
- **D2, y317–329, reserva:** En y323–326 la cresta exterior original continúa por x1297; la 992 la tiene en x1288/1286. En el recorte, un plano visible del talón falta o queda comprimido; no alargar la rampa anterior ni inferir ancho físico de estos máximos. Localizar el cierre hacia la suela sin tocar D4.

Dos cambios nuevos delimitados (B1 y B2): ocho candidatos con evidencia, más dos reservas geométricas no listas. Sin render, máster y 992 intactos, 19/100.

[Plan tras 1026](TANDA_TRAS_1026.md)
