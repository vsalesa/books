# 1024 · Remates sin D4

**18 dic., 23:00 Madrid · Diez remates 1024 · 22 cotejos desde la 1002 mostrada a las 19:45 (71 desde la lámina 953).**

B3 y D5 mejoran en recorte, pero A1/A3 dejan marcas y B2 endurece la entrada. No se adopta: 992 retenida, máster intacto.

Una ejecución, diez cambios desde 992, 1.995 píxeles cambiados, siete puntos de control intactos y huellas significativas sin solape. Mejoran 28/30 sondas de píxel. D4 intacta en todo el rectángulo de control. Archivado: 17/100. Las sondas puntuales no equivalen a las medianas de la planificación.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_1024.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_remates_1024.py) · [Plan de 18 IDs](TANDA_TRAS_1023.md)

- [ ] **A1 (corrección):** Se recupera contraste, pero la salida deja una junta clara.
- [ ] **A3 (corrección):** El relieve aparece, pero el giro se lee como una raya nueva.
- [ ] **A5 (corrección):** La cara izquierda se acerca; la unión aún no tiene continuidad.
- [ ] **B1 (corrección):** El frente se distingue algo mejor del valle, sin mover el labio.
- [ ] **B2 (corrección):** Se recupera el valle distal, pero x1192/y306 se oscurece de más.
- [ ] **B3 (corrección):** Baja el resalte de piel sin tocar el centro del valle.
- [ ] **C2 (corrección):** Aflora luz a x1229; a x1225 la pieza se aclara demasiado.
- [ ] **C3 (corrección):** El canal inferior se separa parcialmente sin añadir hebra.
- [ ] **D1 (corrección):** Oscurece el plano interior, sin mover la silueta.
- [ ] **D5 (corrección):** Atenúa el borrón alto y mantiene el contacto; no se tocó el tramo inferior.

Rúbrica nominal vigente: F1b (1,10) B2; L5c (0,59) A3/B3/C2/C3/D1/D5; P3c (0,50) A1/B1; P5a (0,40) A5. No se calculan pesos efectivos ni se cambian notas. Detección asistida y cotejo visual a dos escalas.

Siguiente: comprobar en A1 si la antigua línea de contacto y la nueva rampa persisten como dos superficies. En A3, comprobar el giro completo antes de volver a pintar el flanco. No repetir D4 hasta distinguir suela, sombra y tela.

Comando: `python lote_remates_1024.py original.png ENCAJES_992_ESTUDIO.png salida_1024`.

## Comprobación posterior · 23:30 Madrid

Sin nuevo dibujo. Doce cortes, dos bandas fijas por corte, pendientes de ambos signos. Se compara la ubicación y la fuerza de cada cambio, no solo el valor de píxel. Mediana tangencial de tres muestras y σ=0,8 px; las pendientes no miden anchura.

- **A1 (P3c · 0,50 nominal).** En x1031 aparece un ascenso débil en y297 (+10,5), cerca del y298 original (+22,1), pero sigue dominando el filo antiguo en y304 (+37,3, frente a +44,6 en 992). En x1035 ocurre lo mismo (+8,7 en y299, +49,1 en y305). Si se modifica el contacto, sustituir el filo viejo en el mismo perfil; no sumar otra rampa. Rechazar si la cresta antigua sigue siendo dominante en los cortes centrales.
- **A3 (L5c · 0,59 nominal).** A y329 la salida positiva se acerca (x1064 +10,7 frente a referencia x1065 +31,2), pero la caída antigua queda en x1055 (−12,0, antes −12,4), lejos de x1061 (−21,8). A y333 se repite el desfase de 6 px. Esto concuerda con la raya visible: se levantó la cara sin mover ni sustituir su valle. Probar solo un perfil acoplado caída–ascenso con extremos fijos, no un brillo aislado.
- **B2 (F1b · 1,10 nominal).** En x1192 el descenso temprano pasa de −16,7 a −20,4 en y304, frente a −18,3 en y303 original. En x1196 mejora el descenso tardío, pero no compensa el endurecimiento del comienzo. Conservar x1188 como control y no prolongar la corrección hacia ese extremo.

No hay cambio de nota o de peso efectivo. Conservar 992; máster intacto, archivado 17/100. D4 sigue en pausa. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/lectura_bordes_1024.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lectura_bordes_1024.py).

## Tramos de reserva · 19 dic., 00:00 Madrid

Dieciséis cortes que 1024 no tocó; 992 y 1024 coinciden en todos. Mediana tangencial de tres muestras y σ=0,8 px. Se cotejaron los recortes antes de interpretar el ascenso como borde.

- **A4 (corrección, F1b · 1,10 nominal):** en el tramo alto y331–343, la salida de cuero a piel se detecta 4–10 px más a la izquierda en 992. En y335 x1116/1110, en y339 x1116/1112. Reconstruir solo la curva superior entre sus anclas; no repetir la transición tonal y348/352 ni mover la correa completa. Solo se dispone de un borde, no de ancho.
- **B4 (corrección, P5a · 0,40 nominal):** en x1198 y x1202 se distingue una salida local de un valle previo a la suela. El ascenso está a y349 en ambos cortes del original y a y353 en ambos de 992. Limitar la intervención al extremo de la unión visible: cerca de x1206 la cresta dominante salta a la suela y deja de ser una medida del mismo borde. No extrapolar.
- **C4 (corrección, F1b/L5c · 1,10/0,59 nominales):** entre y200 y 212, el perfil superior se cierra demasiado pronto. Desviación exterior 992–original +2, +1, −4, −6 px, con pendientes de salida de +50 a +57 frente a +31 a +34. El cambio de signo impide una traslación uniforme. Probar una sola curva superior con y200/204 de ancla y corregir el giro hacia y208/212, sin volver al empalme inferior ensayado.
- **D2 (corrección, L5c · 0,59 nominal):** en el tramo bajo y305–313, la salida exterior coincide o difiere como máximo 1 px, pero sube entre 14 y 18 niveles por píxel más rápido en 992. Suavizar allí sin mover el contorno. y317 ya mezcla otra arista y queda fuera del ajuste.

Siete cambios delimitados contando A1, A3 y B2 de la revisión anterior. Antes de ejecutar faltan tres distintos y revisar todo el mapa. D4 sigue en pausa. Sin prueba nueva, notas o pesos efectivos: 992 retenida, máster intacto, archivado 17/100. [Cortes CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/reservas_1024.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/reservas_1024.py).

**19 dic., 00:30 Madrid:** [Tanda preparada tras 1024: diez cambios, mapa completo](TANDA_TRAS_1024.md). Sin render; D4 fuera.
