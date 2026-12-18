# Prueba 1014 · Diez flancos separados sobre 992

**18 dic., 03:30 Madrid · Diez flancos separados 1014 · 12 cotejos desde la 1002 mostrada a las 19:45 (61 desde la lámina 953).** A3 y C3 ganan relieve en recorte, pero C4 y D1 dejan halos y A1 no cierra el arco. 1014 no se adopta; 992 retenida, máster intacto.

[Pie](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FLANCOS_1014_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FLANCOS_1014_RECORTES.jpg) · [Estudio](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FLANCOS_1014_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/flancos_1014.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_flanques_1014.py)

[Mapa numerado A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg)

Diez cambios en una sola salida, 2.387 píxeles desde 992, sin solapes y seis recortes reservados idénticos. Perfiles de luminancia dibujados con interpolación cúbica, transportes dentro de 992 en B3/D2 y suavizado local en C1. No se copian píxeles del original. Se comparó a la misma escala y con superposición al 50 %; rojo señala diferencias con 992.

Décima corrección, **C3**: en y231/x1237 la cresta del original da 161 y 992 da 109; en y234/x1235, 180/110. Mediana de tres filas a σ1,2 y signos comprobados a σ0,85/1,65. Se intervino en la entrada a la cresta y228–235, no en la salida de 1013. Las otras nueve correcciones están justificadas en la [revisión precedente](REVISION_1013.md).

## Revisión de los 18 puntos antes de ejecutar

- **A1 · Incluido.** Inicio de sombra de contacto x992–1007; se guarda la salida.
- **A2 · Fuera.** No se ha homologado el segundo flanco; no repetir la pieza pegada.
- **A3 · Incluido.** Entrada alta junto al dedo y330–342, no la máscara anterior de y348.
- **A4 · Fuera.** El ribete no es homólogo del plano receptor aún.
- **A5 · Fuera.** No hay hipótesis nueva para el hueco; no repetir 1013.
- **B1 · Incluido.** Brazo de la T antes del gradiente de salida.
- **B2 · Fuera.** La evidencia favorable de 1013 no se arrastra a 992.
- **B3 · Incluido.** Primer empalme inferior x1136–1154; se excluye la bifurcación de x1160.
- **B4 · Fuera.** La cara receptora cambia de material aparente; no repetir un parche de luz.
- **C1 · Incluido.** Dureza del borde alto, anclado antes de x1172; se deja el inferior.
- **C2 · Fuera.** La diferencia hacia x1222 no identifica por sí sola el borde.
- **C3 · Incluido.** Cresta que entra en el nudo y228–235, antes de la salida ensayada.
- **C4 · Incluido.** Silueta visible que falta arriba del retorno; se conserva el retorno inferior.
- **D1 · Incluido.** Cara entre cabo y arranque del talón; Y241–252.
- **D2 · Incluido.** Hombro exterior alto y263–286, sin extrapolar al cierre.
- **D3 · Incluido.** Interior y299–309, sin mover el segundo flanco.
- **D4 · Fuera.** El punto claro del canto no está homologado; no extender el ajuste al plano común.
- **D5 · Fuera.** Borrón visible; quitar pendiente no aisló un valle oscuro.

## Resultado por punto

- (corrección) **A1** · La sombra se acerca al valor pero queda cortada en el centro del arco.
- (corrección) **A3** · La cara aclara sin repetir la junta oscura; no resuelve el flanco en toda su longitud.
- (corrección) **B1** · Brazo de la T más visible; sobrepasa el ancla x1111/y309.
- (corrección) **B3** · Suaviza el primer tramo; el contorno completo no se recupera.
- (corrección) **C1** · El borde alto se suaviza poco; la sonda de x1156 empeora.
- (corrección) **C3** · La cresta del cruce vuelve a leerse en recorte.
- (corrección) **C4** · El cuero no gana silueta continua: aparece un halo junto al retorno.
- (corrección) **D1** · Se oscurece la franja, pero queda despegada del cabo en un parche.
- (corrección) **D2** · Las tres sondas se acercan y el hombro se curva mejor; no conserva un borde suficientemente limpio.
- (corrección) **D3** · El primer flanco gana dureza en un lado y no restituye todo el perfil.

Mantener como evidencia local la cresta de C3 (x1237/y231: 109,2→156,3, referencia 160,5). Para C4/D1 hay que asignar superficies y recomponer el borde con separación cuero/fondo: otro ajuste de luminancia unido por una máscara repetiría el halo. 992 estudio retenido, 982 base de pintura y máster 452 intacto. Archivo: 7/100.

## 18 dic., 04:00 Madrid · El borde anterior no desaparece

- **C4 (corrección candidata):** en y215/y218, 1014 conserva los bordes en x1268/x1266 (23,4/23,1 Y′/px) y añade x1277/x1276 (11,5/10,6). El original da x1277/x1275 como salida dominante (17,8/18,7); en y215 solo hay una transición interior más débil. Sustituir la frontera prematura por el plano de cuero hasta su salida, no sumar una segunda franja. Reservar y212 para validar el empalme y no tocar el retorno y224.
- **D1 (corrección candidata):** en y244, la referencia tiene dos transiciones de fuerza similar x1273/x1281 (16,6/16,8), pero 1014 deja la interior dominante y una salida débil desplazada a x1283 (19,0/9,7). En y247–250 se repite la pérdida de dominio del lado exterior. Reconstruir las dos fronteras y sus planos por separado, con el cabo anclado antes de y241 y el control inferior en y253. No extender el cambio a D2.
- **A1:** la sombra de 1014 acerca el mínimo (y296 frente a y295 del original en x998–1006), pero en x1002 la salida queda en y302 mientras la referencia presenta y297 e y306. Es un desacople entre salida del cuero y pliegue; no se añade otro oscurecimiento ni se cuenta una corrección hasta localizar cuál continúa a cada lado.

Perfiles de luminancia: mediana de tres filas o columnas, máximos ascendentes de la derivada a σ1,2 y controles σ0,85/1,65; no son medidas de ancho. Dos correcciones candidatas de composición por superficies, no se ha repintado. 1014 último cotejo, 992 retenida, máster intacto, archivo 7/100.

## 18 dic., 04:30 Madrid · Tres uniones delimitadas por sus dos lados

- **A1 (corrección candidata):** entre x996, x1000 y x1004 el descenso del original empieza en y290, con −23,4/−23,0/−14,9 Y′/px. En 992 aparece en y296 y es mucho más débil (−6,6/−7,0/−6,3). Falta la entrada al contacto, no solo el mínimo oscuro. Rehacer desde esa entrada hasta la salida superior del contacto en y300–303, sin seguir como si fuese el mismo borde la subida inferior y305–308, que pertenece al relieve de la piel. Control inmediato en x1012, donde el perfil de salida se reúne.
- **A3 (corrección candidata):** la hendidura tiene dos caras continuas. En y334/346/352, el descenso del original está en x1061/1064/1064 y la subida en x1066/1069/1069. En 992 el descenso dominante está 3–5 px a la izquierda; la subida en el lado correcto es apenas 1,0/3,5/3,2 Y′/px. Sustituir la transición que queda a la izquierda y reconstruir ambas caras como una sola sección continua, no aclarar un parche independiente. Usar y340 y y358 para comprobar que la unión no se parte.
- **B1 (corrección candidata):** en x1111/x1115 ambos tienen salida en y312/y313, pero en 992 es más abrupta (27,6/25,9 frente a 15,5/16,7). El descenso anterior también está debilitado (−5,8/−5,6 frente a −17,6/−17,8). Conservar la salida, recuperar el labio anterior y reducir el salto; no volver a pintar el brazo de la T de x1103–1107. Validar x1119 antes de acercarse a B3.

Y′: mediana de tres líneas paralelas y derivada con signo a σ1,2, comprobada a σ0,85/1,65. Las posiciones delimitan transiciones, no anchuras. Cinco candidatos junto con C4/D1, ninguno ejecutado. 1014 último cotejo, 992 retenida, máster intacto, archivo 7/100.

## 18 dic., 05:00 Madrid · Cuatro perfiles, sin mover el canto

- **A5 (corrección):** cambiar la rampa anterior al canto, en vez de profundizar el hueco con otro parche. En x1064, la subida principal llega en y396 en el original (21,2 Y′/px); en 992 la subida fuerte se adelanta a y390 (21,2) y en y399 solo queda 3,4. En x1068 se repite el adelanto. Reconstruir la salida y389–398, protegiendo la caída de y401–403.
- **B4 (corrección):** la cara receptora, no el extremo de la correa, presenta un arco adelantado en el original. En x1196/1202, subida y350/349 y caída y360/358; 992 sube en y353/352 y cae en y364/363. Sustituir ese pequeño tramo de dos flancos sin copiar las otras subidas de la suela ni abordar x1214+, donde las ramas compiten.
- **D4 (corrección):** recobrar el flanco alto del apoyo antes de la raya clara del canto. En x1252/1258/1264 la referencia sube en y331/330/328 con 14,1/12,2/14,5; 992 apenas sube en y330/332/331 con 2,0/3,9/3,6. La subida fuerte de 992 está más abajo (y345/344/340) y es otro límite. Conservarla: no unir los dos flancos en un parche ni extender el alcance al perfil completo de la suela.
- **D5 (corrección):** en y274/278, el flanco oscuro lateral coincide a ±1 px, pero es demasiado difuso (−7,8/−9,4 en 992 frente a −15,3/−14,2). Concentrar la transición conservando sus extremos y su centro, en vez de aclarar todo el borrón. No extender el ajuste a y266 o y282, donde no sigue una correspondencia fiable. Validar que el contacto natural no se convierta en línea dura.

Y′/px, signo y posición de la derivada a σ1,2 y controles σ0,85/1,65 sobre perfiles de tres líneas. Son flancos tonales, no anchuras. Nueve correcciones candidatas, ninguna ejecutada. 1014 último cotejo, 992 retenida, máster intacto, archivo 7/100.
