# 1042 · 21 dic., 15:30 Madrid · Diez correcciones al perfil y la luz 1042 · 40 cotejos desde la lámina 1002 (89 desde la 953).

No adoptada. Baja el brillo en A1 y A4a, pero A4b conserva la unión transversal y D1 introduce una marca aislada. 992 retenida, maestra intacta; archivo 35/100.

Una sola ejecución de diez cambios (438 píxeles). Pasaron doce controles; el rojo marca solo cambios contra 1041. A4a (piel) y A4b (cuero) tienen soportes de cambio distintos; sus recortes se solapan para mostrar la relación. La comparación completa incluye 992 y el original superpuesto al 50%.

[Comparativa a pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_PIE.jpg) · [Diez recortes numerados](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_RECORTES.jpg)

- **(corrección)** A1: muesca clara más tenue, no eliminada.
- **(corrección)** A3: mejora la caída distal sin mover el borde vecino.
- **(corrección)** A4a: baja el brillo lateral de la piel.
- **(corrección)** A4b: la unión transversal del cuero sigue visible.
- **(corrección)** A5: aparece el hombro superior sin tocar el apoyo.
- **(corrección)** B4: recuperación local de luz antes de la caída.
- **(corrección)** C1: valle más legible, con una marca oscura de entrada.
- **(corrección)** D1: dos pendientes más legibles, pero se ven como marca aislada.
- **(corrección)** D2: retorno más continuo, todavía tenue.
- **(corrección)** D4: cara alta más legible; contacto distal sin cambios.

Siguiente: conservar evidencia local, no la 1042 entera. Aislar la causa del parche D1 y prolongar la transición A4b; no repetir campos ni empezar hilos.

## Diagnóstico posterior: continuidad de la cara

[Lámina al 700 %](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_CARAS_POS1042.jpg) · [Mediciones](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_caras_pos1042.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_caras_pos1042.py). Sin dibujo nuevo. La luma relativa resta el fondo local suavizado (σ 2,25 px); no es anchura física ni un criterio de aceptación por sí solo.

- **A4b (F1b 1,10; L5c 0,59):** en x=1114–1120, el máximo de luma relativa sube de ~0 a 43 entre y=349 y 350, frente a 7→44 en el original. Pero en y=352–353 la 1042 conserva máximos de 36 y 39 frente a 18 y 4. La unión no se arregla bajando un píxel crítico: falta seguir la caída del mismo plano en filas vecinas. Antes de revisar el límite protegido y≥350, separar la cara de cuero de la piel y confirmar ambos anclajes.
- **C1 (F1b 1,10; L5c 0,59):** el error RMS de luma relativa baja de 21,96 a 13,38. En x=1195, y=221–227, incluso el máximo se queda en −1, frente a +29 en el original. El valle mejora, pero el labio claro no continúa al salir del parche. Medir su recorrido, no volver a oscurecer la entrada.
- **D1 (F1b 1,10; L5c 0,59):** el RMS baja de 23,24 a 14,15 en y=250–254, pero en y=255–259 el máximo de luma relativa se queda en 0–6 (original: 38–48, x=1266–1276). Falta continuidad longitudinal de la luz que acompaña al pliegue. Confirmar esa cara en ambos extremos antes de cambiar el campo; no ampliar la mancha ni tocar la sombra D5.

Los pesos son nominales, no descuentos acumulables. Reproducir desde el directorio de scripts con `python continuidad_caras_pos1042.py ORIGINAL.png 992.png 1041.png 1042.png SALIDA`, usando el registro de `lote_planos_1015.py`. Lámina y CSV idénticos en dos ejecuciones diagnósticas. La siguiente tanda solo se dibuja si hay al menos diez correcciones independientes medidas y compatibles tras revisar A1–D5.

## Barrido A1–D5 antes de la próxima tanda

**Dos zonas con evidencia nueva, ninguna pintada.** [Normales separadas de B3 y C2](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/normales_enlace_pos1042.py). Ejecutar desde scripts: `python normales_enlace_pos1042.py ORIGINAL.png 992.png 1042.png SALIDA.csv`. 21 estaciones intercaladas entre los nudos de 1017, tres escalas, dos CSV idénticos. Las pendientes se miden en luma por píxel; no miden anchura.

| ID | Decisión previa |
|---|---|
| A1 | No repetir el ajuste de brillo; muesca residual sin una separación nueva entre piel y cuero. |
| A2 | Mantener el cruce; falta separar cara y borde antes de mover el anclaje. |
| A3 | Conservar la caída local como evidencia; no se ha medido otro tramo homólogo. |
| A4 | Pendiente restaurar la continuidad de A4b; no alterar A4a ni levantar la reserva y≥350 sin dos anclas. |
| A5 | Preservar el apoyo inferior; no cambiar el hombro de nuevo sin otra evidencia. |
| B1 | No reabrir el valle ya tratado sin verificar el enlace de salida. |
| B2 | No tocar la diagonal; no hay dos contornos homólogos nuevos. |
| B3 | **(corrección) Preparar el lado interior del pliegue**, separado de la subida inferior. En x=1132, 1133, 1135, 1136 la mediana de la caída es 22,18 en el original y 2,20 en 1042 a σ1,15; el déficit se confirma en las otras dos escalas. Mantener el borde inferior medido. |
| B4 | Retener solo la evidencia de luz local; no cambiar el contacto inferior. |
| C1 | Identificado el labio claro faltante; preparar anclas de salida, no repetir la entrada oscura. |
| C2 | **(corrección) Preparar el giro antes del nudo**, no mover el cordón. En x=1214, 1215, 1217, 1219, la caída a σ1,15 está a −4,00 px en 1042 frente a 0,00 en el original (medianas); el desfase conserva signo en las otras escalas. La subida posterior no es el giro. |
| C3 | No mover nudo ni cordón: falta un nuevo tramo distinguible en cuero. |
| C4 | Mantener el contorno externo protegido; falta medir una salida nueva del giro interior. |
| D1 | Preparar continuidad de luz con dos anclas; no repetir el parche ni extenderlo a D5. |
| D2 | Mantener el retorno conseguido; falta identificar nueva estación fuera de la banda ensayada. |
| D3 | Conservar el empalme local; no confundirlo con D5. |
| D4 | Preservar el apoyo distal; no reintroducir una segunda suela. |
| D5 | Sombra real protegida; falta continuidad de piel sin repetir el aclarado. |

B3 y C2 corresponden a F1b (1,10) y L5c (0,59) nominales; no se suman penalizaciones. Ninguna de las dos está aprobada para dibujar aún: primero confirmar el recorrido longitudinal y los controles vecinos. No hay diez cambios listos; 1042 sigue como candidata, 992 retenida, archivado 35/100.
