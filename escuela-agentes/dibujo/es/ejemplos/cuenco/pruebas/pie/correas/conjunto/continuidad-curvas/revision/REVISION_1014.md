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
