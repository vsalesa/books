# 1011 · Diez correcciones de contorno 1011

17 dic., 19:30 Madrid · Diez correcciones de contorno 1011 · 9 cotejos desde la 1002 mostrada a las 19:45 (58 desde la lámina 953).

Una sola salida: diez cambios distintos tras revisar los 18 puntos, 2.210 píxeles cambiados con respecto a 1010. Máscaras disjuntas y seis controles intactos. Se transportaron perfiles del propio estudio, no píxeles del original. El rojo muestra cambios, no mejoras.

B2, B3 y el arco D2 mejoran en las sondas. A1 crea un halo y C4 un doble borde. 1011 no se adopta; 992 retenida, máster intacto.

[A1–D5](REVISION_1010.md#1900-madrid--prevuelo-de-diez-cambios-sin-salida)

- (corrección) **A1** · La salida pasa de y303 a y298 (original y298), pero deja un halo claro visible.
- (corrección) **B1** · La sombra no enlaza con el labio; el máximo salta de y309 a y304 (original y307).
- (corrección) **B2** · En x1156 baja la pendiente 19,0→14,3 (original 13,6) sin mover el borde.
- (corrección) **B3** · En x1140, y322→325 frente a y326; mejora local, no confirma todo el labio.
- (corrección) **C1** · El empalme aún hace un quiebro; y203→202 en x1144 frente a y209.
- (corrección) **C4** · Aparece una franja suave exterior; el máximo en y216 permanece en x1269, no llega a x1277.
- (corrección) **D1** · Aumenta la subida en x1273; falta la rama de x1266 y el cabo no se separa limpiamente.
- (corrección) **D2a** · En y266 el borde pasa x1288→1291, coincide con el original; se ve algo blando.
- (corrección) **D2b** · En y318 pasa x1290→1285, coincide con el original; persiste una transición secundaria.
- (corrección) **D3** · La rama de y321 sigue en x1265 frente a x1267 y queda más débil.

No repetir estos transportes como parches. Siguiente: identificar qué caras hay que reconstruir juntas sin forzar máximos aislados. No cambia ninguna casilla ni la rúbrica. Archivo: 4/100 pruebas nuevas.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1011_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1011_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1011.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_curvas_1011.py)

## 20:00 Madrid · Por qué fallan A1 y C4 aunque cambie la posición

- **A1:** la sonda de posición mejora, pero en x1018/1024/1027, y304 queda 20–35 niveles Y′ por encima del original según sección y escala. A σ1,2, son 225/224/227 frente a 196/201/200. El halo no es solo una línea de borde equivocada: el plano claro ocupa demasiado. No desplazar otra vez el perfil. Separar sombra de contacto y piel, reutilizando niveles de piel próximos del propio estudio; comprobar y299, y304 e y308 y el empalme lateral.
- **C4:** en y216 aparecen dos subidas en 1011: x1269 (18,8) y x1277 (13,2 Y′/px a σ1,2). El original da 8,0 y 16,9, respectivamente, y el orden observado en 1011 se mantiene a las tres escalas. En y224 no llega la rama nueva: x1267 frente a x1273. No sumar otro borde al viejo. Reconstruir la cobertura del cuero y el fondo como una sola unión; preservar y208 como anclaje y usar y224 para comprobar la continuidad fuera de la máscara anterior.

Secciones a escala registrada, Y′ y σ0,85/1,2/1,65 como en 1010. No se retoca ninguna zona. 1011 no adoptada, 992 retenida, máster intacto, archivo 4/100.

## 20:30 Madrid · Apoyos A5 y B4: separar cuero, plantilla y canto

- **A5:** en x1064/1068, la subida del reborde de la plantilla se mantiene a 1–2 px del original (y396–398, σ1,2). Antes, en y394, la sombra de contacto está demasiado clara: 138/115 frente a 99/87 niveles Y′. En x1072 ya no conserva el mismo signo. Preparar solo el contacto continuo de x1064–1068, con el reborde como control; no extender por x1072 ni convertir el borde de la suela en extremo de A.
- **B4:** en x1212 original/1011, el perfil y349→365 es 160→129 frente a 107→208. La diferencia se prolonga por x1216: 167→115 frente a 131→216. La sombra que parece cerrar B en 1011 no termina en una plantilla de la misma lectura que la del original; el mayor gradiente cambia de plano. No mover ni acortar la diagonal. Antes de corregir, definir el plano receptor y el canto como dos superficies distintas, con un control fuera del remate.

Cortes verticales registrados, Y′ y σ1,2; contraste revisado con la imagen a 3×. No son medidas de ancho. Sin repintar: la 1011 sigue descartada, 992 retenida, máster intacto, archivo 4/100.

## 21:00 Madrid · Dos caras de A, no dos vetas

- **A3:** proteger y332–336: la subida principal está a 0–1 px del original. En y344/348, la bajada de piel a sombra ronda x1063–64 en ambos, pero en 1011 pierde relieve (σ1,2: 9,9/7,8 frente a 18,2/22,8 Y′/px). La misma pérdida aparece a las otras dos escalas. Preparar una unión oscura continua en el tramo inferior, no otra veta clara ni un desplazamiento de toda A. Usar y332/336 como controles y revisar la terminación antes de A5.
- **A4:** en y366 el borde principal coincide a 1–2 px, pero la subida es 16,5–33,0 frente a 4,0–7,0 Y′/px según la escala. En y358–362 compite otra rama cerca de x1126–27: no unirla al borde por ser más fuerte. Preparar la transición cuero–piel del tramo bajo sin mover el contorno ni suavizar la rama secundaria como si fuera el mismo plano.

Cortes horizontales registrados, A3 x1050–1084 y A4 x1096–1134; se comprobó a 3×. No son anchuras. Sin repintar ni cambiar rúbrica; 992 retenida, máster intacto, archivo 4/100.

## 21:30 Madrid · Qué planos faltan bajo C2, en C3 y junto a D5

- **C2:** en x1210/1214, el tramo y228→234 cambia de 146→112 y 129→98 en el original a 142→142 y 125→136 en 1011 (Y′, σ1,2). Preservar el plano en y228; reconstruir la caída inferior continua, no volver a tocar la bolsa superior de x1202 ni prolongar esta sombra hasta el nudo.
- **C3:** las luces no bastan. En y237/241, tras la cara en x1240, el valle x1244–1248 está 25–43 niveles Y′ demasiado claro a σ1,2. A las tres escalas sigue separado de ambas caras. Priorizar el valle de oclusión, manteniendo el frente y su unión inferior; no trasladar en bloque el nudo ni pintar una tercera lazada.
- **D5:** falta superficie de piel clara, no solo quitar un punto de borrón. A la izquierda de la sombra de contacto, x1258–1262 entre y273 y277 queda 19–23 niveles Y′ por debajo a σ1,2. En x1266, y269 coincide y se protege; x1270 cambia de signo entre y269 y y277. Preparar únicamente el plano interior de piel, con transición continua hacia el área sin tocar; no corregir la sombra de contacto en la misma máscara.

Original registrado y 1011; cortes verticales para C2 y horizontales para C3/D5 a σ0,85/1,2/1,65, y separación de planos comprobada a 3×. Sin prueba nueva; 992 retenida, máster intacto, archivo 4/100.

## 22:00 Madrid · B1 y D4: corregir el plano que recibe la sombra

- **B1:** el retoco de 1011 centrado en el labio deja sin resolver la piel que recibe la sombra. En y316 para x1112/1116/1120, 1011 marca 218/211/189 frente a 183/187/162 de referencia (σ1,2). La diferencia se mantiene al cambiar el suavizado. Preparar una penumbra que salga del labio y decaiga en el plano de piel, no oscurecer otra vez el cuero ni mover la unión con A. Conservar x1128–1132 y el labio y308–312.
- **D4:** en y335, x1254/1260/1266 pierde 21/11/27 niveles de la cara de plantilla que recibe el apoyo (σ1,2); x1272 coincide en 157 y sirve de control. Preparar continuidad en la cara receptora, sin tocar el borde exterior ni perseguir el cambio de plano grande que aparece en y339 al avanzar hacia x1272.
- **Tanda candidata:** A1, A3, A4, A5, B1, C2, C3, C4, D4 y D5. B4 sigue fuera: el reborde de plantilla no es el extremo de la correa. Antes de ejecutar, revisar los 18 puntos, validar máscaras disjuntas y 10 cambios reales y revisar el pie completo con superposición. La base de prueba puede conservar B2/B3 y los parciales de D2 de 1011 sin adoptarla como máster.

Cortes verticales registrados, Y′ a σ0,85/1,2/1,65, y lectura de planos a 3×. Sin prueba nueva; 992 retenida, máster intacto, archivo 4/100.
