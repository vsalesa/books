# 1027 · Continuidad de cara y sombra

**19 dic., 07:00 Madrid · Diez correcciones 1027 · 25 cotejos desde la 1002 mostrada a las 19:45 (74 desde la lámina 953).**

C1 enlaza mejor y D1 recupera el valle medido, pero D1 deforma el contorno y B1 deja una mancha clara. No se adopta: 992 retenida, máster intacto.

Una ejecución desde 992, diez cambios y 1.711 píxeles. Sondas: 25 más cerca, una intacta y cuatro más lejos. Huellas significativas disjuntas; D5 intacta y la zona de contacto D4 protegida, exceptuado únicamente el interior de D3 ya delimitado antes de guardar el dibujo. Archivado: 20/100. Las sondas no miden anchura ni calidad global.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_1027.csv) · [Control C1/D1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_continuidad_1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_continuidad_1027.py) · [Plan A1–D5](TANDA_TRAS_1026.md)

- **A1 (corrección):** La salida gana contraste, pero aún se lee el corte de material.
- **A3 (corrección):** Retorno bajo más legible; falta continuidad de relieve.
- **B1 (corrección):** La nueva caída deja un parche claro en la cara.
- **B2 (corrección):** Se distingue el final del valle, sin cerrar el empalme.
- **B3 (corrección):** La sombra bajo la correa gana profundidad local.
- **C1 (corrección):** Los dos empalmes no empeoran; corrección más continua.
- **C2 (corrección):** Se recupera un par claro-oscuro corto, sin definir textura.
- **C3 (corrección):** Arista central algo más legible.
- **D1 (corrección):** Valle y salida con signo correcto, pero contorno exterior ondulado.
- **D3 (corrección):** Resalte interior visible sin tocar la unión con la suela.

C1: medianas de error en entrada/salida 7,45→6,95 y 9,30→9,05, máximos 10,3/14,6 sin cambio. D1: signo correcto en los cinco valles y cinco salidas; error mediano del valle 116,5→2,7 y de salida 33,3→14,4. Falla el cotejo visual: el borde lateral avanza y retrocede; en otra tanda hay que fijar el contorno y reconstruir solo el relieve que cae dentro. B1: revisar la continuidad longitudinal del labio y la cara en vez de intensificar la mancha. C4 y D4 siguen en pausa.

## Comprobación del contorno y de la mancha · 19 dic., 07:30 Madrid

[142 lecturas reproducibles](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contorno_1027.csv) · [Script de lectura](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_contorno_1027.py)

- **D1:** Como indicador del lado luminoso, seguí el último cruce ascendente de luminancia 218, separado del máximo de pendiente. Entre y257/258 salta x1282→1287 al entrar en la 1027, mientras el original va x1287→1288; al salir, en y268/269 vuelve x1292→1289, frente a x1292→1292. Entre esos extremos sí se acerca el original. No fijar el borde de 992 como si fuera el original ni volver a cortar en y258/269: localizar los empalmes reales por arriba y abajo antes de trasladar el contorno completo. Este trazado no es una silueta física; sirve para localizar el quiebro del recorte.
- **B1:** La mancha clara se corta longitudinalmente. En y308, x1129→1130, la referencia sube +12,5, la 992 cae −3,7 y la 1027 cae −42,7. En y307 se repite el cambio de signo (+8,2 / +3,7 / −32,3). Antes de retocar el contraste normal, mantener continuidad de la cara más allá de x1130; no oscurecer toda la mancha para esconder su borde.

Sin nuevo dibujo. C1 conserva la mejora local de la prueba rechazada como evidencia; no se ha integrado. 992 y máster intactos, 20/100.

## Búsqueda de empalmes fuera del parche · 19 dic., 08:00 Madrid

[336 lecturas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_pos1027.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_anclajes_1027.py)

- **D1:** Extendí el cotejo hasta y297 y varié el nivel de luminancia: 200, 211, 218 y 226. En y249 la separación es todavía de 5–8 px; por encima no hay cierre verificado y el nivel 226 llega a saltar a otra estructura en y246. Abajo, los niveles convergen a 0–1 px en y294–297 (en y297 son 0/0/0/+1). Hay anclaje inferior probable; no hay anclaje superior equivalente. Pausar la traslación de D1 y localizar el enlace con C4, sin repetir un corte rectangular. Estos cruces no miden anchura.
- **B1:** Más allá de x1130 la referencia sigue más clara en y305–311. En x1137, y305/307/309/311, la diferencia original−992 es +50/+34/+51/+80 niveles. En y314 incluso cambia de signo entre x1132 (−7) y x1136 (+58). La mancha no se corrige cerrándola en x1130: seguir la cara diagonal hasta un anclaje real y tratar la transición del labio por separado.

Sin dibujo ni cambio de puntuación. Próximo paso: buscar anclajes en el cruce alto y, mientras tanto, avanzar otros IDs sin depender de D1/B1. 992 y máster intactos, 20/100.

## D2: borde lateral y entrada al apoyo · 19 dic., 08:30 Madrid

[135 lecturas / readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/d2_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_d2_pos1027.py)

- **D2, y294–310:** los cuatro cruces de luminancia 190–220 son únicos en ambos dibujos y difieren como máximo 0,92 px en las 17 filas. No desplazar en bloque este tramo ni confundir el cruce 230 con la silueta.
- **D2/D4, desde y311:** la pendiente máxima a la derecha empieza a separarse (y311: x1288,5 original / x1289,5 retenida; y317: x1285,5 / x1289,5). A la vez, los cruces más claros saltan a otra transición. El recorte muestra que ahí empiezan a mezclarse el perfil de cuero, el fondo y el apoyo. No convertir esas distancias en anchura ni extender una corrección de D2 dentro de D4. Para la próxima tanda, aislar primero el canto de cuero y ubicar su encuentro con la suela.

Solo diagnóstico. 992 retenida, máster intacto, archivado 20/100.

## A2: anclaje en el borde visible de B · 19 dic., 09:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cruce_a2_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_cruce_a2_pos1027.py)

Al superponer las correas, separé el borde de B que da al fondo del canto diagonal de A que pasa por encima. Medí 50 columnas por imagen, promediando tres perfiles vecinos por columna para no confundir poros con el borde. En x1098/1101/1104/1107/1110/1113, el borde visible de B queda 2/2/1/2/2/3 px más abajo en 992. En x1131/1134/1137 coincide. En x1128 el original tiene dos descensos cercanos (y275,5 e y277,5): no tomar el pico más fuerte como desplazamiento si rompe el trazado.

Para la próxima tanda, fijar el extremo derecho de B y medir por separado el canto superpuesto de A. Esta lectura acota el empalme, pero no justifica mover toda B, cambiar su anchura ni extender un retoque sobre A2 sin delimitar ambos materiales. Sin dibujo nuevo: 992 retenida, máster intacto, archivado 20/100.

## A2: canto diagonal separado del borde de B · 19 dic., 09:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/canto_a2_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_canto_a2_pos1027.py)

Seguí nueve secciones del labio de A, con tres suavizados por sección. A escala 0,9, en y295 la referencia sube en x1100 (+11,66) y cae en x1103 (−16,61); 992 apenas sube (+3,76) y no recupera esa caída (−0,18). En y304 el par es +27,56/−15,44 frente a +0,57/−0,23. El máximo positivo en esas ventanas sigue el mismo canto, no el límite B/fondo. En y286 la segunda pendiente del original es positiva: ese tramo no admite copiar el mismo par de pendientes.

**Pendiente A2 (corrección):** recuperar el relieve continuo del canto donde el par claro–oscuro se verifica (y289–304), sin arrastrar B, sin extender el ajuste por y286 y sin medir anchura con esos picos. Usar los extremos de la diagonal y comprobar la unión de ambas caras antes de fijar el perfil. Es un cambio distinto del desplazamiento de borde descartado. Se reserva para una tanda conjunta, no se ha dibujado. 992 retenida, máster intacto, archivado 20/100.

## A5 y B4: separar el contacto de la suela · 19 dic., 10:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/apoyos_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_apoyos_pos1027.py)

- **A5 (corrección), x1117–1123:** en el original, después del contacto oscuro, la cara iluminada de la suela aparece en y378,5/376,5/375,5 con pendientes +19,19/+17,30/+12,80. En 992 no hay un ascenso comparable ahí; en x1120 y1123 persiste una caída en y379,5 (−12,06/−14,86). Reconstruir la salida hacia la suela sin mover el pie de la correa ni aclarar todo el bajo. No extrapolar hacia x1105–1114: ahí cambian las crestas y su secuencia.
- **B4 (corrección), x1199–1202:** el ascenso principal del original hacia la suela está en y347,5/348,5 (+23,05/+23,48). En 992 ya existe un ascenso anterior más débil (+9,90/+9,94) y domina una segunda arista en y352,5 (+18,96/+17,28). Reunir ambas en un único perfil de contacto y transición, no superponer otro reborde. Conservar el anclaje en x1190 (y354,5/355,5) y no prolongar al tramo x1205–1214 sin separar sus crestas.

Son dos cambios distintos y compatibles con A2. Los registros son pendientes tonales cotejadas con el recorte, no mediciones de anchura. Sin dibujo nuevo: 992 retenida, máster intacto, archivado 20/100.

## B1: seguir la diagonal de cara, valle y salida · 19 dic., 10:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/b1_diagonal_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_b1_diagonal_pos1027.py)

Diez secciones cotejadas con el original, desde x1116 hasta x1161. El valle visible pasa por y310, y317, y320 y y323–324 en x1116/1136/1141/1146. Su cara y su salida no se corrigen con el mismo cambio de brillo: en x1136/y311 la cara original mide 185 frente a 115 en 992, pero en x1146/y326 la salida original mide 120 frente a 153. En x1146, la posición del valle coincide aproximadamente (y323–324); su salida todavía no. Ese punto sirve de anclaje geométrico local, no de anclaje tonal ni de anchura.

**B1 (corrección):** reconstruir en un único perfil diagonal la cara apagada, el valle y la salida demasiado rápida, sin cerrar en x1130. Anclar la posición del valle en x1146 y verificar la salida por separado. Desde x1151 el valle se divide entre varios mínimos: no extender esa corrección a B3. Se suma a A2, A5 y B4 para la próxima tanda, sin ejecutar un dibujo parcial. 992 retenida, máster intacto, archivado 20/100.

## C4 y D4: anclajes interiores, sin trasladar la silueta · 19 dic., 11:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/giro_apoyo_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_giro_apoyo_pos1027.py)

- **C4 (corrección):** el resalte interior coincide en y203 (x1264,5) y y221 (x1255,5). Entre ambos, en y209 está en x1258,5 en el original y x1262,5 en 992; en y215 se pierde el ascenso interior de x1255,5. Rehacer el giro del resalte entre esos anclajes, no el límite contra el fondo. El borde exterior tiene su propio desfase, de signo distinto en y200 y y212; no usarlo como anclaje interior ni trasladarlo en esta corrección.
- **D4 (corrección):** en x1262 y x1270 el original sube hacia el apoyo en y328,5 (aprox. +20). En 992 el primer ascenso está en y330,5 (+4/+11) y domina otro en y341,5/337,5 (+19/+20). Recuperar la transición superior usando una sola sección continua, conservando el contorno inferior de la suela y sin agregar otra arista. Limitar a x1254–1270: desde x1278 se superponen vías distintas, incluido D2.

Se suman a A2, A5, B1 y B4: seis ajustes pendientes, aún sin ejecución. Los picos son lecturas de luz sobre el recorte, no anchuras. 992 retenida, máster intacto, archivado 20/100.

[Plan conjunto A1–D5: diez correcciones medidas, sin ejecutar](TANDA_TRAS_1027.md).
