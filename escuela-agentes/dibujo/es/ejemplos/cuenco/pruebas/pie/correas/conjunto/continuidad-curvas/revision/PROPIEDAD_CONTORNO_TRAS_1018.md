# Contorno y apoyo tras 1018 · diagnóstico, no prueba

18 dic. 2026, 12:00 Madrid. Control: 992. Cotejo sobre el original registrado con la transformación de 1015; coordenadas globales del pie. Sin render, máster intacto, archivado 11/100.

**C4 / D1.** x indica el primer tramo exterior de tres píxeles consecutivos con luminancia Rec.709 >215 (mismo umbral en ambos); delimita el fondo, no el borde exacto del cuero. El recorte ampliado confirma que la diagonal interior y el fondo llegan por separado. En y239 y 244 el máximo salto local del original está en x1270,5 y 1272,5, respectivamente, pero el fondo empieza en x1280 y 1282. No usar esos picos para mover la silueta.

| y | Original | 992 |
|---:|---:|---:|
| 217 | 1277 | 1268 |
| 225 | 1274 | 1268 |
| 230 | 1276 | 1270 |
| 234 | 1277 | 1273 |
| 239 | 1280 | 1276 |
| 244 | 1282 | 1276 |
| 249 | 1284 | 1277 |
| 254 | 1287 | 1281 |
| 259 | 1289 | 1284 |
| 269 | 1293 | 1290 |

- C4 (corrección): reemplazar el contorno viejo y el nuevo en una sola zona hasta el fondo limpio. En y217–225 la 992 suelta fondo 6–9 px antes; no oscurecer una segunda isla sobre el fondo existente. Anclar el giro y225–230 y conservar el nudo.
- D1 (corrección): separar retorno/cordón interior de silueta exterior. Entre y234–254 el fondo empieza 4–7 px antes en 992. Reconstruir la franja intermedia como material continuo; no arrastrar la diagonal del cordón ni prolongar esta corrección sobre D2 sin cotejar su unión.
- B4 (corrección): medir contacto y plano receptor por separado. Medianas y345–347 a x1198/1204: original 96/88 y 992 92/90; y349–351: original 187/158 y 992 107/97. Mantener el contacto oscuro en esos dos cortes y recuperar la cara siguiente; x1210 se reserva como control de cambio de fase (no extender el ajuste uniforme).
- D4 (corrección): no dibujar una sombra suelta. En x1247/1253/1259, y353–355, el original da 112/106/104 y 992 203/216/226. El oscuro del original continúa en los tres cortes bajo el plano receptor; la transición clara/oscura de 992 no pertenece al mismo plano. Delimitar primero la cara de la suela hasta un extremo visible y volver a medir con el exterior intacto antes de reconstruir.

Validación siguiente: una sola arista exterior en C4/D1 en cortes intercalados no usados para trazar, sin mover cordón o nudo; B4/D4 deben leerse unidos a la suela en el pie completo. Diagnóstico de cuatro zonas, no una tanda de corrección: no renderizar hasta integrar al menos diez cambios nuevos justificados y revisar todo el mapa numerado.
