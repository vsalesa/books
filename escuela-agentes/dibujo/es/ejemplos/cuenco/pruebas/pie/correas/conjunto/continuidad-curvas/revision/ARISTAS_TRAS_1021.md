# Dónde se duplica la suela tras 1021

18 dic. 2026, 18:00 Madrid. Diagnóstico de original, 992 y 1021 registrados. No se repinta. 992 retenida, máster intacto, archivado 14/100. Mediana de cinco cortes vecinos, suavizado 1 px, picos firmados de luminancia por píxel.

### D4 (corrección): dos problemas, no una arista duplicada en todo el recorrido

| x | Original: salida de la cara y / pendiente | 1021: salida de la cara y / pendiente |
|---:|---|---|
| 1239 | 363 / +20,1 | 362 / +33,4 |
| 1245 | 361 / +21,4 | 361 / +31,9 |
| 1251 | 362 / +16,0 | 360 / +35,8 |
| 1257 | 362 / +21,2 | 361 / +33,5 |
| 1263 | 359 / +19,2 | 360 / +31,3 |
| 1269 | 357 / +18,4 | 357 / +30,0 |

- **Empalme delantero x1239–1245:** 1021 sigue aclarando en y343 (+10,2) o y341 (+8,1) antes de la banda; el original en ese tramo ya gira hacia oscuro (caídas y341–345). Es el residuo que se lee como arista vieja. En x1251–1269 no se mantiene ese mismo pico; no borrarlo en bloque.
- **Salida inferior x1239–1269:** la posición se acerca, pero el gradiente de 1021 es entre 1,5 y 2,2 veces mayor. En x1257/y364, luma original/992/1021 = 171/235/235. El blanco exterior de 992 no corresponde al plano de tela inmediato del original. Reservar la zona de tela lejana como control; modelar el apoyo pegado a la arista nueva sin otra línea oscura independiente. Aceptación: reducir el salto inferior en cortes no usados para ajustar y fusionar el empalme izquierdo en la misma cara. No volver a desplazar toda la banda ni a sumar otra sombra.

### C4 (corrección): salto localizado en un empalme, no falta ancho global

En y225–227 el borde original pasa x1273→1274, pero el pico exterior de 1021 vuelve de x1271 a x1269; y229 sigue x1269. El 1021 además conserva una subida interior en x1264–1265 (hasta +21 en y221). Hay que conservar el nudo/cordón y recorrer el tramo hasta y235 sin retorno abrupto a 992, con una sola transición por sección. El contacto con D1 forma parte de este empalme, no se contará como otra corrección.

### B2 (corrección): el quiebro está entre dos cortes buenos

Pico superior a x1172/1176/1180/1184/1188: en original y291/295/295/297/299; en 992 y290/291/294/296/299; en 1021 y291/294/297/297/299. Se ha sobrepasado y295 en x1180 y queda una meseta artificial. Conservar los extremos y trabajar solo el centro como curva continua, sin otro ajuste de longitud o brillo. x1184–1188 son controles de salida, no objetivos nuevos.

Tres cambios delimitados, ninguno ejecutado. Antes de otro dibujo, completar una tanda de al menos diez cambios nuevos compatibles y revisar el mapa íntegro.
