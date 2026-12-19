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
