# 1023 · Transiciones ancladas

**18 dic., 21:00 Madrid · Diez transiciones 1023 · 21 cotejos desde la 1002 mostrada a las 19:45 (70 desde la lámina 953).**

C1 y D3 recuperan contraste local, pero D4 parece una mancha bajo el talón. No se adopta: 992 retenida, máster intacto.

Una ejecución, diez cambios desde 992, 3.418 píxeles cambiados, siete puntos de control intactos y huellas significativas sin solape. Mejoran 28/32 sondas de píxel. Archivado: 16/100. Las sondas puntuales no equivalen a las medianas de la planificación.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/transiciones_1023.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_transiciones_1023.py) · [Plan de 18 IDs](TANDA_TRAS_1022.md)

- [ ] **A1 (corrección):** Valle más oscuro, aún demasiado suave en el conjunto.
- [ ] **A3 (corrección):** Recupera parte del flanco; x1071/y359 se aclara demasiado.
- [ ] **A4 (corrección):** Suaviza parte de la transición, pero x1115/y348 se aleja.
- [ ] **A5 (corrección):** Separa el apoyo sin acortar la correa; el pico x1085/y390 se pasa.
- [ ] **C1 (corrección):** La salida distal recupera contraste sin trasladar el canto.
- [ ] **C2 (corrección):** El valle se define algo mejor, todavía demasiado ancho.
- [ ] **C4 (corrección):** Interior más oscuro, pero la unión sigue sin el giro de la referencia.
- [ ] **D2 (corrección):** Dos cortes exteriores mejoran; x1294/y290 se aclara demasiado.
- [ ] **D3 (corrección):** Valle de cuero más legible sin tocar el borde exterior.
- [ ] **D4 (corrección):** Las cuatro sondas se acercan, pero queda una mancha de sombra rectangular visible a escala final.

Rúbrica nominal vigente: F1b (1,10) C4; L5c (0,59) A3/A4/C1/C2/C4/D2/D3; P3c (0,50) A1; P5a (0,40) A5/D4. No se calculan pesos efectivos ni se cambian notas. Detección asistida y cotejo visual a dos escalas.

D4: anclar arriba y abajo no basta si el perfil atraviesa tela que ya no pertenece al apoyo. Pausar esa zona hasta separar la máscara continua de suela de una sombra más estrecha, con límites tangenciales verificados. No repetir oscurecimiento ni usar 1023 como base.

Comando: `python lote_transiciones_1023.py original.png ENCAJES_992_ESTUDIO.png salida_1023`.

## Comprobación posterior · 21:30 Madrid

Sin nuevo dibujo. Nueve perfiles en normales de la salida inferior, no del canto superior. Tres muestras tangenciales por posición; σ=0,65 px. Desplazamiento positivo hacia la tela. El valle más próximo al apoyo oscila de −8 a −2 px y la subida más marcada de −3 a +4 px: no usar una sola anchura ni un borde de sombra universal.

En x1240–1270, 1023 oscurece la tela a +4 px entre 29,7 y 42,7 niveles respecto a 992, pero a +10 apenas entre 0,9 y 2,2. Es **una banda añadida** a una tela de base casi plana, no una continuación de la luz que recibe la tela en la referencia. Ejemplo x1258: original/992/1023 = 158,3/234,7/192,0 a +4 y 196,7/234,7/232,6 a +10. Ambas sondas quedan más claras que el original: la mancha visible no prueba un exceso de oscuridad absoluto. A x1246 la propia tela baja de 200,7 a 144,1 entre +6 y +10; parte de la señal exterior es un pliegue o su textura, no el límite de la suela.

**Decisión D4 (P5a · 0,40 nominal):** no seguir oscureciendo ni definir la máscara con un umbral de luminancia. Dejar D4 fuera de la próxima ejecución hasta separar el borde físico, la sombra de contacto y lo que sigue la dirección de la tela. Usar una franja de control exterior antes de tocar el apoyo. 992 retenida, máster intacto, archivado 16/100. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/limites_d4_1023.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/limites_d4_1023.py).

## Tramos no tocados en 1023 · 22:00 Madrid

Veinte cortes registrados a igual escala, cuatro por zona. 992 y 1023 coinciden en ellos. Las transiciones se revisaron también en recorte; la posición de un máximo tonal no define por sí sola el ancho.

- **B1 (corrección, P3c · 0,50 nominal):** reconstruir el paso frontal al valle en x1111–1115, no el parche derecho x1125 de 1022. A x1111, y303 es 161,3/117,1 (original/992) y y306 es 106,5/124,5. El signo se invierte; no aclarar todo el tramo ni mover el labio.
- **B2 (corrección, F1b · 1,10 nominal):** recuperar el giro del tramo distal x1192–1196, no mover el centro ya ensayado. A x1196 el descenso coincide en y306 pero mide −28,2/−7,7; el valle original y310 mide 107,8/172,6. Mantener el borde exterior y dar continuidad al giro interior, sin inferir anchura.
- **C3 (corrección, L5c · 0,59 nominal):** restituir el canal oscuro tras el nudo en y250–253, distinto de las dos caras superiores de 1022. A y250, x1235 mide 85,0/152,7 y x1237 mide 127,6/118,5. No dibujar otra hebra.
- **D1 (corrección, L5c · 0,59 nominal):** separar el valle interior del plano visible a y254, no volver a desplazar el contorno. Original/992: x1274 = 118,8/166,9 y x1280 = 154,6/204,3. A y258 cambia la estructura: x1274 ya coincide, así que apagar la intervención al acercarse a ese control.
- **A2, pendiente:** entre y252–261 los máximos cambian de dirección y el recorte mezcla piel clara y cuero. No hay borde homólogo continuo que justifique un desplazamiento.

Cuatro cambios delimitados. D4 sigue excluida. Faltan seis cambios independientes y revisar el mapa completo antes de ejecutar. Sin nuevas puntuaciones ni pesos efectivos; 992 retenida, máster intacto, archivado 16/100. [Cortes CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/perfiles_libres_1023.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/perfiles_libres_1023.py).

**22:30 Madrid:** [Tanda preparada tras 1023: diez cambios, mapa completo](TANDA_TRAS_1023.md). Sin render; D4 fuera.
