# Auditoría visual del bodegón de escritorio: candelabro, tintero y libro

**Resultado: no pasa el control de realismo.** La construcción y el apoyo son más convincentes que la respuesta del material. En la muestra diagnóstica, el recorrido de la trama del paño es el fallo individual de mayor prioridad; el candelabro tiene una silueta clara pero el latón no convence. Esta auditoría no cambia el render ni otorga nota final.

- [Render evaluado, revisión congelada](https://raw.githubusercontent.com/vsalesa/books/425d48d976fac45c7d46bc04502f36c422804783/escuela-agentes/dibujo/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg).
- [Recortes auditados, igual conversión a gris](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_RECORTES_AUDITORIA.jpg) · [Control de bloqueo y salida del estudio](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_COTEJO.jpg).
- [Rúbrica v2 congelada](https://github.com/vsalesa/books/blob/a4cb5e30aecebf68de541321c2c948ca93779582/escuela-agentes/dibujo/skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md).
- Referencias observadas para rasgos, no para copiar encuadre: [candelabro de latón del Met](https://www.metmuseum.org/art/collection/search/1293), [tintero de loza vidriada del Met](https://www.metmuseum.org/art/collection/search/4424) y [paño en *Dish of Apples* del Met](https://www.metmuseum.org/art/collection/search/437989). La escena propia tiene ventana alta a la derecha y una vela apagada.

## Calibración piloto, antes de puntuar el bodegón de escritorio

Control separado: tres parejas de versiones reales del bodegón de frutas. Lectura visual del mismo evaluador, sin prueba ciega ni panel humano. Cotejos a escala pareja en la vista y su recorte. Congelé la versión 2 para escritorio antes de asignar sus notas. Los niveles son ordinales (0/25/50/75/100), no porcentajes de similitud de píxeles. En estos recortes las filas no observadas no puntúan; no inferir nota global de frutas.

| Caso | ID y observación | Antes → después | Efecto v1 → v2 sobre los 100 puntos, solo hojas observadas |
| --- | --- | --- | --- |
| [Plato mate: reflejos de fruta](https://raw.githubusercontent.com/vsalesa/books/ae2375e5ad03b86b7d85c341eecaa6c943311843/escuela-agentes/dibujo/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg) | C4a, C4b y C4c: procedencia, localización y tono. En el después distingue el rojizo bajo la manzana y el amarillo bajo el limón; son manchas suaves, no siluetas especulares. En C4e, los reflejos dejan de leerse como una sola masa. No acredité C4d: esta pareja agrega reflejos, pero no retira físicamente una fuente. | a, b y c: 25→75; e: 50→75 | +0,35 → +0,875 |
| [Manzana: corona del pedúnculo](https://raw.githubusercontent.com/vsalesa/books/2f8283965d12a29afe626f30adb85d19ba71215a/escuela-agentes/dibujo/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg) | C1c: el amarillo se extiende hacia fuera y enlaza mejor con el rojo, sin convertir la cavidad en un anillo. La raíz sigue oscura en ambos: no acredité automáticamente otra mejora en L2e. | 50→75 | +0,10 → +0,125 |
| [Limón: tallo detrás del contorno](https://raw.githubusercontent.com/vsalesa/books/e4c570c68ebfd283e59efd4ad3eacafbf9b75100/escuela-agentes/dibujo/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg) | P3c: la piel tapa la raíz con un cruce más limpio. Se distingue al ampliar, con poca diferencia en conjunto. No cambié F5a por la misma corrección: el anclaje es prácticamente el mismo. | 50→75 | +0,15 → +0,125 |

**Decisión de calibración:** mantener v2, no volver a redistribuir con tres controles. Da más señal al cambio cromático del reflejo visible en la imagen completa sin convertir una corrección local de oclusión en un salto de nota global. P3c todavía puede ser crítico si deja una pieza mal unida. No se optimizó la ponderación a partir del caso de escritorio. Estas pruebas calibran el diagnóstico de prioridades, no la reproducibilidad entre evaluadores ni todos los pesos universales.

## Aplicación al bodegón nuevo

Seleccioné comprobaciones observables para los siete grupos. **68 de 72** comprobaciones seleccionadas recibieron puntuación; cuatro quedan pendientes y cinco se consignan como diagnóstico sin doble penalización. En el catálogo completo, solo se evaluaron **36,0 de los 100 puntos nominales**: no extender las notas de esta muestra al resto. Las vistas se juzgan por coincidencia de rasgo, no se superponen imágenes tomadas desde perspectivas distintas. El número es un juicio ordinal ponderado, con una sola lectura. Los decimales vienen de la aritmética; no implican precisión perceptual.

Ponderación de Material dentro de la escena, fijada para esta lectura: 40 % paño (familia T), 60 % resto de materiales. No cambia los 16 puntos del grupo. Cada hoja de Material se visita en una zona representativa; no se está diciendo que todos los materiales de esa subfamilia tengan la misma nota. Grupo de realismo calculado sobre las mismas filas sin sumar puntos a la evaluación general. `NE` = falta prueba; `D` = dependencia o diagnóstico, sin peso efectivo. Puntos ganados = peso efectivo × nivel/100. Intervalo de muestra = puntos ganados a puntos ganados + peso pendiente, dividido por los puntos seleccionados.

| Grupo | Hojas con evidencia | Peso evaluado / seleccionado | Diagnóstico de la muestra |
| --- | ---: | ---: | ---: |
| Forma | 10/10 | 8,00/8,00 | 77,8 % |
| Luz y valores | 13/13 | 8,31/8,31 | 53,7 % |
| Perspectiva y apoyo | 9/9 | 4,80/4,80 | 80,2 % |
| Naturalidad | 8/8 | 3,90/3,90 | 49,4 % |
| Material | 13/14 | 5,60/6,20 | 31,1–40,8 % |
| Color | 8/9 | 3,40/3,90 | 50,0–62,8 % |
| Integración | 7/9 | 2,00/2,60 | 53,8–76,9 % |
| **Conjunto** | **68/72** | **36,01/37,71** | **57,7–62,2 %** |

**Candelabro:** 19/20 comprobaciones seleccionadas de la zona B; **52,4–56,9 %** dentro de ese alcance. No es una nota para todas las hojas del objeto. La base, la bandeja y el fuste conservan su forma; quedan planos de valor demasiado cercanos y un brillo demasiado ancho. La foto del Met muestra cortes de brillo más localizados y readaptados al cambio del metal entre aros y falda; no se copian sus reflejos porque la iluminación es distinta.

### Realismo, por separado

| Eje | Peso en el perfil | Hojas con evidencia | Diagnóstico de la muestra |
| --- | ---: | ---: | ---: |
| R1 | 12 | 6/6 | 46,9 % |
| R2 | 24 | 11/11 | 56,0 % |
| R3 | 17 | 5/5 | 70,5 % |
| R4 | 18 | 3/4 | 18,7–43,8 % |
| R5 | 21 | 10/11 | 28,5–40,3 % |
| R6 | 8 | 6/7 | 73,4–85,9 % |

**Perfil en la muestra: 46,3–54,3 %.** Aun dando el máximo a todo lo pendiente de esta selección, los ejes R4 (reflejos) y R5 (superficie) no llegan al umbral diagnóstico de 80 %. El resultado no depende de convertír a cero una prueba desconocida. El fallo no es globalmente «falta detalle»: el bloque estructura/contacto R6 está bastante más adelantado.

## Qué corregir y cómo verificarlo

| Orden | Corrección e ID dueño | Peso efectivo y déficit actual | Prueba de aceptación prevista |
| ---: | --- | --- | --- |
| 1 | **Paño: construir fuerzas antes que textura.** T-M1a para el origen del pliegue; N2d para ritmo repetido. Sustituir en el estudio la onda global por crestas y valles locales: uno atrapado por el canto, otro que pierde fuerza sobre la mesa y una zona tranquila. El script actual comparte la misma fase sinusoidal entre buena parte de los pliegues; eso explica la repetición que se ve. | T-M1a 0,536 / déficit **0,402**; N2d 0,50 / **0,375**. | Con toda trama apagada, tres perfiles en gris deben mostrar ancla y pérdida distintas, y el borde debe reaccionar al paso por el canto. Revisar recorte, tamaño de salida y libro sin cambios. |
| 2 | **Paño: trama sobre el volumen.** T-M2b, primer déficit individual, pero depende de 1. Dibujar hilos con dirección que gira y se pierde junto al pliegue, no estampar un patrón encima. | T-M2b **0,60** / déficit **0,60**. T-M2c queda pendiente hasta que exista trama que medir. | Seguir un hilo del plano apoyado a la caída y cotejarlo con otros dos en gris y color. Debe acortarse o quedar ocluido donde corresponda sin convertir toda la tela en ruido. |
| 3 | **Candelabro: latón y reflejo del entorno.** M3a–b (acabado) y C4a (procedencia). Mantener silueta y apoyo. Separar claro de ventana corto, media tinta cálida, plano de sombra; ensayar un rebote rojizo del libro a la izquierda y otro más frío de la loza a la derecha solo si la orientación del plano receptor lo permite. | M3a/b **0,48** cada uno / déficit **0,36** cada uno. C4a **0,50** / **0,375**. | Dos renderizados con luz y pátina fijas: mover o apagar de uno en uno los contribuyentes de reflejo; solo la mancha prestada debe cambiar. En gris se distinguen aros y falda; en color los reflejos quedan más difusos que el brillo directo. No se requiere ray tracing. |
| 4 | **Tintero: aristas y esmalte.** N1e para el labio y los vértices demasiado regulares; M4d para el paso localizado de esmalte a cuerpo. Mantener el facetado de fabricación, no redondear toda la pieza. | N1e **0,60** / déficit **0,45**; M4d **0,30** / **0,225**. | Un vértice intacto y otro gastado, con dos tipos de borde. La boca tiene espesor y oclusión diferenciados; los pies y su contacto no empeoran. |
| 5 | **Revisar el entorno en aislamiento.** I2d todavía no verificado. | **0,40**, pendiente, no penalizado. | Render del mismo entorno con protagonistas apagados: profundidad del plano, textura de tabla y cambio de pared se deben sostener sin objetos. |

**Puertas de no regresión:** preservar perspectiva y apoyo de libro y tintero; no pintar más grano para disimular un fallo de volumen; comparar con el mismo encuadre y exposición. La primera iteración debe resolver el origen de los pliegues sin trama. El acabado de latón se puede ensayar luego con la tela fija. No se ejecutó aquí ninguna de estas correcciones.

## Registro por hoja

G: escena completa; V: original de estudio y grises; B: candelabro; T: tintero; E: libro; P: paño; A: apoyos. En todas las filas las notas son del estudio nuevo y no retrospectivas de la fruta. Cinco filas D: N4c y T-M1c remiten a la causa o ritmo del mismo pliegue; T-M2a queda como diagnóstico de la ausencia cuyo dueño es T-M2b; C4b/c son síntomas de la procedencia C4a no demostrada. No se suman sus pesos.

| ID | Zona | Peso nominal | Efectivo | Nivel | Evidencia y motivo |
| --- | --- | ---: | ---: | ---: | --- |
| F1a | V | 1,10 | 1,100 | 75 % | Vela, fuste y pie se distinguen en silueta; la concavidad izquierda del pie del candelabro queda algo larga. |
| F1e | V | 1,10 | 1,100 | 100 % | Los cuatro objetos se separan del fondo oscuro y del plano a escala de entrega. |
| F2c | B | 0,80 | 0,800 | 75 % | El fuste, bandeja y pie ensanchado retienen jerarquía; la bandeja se lee algo fina sobre el fuste. |
| F2e | T | 0,80 | 0,800 | 50 % | Los cinco orificios pequeños del tintero tienen casi el mismo diámetro aparente y poca diferenciación respecto del central. |
| F3a | G | 0,80 | 0,800 | 75 % | El conjunto alto domina, el libro equilibra a la izquierda sin competir en tamaño aparente. |
| F3c | B | 0,80 | 0,800 | 75 % | Anillo, bandeja y pie son de tamaños distintos y plausibles para candelabro; no se exige tamaño del ejemplar del museo. |
| F4a | B | 0,60 | 0,600 | 100 % | Centro de vela alineado con fuste y centro de las dos elipses visibles. |
| F4d | G | 0,60 | 0,600 | 75 % | El libro apoya su masa hacia el frente; su inclinación no parece ingrávida pese a la sombra blanda. |
| F5a | B | 0,70 | 0,700 | 75 % | La vela se inserta en el centro del alojamiento; la raíz queda poco definida en su lado derecho. |
| F5d | T | 0,70 | 0,700 | 75 % | Los pies pequeños del tintero nacen debajo del cuerpo, no en sus caras superiores. |
| L1a | V | 0,88 | 0,880 | 75 % | Luz alta a la derecha reconocible en vela y tintero; base del candelabro poco direccional. |
| L1b | V | 0,88 | 0,880 | 75 % | Vela clara, latón intermedio, mesa y pared oscuras: orden estable en gris. |
| L1f | B | 0,71 | 0,710 | 50 % | Separación de caras entre cuello, bandeja y pie existe; en la base no se lee bien qué plano cambia de dirección. |
| L2b | B | 0,73 | 0,730 | 50 % | Sombra propia extensa en izquierda del fuste; en el pie se disuelve demasiado pronto hacia los lados. |
| L2d | P | 0,67 | 0,670 | 50 % | El gris registra relieve amplio de paño, pero dos surcos casi paralelos no muestran qué hace cambiar de plano a cada cresta. |
| L3a | A | 0,70 | 0,700 | 50 % | Las proyecciones son manchas bajas bastante centradas; se aprecia desplazamiento a la izquierda en el pie, menos en el tintero. |
| L3e | A | 0,55 | 0,550 | 50 % | Hay transición entre sombra más cerrada y penumbra; la pérdida muy blanda aparece casi igual en varios soportes. |
| L4a | P | 0,65 | 0,650 | 50 % | Las rampas del paño empiezan y terminan de forma suave; cuesta localizar dónde la cresta activa se vuelve zona tranquila. |
| L4c | P | 0,65 | 0,650 | 50 % | Los anchos aparentes de gradiente resultan parecidos en las dos crestas principales en lugar de variar por tensión. |
| L4h | P | 0,42 | 0,420 | 25 % | Los perfiles vecinos repiten caída y dirección en vez de perderse de manera distinta al llegar al canto. |
| L5b | B | 0,60 | 0,600 | 50 % | Hay diferencia entre anillos y fuste; centro y hombro de la base tienen valores demasiado próximos. |
| L5d | B | 0,49 | 0,490 | 25 % | El brillo de la base está repartido como una banda difusa; en la referencia los cambios de forma cambian el reflejo. |
| L5f | T | 0,38 | 0,380 | 75 % | No hay halo dominante alrededor de la boca, pero el labio claro parece de grosor muy constante. |
| P1a | G | 0,60 | 0,600 | 75 % | La altura de vista es compatible con los planos superiores; el encuentro mesa y pared resulta demasiado plano. |
| P1c | E | 0,60 | 0,600 | 75 % | La tapa del libro sigue dos direcciones y conserva plano de mesa bajo el bloque. |
| P2a | B | 0,50 | 0,500 | 75 % | Bandeja y base se leen como elipses, no como discos frontales. |
| P2d | T | 0,50 | 0,500 | 75 % | Boca y cinco pozos se abren en el plano superior; la cara interior visible de la boca es escasa. |
| P3a | E | 0,50 | 0,500 | 100 % | La tapa roja oculta el bloque de páginas por arriba y deja un canto claro coherente delante. |
| P3c | P | 0,50 | 0,500 | 100 % | El paño cubre efectivamente la arista frontal sin dejar reaparecer madera a través. |
| P4a | A | 0,60 | 0,600 | 75 % | Libro, candelabro y tintero tienen apoyo visible; el lado derecho de la base se confunde un poco con el borde. |
| P4b | A | 0,60 | 0,600 | 75 % | Pie plano, patitas separadas y base del libro se distinguen como tipos distintos de apoyo. |
| P5a | A | 0,40 | 0,400 | 75 % | No se ve hueco blanco bajo los pies del tintero; en el centro del candelabro el contacto es menos distinguible. |
| N1b | P | 0,60 | 0,600 | 50 % | El pliegue tiene una inflexión al llegar al canto pero las crestas principales describen un ritmo que se repite. |
| N1e | T | 0,60 | 0,600 | 25 % | Los vértices de las caras del tintero transitan por aristas uniformes y se leen como un sólido digital; la loza de referencia muestra redondeos y desgaste local. |
| N2b | V | 0,50 | 0,500 | 75 % | La boca asimétrica de la cera y las tapas gastadas rompen la simetría con una causa visible. |
| N2d | P | 0,50 | 0,500 | 25 % | Incluso al acercarse al canto, los pliegues repiten el mismo ritmo; T-M1c queda como dependencia. |
| N3b | T | 0,40 | 0,400 | 50 % | El motivo azul y algunos labios se suavizan, pero las uniones entre caras son demasiado tajantes e iguales. |
| N4a | B | 0,50 | 0,500 | 75 % | Bandeja y base tienen segunda cara visible; el canto no es solo una línea dibujada. |
| N4c | P | 0,50 | 0,000 | D | No hay un ancla reconocible que sostenga cada pliegue dominante al asomarse al canto. |
| N5a | E | 0,40 | 0,400 | 50 % | Las páginas tienen el espaciado esperado, pero casi no cambia al girar. |
| N5c | T | 0,40 | 0,400 | 50 % | Los motivos azules varían algo, aunque su distribución y la silueta de las caras son muy uniformes. |
| M1a | B | 0,80 | 0,480 | 50 % | La silueta dice candelabro; sin el dorado cuesta distinguir latón de una madera pintada o arcilla. |
| M1c | T | 0,80 | 0,480 | 50 % | Cerámica y pigmento se sugieren; la superficie de los labios y las marcas de esmalte son casi uniformes. |
| M2b | E | 0,80 | 0,480 | 50 % | Las líneas de página siguen el canto; el grano del cuero apenas cambia al pasar al lomo. |
| M2e | B | 0,80 | 0,480 | 25 % | La pátina difusa del pie añade variación pero las zonas claras y oscuras tienen un acabado casi idéntico. |
| M3a | B | 0,80 | 0,480 | 25 % | Se distinguen acentos en aros, pero la base completa lee mate parduzca, no acabado metálico satinado. |
| M3b | B | 0,80 | 0,480 | 25 % | Reflejo demasiado expandido en la falda; en el referente hay bandas diferentes en anchura e intensidad junto al borde. |
| M4a | B | 0,50 | 0,300 | 50 % | Existe pátina, pero el desgaste no se concentra lo bastante en canto, cuello y sectores manipulables. |
| M4d | T | 0,50 | 0,300 | 25 % | Canto y labios casi intactos y uniformes; no aparece la transición puntual entre esmalte y cuerpo del referente. |
| M5b | E | 0,30 | 0,180 | 50 % | El cuero tiene puntuación granular; de cerca no siempre se diferencia de un ruido superficial. |
| T-M1a | P | 1,34 | 0,536 | 25 % | Se ve la caída por el canto pero no dónde nace o recibe tensión cada pliegue dominante. |
| T-M1c | P | 1,33 | 0,000 | D | Las ondulaciones se leen como un ritmo repetido; faltan pliegue dominante y zonas tranquilas. |
| T-M2a | P | 1,00 | 0,000 | D | A escala nativa no se distingue un sistema de hilos; se ve mayormente moteado fino. |
| T-M2b | P | 1,50 | 0,600 | 0 % | No se puede seguir un hilo pasando del plano apoyado al que cae; la textura no identifica ese giro. |
| T-M2c | P | 1,50 | 0,600 | NE | Sin una trama identificable no se puede medir su compresión en escorzo. |
| T-M4a | P | 1,25 | 0,500 | 50 % | Canto blando y caída legible; no hay cambio de espesor ni un dobladillo que ancle la lectura. |
| T-M5b | P | 0,75 | 0,300 | 50 % | El paño se reconoce por la caída a tamaño final, pero su superficie parece una mancha modelada. |
| C1a | B | 0,50 | 0,500 | 75 % | En media tinta el latón retiene ocre, sin depender de un blanco puro. |
| C1b | E | 0,50 | 0,500 | 75 % | En el cuero hay rojos oscuros y claros cálidos localizados; loza con azul claro y fondo frío. |
| C2a | B | 0,40 | 0,400 | 50 % | Dorado oscuro y claro se distinguen, pero una misma dominante parda recorre más de un plano. |
| C3a | T | 0,40 | 0,400 | 75 % | Motivos de cobalto y esmalte pálido tienen diferencias de saturación legibles. |
| C3e | V | 0,40 | 0,400 | 75 % | En gris siguen leyendo bloque, pie y boca; la identidad metálica no se sostiene tan bien. |
| C4a | B | 0,50 | 0,500 | 25 % | Se infiere una ventana alta por la escena; en la base no se identifica de forma creíble el rebote del libro o del tintero. |
| C4b | B | 0,50 | 0,000 | D | La cara izquierda próxima al libro y la derecha próxima a la loza no tienen zonas diferenciables de color prestado. |
| C4c | B | 0,50 | 0,000 | D | La mancha de base es ocre a ambos lados; no hay separación comprobable entre color local y entorno. |
| C4d | B | 0,50 | 0,500 | NE | La versión publicada no incluye render con/sin objetos vecinos u otra evidencia que separe pátina y reflejo. |
| C4e | B | 0,50 | 0,500 | 25 % | El borde y la banda cálida no separan iluminación directa de una contribución difusa del entorno. |
| C5b | G | 0,20 | 0,200 | 75 % | El conjunto cálido-frío separa rojo opaco, latón y cerámica azul sin dominar la pared. |
| I1a | G | 0,40 | 0,400 | 75 % | Vela y candelabro se leen primero; el libro alto en croma compite algo con el tintero. |
| I1c | G | 0,40 | 0,400 | 50 % | Las tramas suaves son casi igual de discretas en entorno y protagonistas; hay poco cambio de nitidez focal. |
| I2a | G | 0,40 | 0,400 | 75 % | Triángulo alto y margen oscuro funcionan; el paño entra como una masa truncada en primer plano. |
| I2d | P | 0,40 | 0,400 | NE | No existe render con protagonistas apagados; no se afirma haber verificado profundidad del entorno por separado. |
| I3c | A | 0,20 | 0,200 | 75 % | Canto y paño respetan plano común; tangencia del tintero y pie cerca del centro dificulta separarlos. |
| I4a | G | 0,20 | 0,200 | 75 % | A escala de imagen exportada se reconocen formas y lectura, pero el acabado de latón y paño pierden diferenciación. |
| I4c | P | 0,20 | 0,200 | 75 % | Recorte nativo permite diagnóstico sin atribuir al detalle artefactos de ampliación. |
| I5a | V | 0,20 | 0,200 | 75 % | Comparativo de bloqueo y salida muestra que se conservó encuadre y mejoró apoyo; no es una comparación de una sola capa. |
| I5d | A | 0,20 | 0,200 | NE | No hay corrida de controles tras una nueva corrección; esta auditoría no cambia el render. |
