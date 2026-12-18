# 1022 · Empalmes y planos de contacto

**18 dic., 19:00 Madrid · Diez empalmes y planos 1022 · 20 cotejos desde la 1002 mostrada a las 19:45 (69 desde la lámina 953).**

C3 recupera parte del relieve y D5 pierde borrón; C4 conserva un escalón y D4 deja dos franjas separadas. No se adopta: 992 retenida, máster intacto.

Una ejecución, diez cambios desde 992, 3.899 píxeles cambiados, siete puntos de control intactos y huellas significativas sin solape. Mejoran 26/32 sondas de píxel, cinco siguen iguales y una empeora. Archivado: 15/100. Las sondas puntuales no equivalen a las medianas de tres muestras de la planificación.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTACTOS_1022_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTACTOS_1022_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTACTOS_1022_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contactos_1022.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_contactos_1022.py) · [Plan de 18 IDs](TANDA_TRAS_1021.md)

- [ ] **A2 (corrección):** Giro interior más legible sin trasladar el canto.
- [ ] **A3 (corrección):** Separa piel y valle inferior, pero el relieve aún es suave.
- [ ] **A5 (corrección):** Recupera claros y oscuros; queda claro de más en el extremo izquierdo.
- [ ] **B1 (corrección):** Aflora la cara frontal sin desplazar el labio; contraste todavía débil.
- [ ] **B2 (corrección):** Se suaviza el centro local; conservar extremos fijos.
- [ ] **B3 (corrección):** Baja el brillo de la piel receptora; la unión aún aparece blanda.
- [ ] **C3 (corrección):** Dos caras del nudo mejor separadas; no se añade hebra.
- [ ] **C4 (corrección):** El borde se acerca en tres puntos, pero conserva un escalón visible.
- [ ] **D4 (corrección):** La tela baja de brillo, pero la arista vieja no se integra y queda una franja separada.
- [ ] **D5 (corrección):** Atenúa el borrón inferior sin mover cuero ni sombra de contacto.

Rúbrica nominal vigente: F1b (1,10) B2/C4; L5c (0,59) A2/C3/D5; P3c (0,50) A3/B1/B3; P5a (0,40) A5/D4. No se calculan pesos efectivos ni se cambian notas. La detección combina muestras asistidas y cotejo visual a dos escalas.

Siguiente: medir una sección continua desde la cara de suela hasta la tela en D4, sin dos parches independientes; separar el escalón de C4 de la sombra del giro. Evitar repetir el aclarado de D5 sin evidencia nueva.

Comando: `python lote_contactos_1022.py original.png ENCAJES_992_ESTUDIO.png salida_1022`.

## Comprobación posterior · 19:30 Madrid

Sin nuevo dibujo. Catorce secciones de tres píxeles de ancho, mediana tangencial y suavizado σ=0,8 px; mismas estaciones en original, 992 y 1022. Coordenadas del pie registrado. Estos cortes no equivalen a medir anchuras en normales.

- **D4 (P5a · 0,40 nominal).** En x1257, la referencia cae hasta 83,0 en y358 y aumenta hasta +22,1 por píxel al salir (y363). En 1022 la caída posterior más fuerte es −5,5 en y361: oscurecer la tela no restituyó el valle continuo. El ascenso temprano en y353 sigue en +9,9, igual que en 992. En x1242 la pendiente antigua en y349 incluso aumenta de +21,1 a +23,6, frente a +8,7. Próximo ensayo: reemplazar el perfil completo entre cara y tela como una sola sección, con anclas fuera de la unión. No sumar una tercera franja ni desplazar el contorno entero.
- **C4 (F1b · 1,10 y L5c · 0,59 nominales).** En y229/y232 el ascenso exterior ya coincide en x1275/x1276, pero su pendiente es +28,9/+37,3 frente a +24,6/+23,9. En y232, el mínimo interior queda en x1266 (122,4) y el original en x1263 (66,8). No desplazar ambos bordes juntos: anclar la salida exterior y reconstruir el giro interior por separado, sin añadir un contorno paralelo.

No se adoptan cambios ni se modifican notas. 992 retenida, máster intacto, archivado 15/100. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/secciones_1022.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/secciones_1022.py). Reproducción: `python secciones_1022.py original.png ENCAJES_992_ESTUDIO.png CONTACTOS_1022_ESTUDIO.png > secciones_1022.csv`.

## Anclas laterales · 20:00 Madrid

Sin nuevo dibujo. Dieciséis cortes con el mismo método de las secciones anteriores, en zonas que 1022 dejó intactas. Las crestas tonales se usan como anclas de contraste, no como prueba de anchura.

- **A4 (corrección, L5c · 0,59 nominal):** en y348/352 el ascenso está a 1 px de la referencia pero es 2,5–2,8 veces más brusco (+46,5/+50,2 frente a +18,4/+17,7). Suavizar solo esa transición sin mover el arco. No extrapolar a y344/356: los máximos ya no son homologables.
- **C1 (corrección, L5c · 0,59 nominal):** en la salida distal x1172–1184, el valle precede al canto en ambos dibujos; a x1180 el mínimo coincide en y220, pero queda en 110,9 frente a 89,0. Reconstruir el valle y moderar la salida desde esa ancla, no repetir el traslado del canto de 1021.
- **D2 (corrección, L5c · 0,59 nominal):** a y290/294 el ascenso exterior coincide en x1295, pero está 9,5–9,9 niveles por píxel más duro. Suavizar la rampa sin desplazar el perfil; no confundirla con el giro interior D3.
- **B4, pendiente:** en x1219–1228, la cresta más fuerte salta 8–10 px entre original y copia. No prueba que la correa deba moverse: falta separar su fin de la arista de suela. No se cuenta para la tanda.

Cinco cambios delimitados contando C4 y D4 de la revisión anterior. Antes de pintar faltan cinco cambios distintos y el barrido completo A1–D5. Sin nuevas puntuaciones ni pesos efectivos; 992 retenida, máster intacto, archivado 15/100. [Cortes CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_laterales_1022.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_laterales_1022.py); mismos tres argumentos que el script de secciones.

**20:30 Madrid:** [Tanda preparada tras 1022: diez cambios, mapa completo](TANDA_TRAS_1022.md). Sin render.
