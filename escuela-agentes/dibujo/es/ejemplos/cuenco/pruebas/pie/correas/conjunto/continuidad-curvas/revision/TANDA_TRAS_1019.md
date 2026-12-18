# Tanda tras 1019 · once cambios, mapa completo

18 dic. 2026, 15:00 Madrid. Base limpia 992. Dieciocho IDs revisados; once entran en la próxima salida conjunta. Sin render en este paso; máster intacto, archivado 12/100. [Anclas del talón y suela](ANCLAS_TRAS_1019.md) · [Fallos de empalme](EMPALMES_TRAS_1019.md).

Coordenadas globales, medianas de tres cortes adyacentes, suavizado 0,9 px. Cada posición indicada precede al pico de pendiente, medido en niveles de luminancia/píxel. En A/B se corta por y a x constante salvo A3, y en C3 por x a y constante. Los picos se interpretan con el recorte, no se confunden con ancho físico.

| ID | Decisión resumida |
|---|---|
| A1 | Dentro (corrección): sustituir la salida vieja. x1024: ascenso original y296 (+18), 1019 conserva y302 (+38) además del nuevo. x1034: original y298, 992/1019 y304. Mantener el sentido de la curva y alinear una sola salida, sin añadir otra franja. |
| A2 | Fuera: no mover toda A sin controles externos. |
| A3 | Dentro (corrección): reconstruir los dos flancos del valle. y332: original x1061→1064 (−23/+28); 1019 x1061→1065 (−7/+6). y353: original x1064→1069 (−23/+22). El ancho y el contraste cambian hacia abajo. |
| A4 | Fuera: falta una arista identificada que no pertenezca a A3. |
| A5 | Dentro (corrección): alinear la salida de la cara clara. x1072 original caída y401 (−33), 1019 y400 (−17); x1084 original y398 (−26), 1019 y396 (−13). Conservar el remate de cuero; no repetir aclarado del centro. |
| B1 | Dentro (corrección): tratar el reborde inferior, no extender el brillo superior. Salidas y313→316 entre x1113→1123; 1019 y312→313. En x1123 la caída original y309 no coincide con la de 992 y304. Un solo canal oblicuo. |
| B2 | Fuera: no repetir curva local sin nueva evidencia de forma. |
| B3 | Fuera: conservar como control de longitud diagonal. |
| B4 | Dentro (corrección): sustituir doble ascenso por una sola entrada de cara. x1207: original y347 (+23) hasta caída y354 (−17); 1019 y346 (+19) y y351 (+12). x1213: polaridad invertida en y346 y y352. Cerrar la cara sin mover correas. |
| C1 | Fuera: conservar nudo y empalme principal como controles. |
| C2 | Dentro (corrección): adelantar la salida, no oscurecer otra vez el valle. x1222: caída y235 casi correcta en 992/1019; ascenso original y239, 992 y245, 1019 y249. El residuo está en la longitud de la cuña, no en la oscuridad del núcleo. |
| C3 | Dentro (corrección): unir arista de cresta y flanco con tangente. y231 referencia caída x1238 (−36), 1019 x1238 (−12); y241 ref x1241 (−36), 1019 x1239 (−27). Conectar en diagonal sin duplicar la hebra ni imponer ancho constante. |
| C4 | Dentro (corrección): rehacer giro superior con ancla de tangente antes de y198. |
| D1 | Dentro (corrección): extender la transición hasta y296 sin escalón; proteger la diagonal interior. |
| D2 | Fuera como unidad: el empalme exterior pertenece a D1; no contarlo dos veces. |
| D3 | Fuera: el contacto oscuro interior no es el borrón y se protege. |
| D4 | Dentro (corrección): reconstruir la cara continua desde B4 al giro del talón, con dos aristas, antes de la sombra de tela. |
| D5 | Dentro (corrección): reparar la piel x1255–1263 sin tocar ni cordón ni valle real. |

**Ejecución:** sustituir los perfiles que dejan bordes duplicados en el mismo soporte. D4 requiere continuidad entre dos límites; no pegar una sombra ni una tira local. B4 y D4 se tocan únicamente en la cara receptora, sin sumar cambios sobre un píxel. Las aristas de C4/D1 se validan por tangente en los empalmes; solo usar color de 992. Verificar los once cambios juntos, huellas sin solape, controles intactos, recortes en rojo y comparación del pie con superposición 50 %. Si falla en conjunto, no adoptar la nueva versión.
