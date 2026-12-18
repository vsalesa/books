# Curvaturas laterales tras 1020 · cinco zonas sin repintar

18 dic. 2026, 16:30 Madrid. Crops registrados de original y 992, vinculados al [mapa A1–D5](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg). Mediana de tres filas o columnas, suavizado 1 px, picos firmados de luminancia por píxel. Las coordenadas son globales en la imagen de pie. No hay render ni avance de archivo: 992 retenida, máster intacto, 13/100.

| Zona | Evidencia y cambio distinto |
|---|---|
| A4 (corrección) | Arista **opuesta** a A3. Entre y348–362, el salto cuero→piel de 992 se concentra en x1115 (+38/+36/+32). En original se reparte entre x1117–1120 al principio y x1109–1117 más abajo (picos +8 a +16). Reconstruir la transición como dos planos y taper inferior, no como una línea dura ni trasladando la correa completa. |
| B2 (corrección) | Borde superior: x1158 curva y286 original frente a y285 en 992, pero el gradiente de 992 es casi doble (−23 frente a −12); x1168 ambos y289; x1178 y296 frente a y293, gradientes casi iguales (−18). Suavizar el inicio y corregir el giro solo alrededor de x1178; x1188/y299 es ancla, no alargar la diagonal. |
| B3 (corrección) | Borde inferior: en x1148 la caída original y320 (−18) va seguida de salida y327 (+9); 992 sale a y326 (+24). En x1158, original y326 (−12)→335 (+9); en 992 325 (−6)→333 (+14). Recuperar el contraste de la cara antes de la salida y reducir el salto posterior. No seguir la caída y338 de 992: pertenece al triángulo de piel hacia la suela. |
| C1 (corrección) | Media correa, lejos del nudo. En x1147/1157/1167, salida inferior original y210/213/219, 992 y207/212/215; picos 15/10/13 frente a 19/20/27. El borde superior en x1157 coincide a y186; mantenerlo fijo. Redondear el canto inferior sin trasladar el eje ni tocar C2/C3. |
| D3 (corrección) | Cara interior del talón, no D5. En y300/306, caídas de original x1276/1275 y 992 x1275/1274; salidas interiores +16/+12 frente a +8/+8. La posición ya está cerca; recuperar la cara de cuero entre x1278–1282 sin mover la piel ni pintar otro valle. En y312 el punto se mantiene como control de la vuelta. |

Estas zonas son independientes de A1 y D4 del [diagnóstico de ancho normal](NORMALES_TRAS_1020.md): quedan siete cambios delimitados. No cuentan como prueba ni repiten D1/D5. Faltan al menos tres nuevos cambios compatibles antes de ejecutar todo junto. Mantener sin tocar la trama de hilos en esta fase.
