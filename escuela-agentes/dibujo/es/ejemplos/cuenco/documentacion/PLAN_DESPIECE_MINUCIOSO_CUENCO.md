# Despiece minucioso del original · cuenco, cuerda, manta, piedras, pie y camino

Base de referencia: original RGB 1820×864 frente al montaje sepia reconstruido para el estudio. Las cajas de la [lámina por parejas · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`) localizan las zonas, no son capas para calcar. Solo se observan. Cada rasgo de abajo abre una pasada si aún no pasa la prueba. Si un detalle queda oculto, marcar «no observable» y no inventar una continuación. Las prioridades se basan en la forma y el apoyo, no en qué textura es más fácil de dibujar.

## Objetivo de calidad: 4/4 por detalle aplicable

Conseguir una recreación reconocible y fiel al original **en este estudio**, no una copia píxel a píxel. El **4/4 del [tablero](../TABLERO_DE_PROGRESO.md)** exige concordancia fuerte de forma, escala y posición, lectura de luz y apoyo, y material donde aplique. La mejora debe sostenerse en recorte y a tamaño de salida, sin romper una zona vecina. Un 3/4 permite seguir a la siguiente dependencia si la forma y el apoyo ya pasan; **no cierra el objetivo final de 4/4**. Ni una media, ni más grano, ni la similitud matemática compensan un defecto visible. Si un rasgo no se ve con claridad, registrar «no observable» y por qué, sin asignar 4/4 por inferencia.

### Método para alcanzar el 4/4

1. **Fijar evidencia de partida.** Abrir [el original](../../../../../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png), el [montaje editable](../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_SEPIA.ora) y el [mapa de recortes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`). Registrar el commit de la base y el ID del tablero. Mapear tres anclas por microforma: origen, punto de giro y apoyo/unión con la pieza vecina. Alinear visualmente por esas anclas, no por estiramiento.
2. **Resolver geometría y peso primero.** Por microforma, registrar causa y un criterio observable. Hacer A=base, B=una única modificación. Ensayar sin grano o color nuevo. Si el perfil se arregla pero el contacto empeora, revertir antes de avanzar. Solo tras pasar, modelar valores por caras (separar amplitud tonal de distancia de transición) y después aplicar materia y microdetalle.
3. **Pruebas obligatorias.** (a) recorte original/antes/después al mismo ancho, con el vecino visible; (b) escena completa a igual escala de salida y en miniatura, sin guías; (c) alternar capa o comprobar qué cambió y dónde (si es digital, comparar alfa/posición y caja de diferencia cuando sean invariantes); (d) confirmar que la zona vecina y la luz común no empeoraron. Un mapa de diferencias sólo prueba alcance, no fidelidad ni calidad.
4. **Guardar y decidir.** Cada ensayo escribe `ID · base/commit · hipótesis · criterio de 4/4 · cambio único · recorte comparativo · vista completa · control del vecino · resultado · nota previa/nueva · siguiente decisión`. Enlazar la evidencia en la ficha y en el tablero. Si la mejora sólo aparece ampliada, o si falla algún control, conservar la prueba pero no subir por encima de 2/4. Tras dos fallos del mismo enfoque, cambiar hipótesis o reconstruir la pieza; no acumular correcciones cosméticas.
5. **Actualizar el corte.** Regenerar el [SVG del estado](../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg) desde el tablero después de cada revisión guardada, incluso si la nota no sube y sí cambia la evidencia. La imagen y el tablero se guardan juntos en el mismo commit. Mantener una única ruta para ambos y usar Git para los cortes anteriores. El original editorial no se reemplaza.

### Criterios de máxima nota y evidencias disponibles

| IDs | Qué debe pasar para **4/4** | Evidencia actual (no equivale a aprobación) |
|---|---|---|
| C1a–C4c · cuenco | Elipse, canto y boca mantienen relaciones de ancho e inclinación; el apoyo es corto y discontinuo; la veta se curva por cara y no forma bandas uniformes. Pasar una revisión sin veta y otra con ella; comprobar el borde con la cuerda encima. | [Sombra y apoyo, A/B · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SOMBRA_APOYO_COMPARATIVA.jpg`) · [Veta frente al original · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_Y_CUENCO_MATERIA_SEPIA_COMPARATIVA.jpg`) · [Detalle de disco y canto · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`). |
| R1a–R2b · cuerda | Entrada y cruce del nudo son físicamente legibles; la vuelta desaparece tras el cuello y la trenza gira con el recorrido. Distinguir lo tenso de lo apoyado en el paño sin un contorno añadido. | [Recorrido, nudo y contacto · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CUERDA_Y_PIE_SEPIA_COMPARATIVA.jpg`) · [Plan y veredicto · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/revision/PLAN_CIERRE_CUERDA_Y_PIE.md`). |
| M1a–M3b · manta | Perfil de crestas y caída de cada valle se leen en miniatura antes del tejido. En detalle la trama gira, se comprime y continúa en raíces de flecos, sin estampado; la suela conserva peso. | [Pliegue bajo la cuerda · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegue-bajo-cuerda/imagenes/MANTA_PLIEGUE_BAJO_CUERDA_COMPARATIVA.jpg`) · [Trama y grano · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/trama-y-grano/imagenes/MANTA_PUNTAS_GRANO_COMPARATIVA.jpg`) · [Flecos y apoyo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/flecos/imagenes/MANTA_FLECOS_DETALLE_COMPARATIVA.jpg`). |
| P1a–PG2 · piedras y camino | Las dos piedras conservan formas, caras y apoyos distintos; en el terreno hay escalas de gravilla, agrupaciones y huecos, sin ruido uniforme ni pérdida de foco. | [Piedra posterior por etapas · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-trasera/imagenes/PIEDRA_POSTERIOR_ETAPAS.jpg`) · [Pedregal · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/piedras-y-suelo/gravilla/imagenes/PEDREGAL_COMPARATIVA.jpg`) · [Mapa por zonas · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`). |
| F1–F11 · pie y sandalia | Cinco siluetas y uñas distintas; el dedo gordo retrae su punta y toca la suela sin halo; la unión se oscurece abajo y se pierde hacia el empeine. Tiras, costuras y apoyo se reconocen sin sombra nueva sobre toda la piel. | [Cinco dedos, antes y prueba · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/CINCO_DEDOS_COMPARATIVA.jpg`) · [Reconstrucción del dedo gordo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/f1/imagenes/DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg`) · [Diagnóstico y descarte · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md`). |
| IC/IV · conjunto | Temperatura del sepia comparable en papel y medias tintas; orden de luz, solapes y peso consistente entre todos los objetos. Pasar en montaje completo, no por recortes aislados. | [Comparativa del sepia · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg`) · [Montaje sepia](../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_SEPIA.ora). Reensamblaje final aún pendiente. |

**Primer expediente de control: F1, dedo gordo.** [Original/antes/forma/apoyo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/f1/imagenes/DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg`) y [análisis reproducible · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md`). La prueba eliminó el casquete viejo en parte, pero dejó una franja clara y un contacto poco convincente. El registro de cambios se limitó a x989–1032/y353–401; el alfa no cambió. Eso verifica el alcance, no aprueba la forma. **Dictamen de partida: 1/4.** Para alcanzar 4/4, debe pasar en este orden: contorno sin reborde → unión y dos planos de falange → uña discreta y material → comprobación junto al dedo vecino y en la escena. El pequeño y el segundo quedan congelados durante esa prueba.

## C1–C4 · cuenco de madera

| Hoja del despiece | Lectura del original | Plan para replicarlo |
|---|---|---|
| C1a · disco superior | Elipse baja, más plana al fondo; borde delantero claro e interrumpido, no halo. | F1/F2: fijar ancho, profundidad visible y tres anclas; L2 después, controlar que el filo no rodee todo el disco. |
| C1b · anillos y veta de la cara alta | Dos direcciones: marcas curvadas cortas por el plano y otras más rectas que cruzan el centro. Los anillos no son concéntricos perfectos. | M1 solo cuando se lea el disco; dibujar 3 familias de marcas separadas, variar continuidad y omitir líneas en claros. |
| C1c · pequeñas roturas del borde | Ranuras cortas que cruzan del plano superior al canto; separación y profundidad desiguales. | M2: marcar pocas, elegir dónde una corta la luz; no rodear el disco con rayas paralelas. |
| C2a · canto vertical bajo el disco | Oscuro medio en el frente, asciende hacia la cara alta con una transición estrecha. Vetas más verticales que arriba. | L1/L2: fijar el espesor antes de modelar la sombra. M1: mudar la dirección en el giro, que no parezca una sola superficie plana. |
| C2b · contacto cuerda–madera | Banda estrecha en sombra debajo de la vuelta; se pierde hacia los puntos alejados. | L2: oscurecer solo el contacto y no todo el cuello; probar con y sin cuerda para comprobar oclusión. |
| C3a · hombro izquierdo | Descenso asimétrico; la luz se apaga a media cara, sin corte vertical. | F1: mantener hombro, extremo y punto de apoyo. L1: masa izquierda más oscura, sin tapar la veta con negro. |
| C3b · veta izquierda | Marcas oblicuas finas, algunas se bifurcan y otras se cortan. Cambian al bajar hacia la boca. | M1/M2: curvar por grupos con líneas discontinuas y fibras finas dentro de una veta principal; no dibujar un rayado parejo. |
| C4a · hombro derecho | Claro amplio en el giro alto; a la derecha la cara vuelve a perder luz. | L2: separar el claro de hombro de un brillo puntual; conservar un giro al lateral, no aplastar la cara con el mismo tono. |
| C4b · veta y arañazos del costado derecho | Vetas largas curvas conviven con incisiones finas que las cortan; la parte baja no se nota igualmente lisa. | M1/M2: una familia dominante y desgaste menor cruzado; atenuar en las caras sombrías sin borrarlo. |
| C4c · boca volcada y suelo | La curva inferior acelera en un extremo. Oscuridad corta en puntos de apoyo, tramos perdidos; pequeñas fibras claras cruzan delante. | F1/L2: reconstruir perfil y contacto como pasos distintos. Añadir fibras en último lugar solo en el estudio; no definir toda la boca con una línea negra. |

## R1–R2 · cuerda

| Hoja | Lectura | Plan |
|---|---|---|
| R1a · tramo que baja del cuenco | Se estira al descender y se hace visible en tramos con sombra corta al acercarse a la lana. | F2: separar lo suspendido de lo apoyado; L2: no prolongar la sombra de contacto a la parte en el aire. |
| R1b · lazada en la manta | La curva cambia de radio y sube con el paño; la trenza no gira toda en un solo plano. | F2/M1: seguir la trayectoria antes de orientar sus fibras; comprobar cómo cruza el lomo. |
| R1c · punta suelta | El extremo se abre en fibras finas que no terminan juntas. | M2: pocas fibras levantadas, tendidas y oscuras; el brillo no debe hacer parecer la cuerda blanca. |
| R2a · vuelta bajo el canto | Rodea el frente por debajo; en el lado derecho desaparece detrás del cuello. | F2: superponer frente/cuello/tramo trasero antes de texturizar; si se ve encima del disco, no pasa. |
| R2b · remate de entrada | Cruce pequeño ligado a la tensión del cordel; no se ve con claridad una segunda vuelta completa. | F2: ajustar tamaño y cruce visible, evitar inventar la parte oculta. Oscurecer el hueco, no dibujar un contorno brusco. |

## M1–M3 · paño

| Hoja | Lectura | Plan |
|---|---|---|
| M1a · crestas del fondo | Una punta más alta dentro de una cadena de hombros bajos; no hay una montaña aislada. | F1 primero: recortar el perfil en tres hombros desiguales. L2: claro breve, caída de rango moderado y ancho ajustado por cara. |
| M1b · lomo de la lazada | El lomo reaparece al otro lado de la cuerda; el claro se abre en el codo y el valle cae oblicuo. | F2/L2: reconstruir continuidad y probar ancho de degradado sin tocar la cuerda; la trama espera. |
| M1c · tejido alto | Hilos visibles más alargados en cresta; más juntos y oscuros al caer. | M1/M2: decidir orientación por cara; dibujar cruces y grano de fibra como escalas distintas. |
| M2a · lomo delantero | Plano ancho hacia el cuenco con un valle lateral; las luces no son rayas blancas. | L2: oscurecer el valle de manera continua, sin aplastar la media tinta; proteger la trama baja que ya funciona en el estudio. |
| M2b · raíces de flecos | Hebras salen del borde tejido y algunas pasan por delante de otras al salir. | F2/M1: enlazar varios cruces del paño con una misma raíz, sin pegarlos al final. |
| M2c · hebras y sombras | Mechones largos, ladeados, con claros interrumpidos y puntas abiertas; sombra más densa junto al nacimiento. | M2/L2: dibujar grupos visibles a dos tamaños y sombras discontinuas. Si parece peine o plástico, reducir uniformidad, no detalle. |
| M3a · bajo la suela | Tela comprimida justo en el apoyo; el relieve vuelve al alejarse. | F2/L2: fijar hundimiento con pie congelado y sombra corta aparte. |
| M3b · borde derecho | El borde sube, se dobla y se pierde junto a la piedra; no es una cinta recta. | F1/L2: perfilar levantamiento y su sombra sobre suelo. M1: hilos agrupados que siguen el giro. |

## P1–P2 y G · piedras y suelo

| Hoja | Lectura | Plan |
|---|---|---|
| P1a · piedra trasera | Forma inclinada con parte baja aplastada y dorso redondeado desigual. | F1/F2: hombro, apoyo y ancho máximo; sin convertirla en óvalo simétrico. |
| P1b · caras de la piedra trasera | Claro amplio en el dorso y lateral más oscuro con textura rota. | L2: separar planos y contacto antes de marcas. M2: grano en grupos, no comas regulares. |
| P2a · piedra delantera | Perfil bajo, abombado, no puntiagudo; el cambio de luz describe sus caras. | F1/L2: marcar el giro con varios claros conectados y difusos, no con líneas blancas. |
| P2b · grano y apoyo | Mezcla de poros, manchas pequeñas y caras mates. La sombra toca debajo y se disuelve en el paño. | M2/L2: comprobar por separado textura mineral y sombra. Evitar el grano difuminado idéntico en todas las caras. |
| G1 · gravilla mediana | Grupos con tamaños y siluetas diferentes, huecos entre ellos; no todos redondos. | F1: ubicar masa y huecos antes de granos menores. Al reducir, la grava no compite con el cuenco. |
| G2 · polvo, contacto y transición | Granos más finos y claros hacia el fondo; bajo cada piedra hay apoyo, no una sombra uniforme para todo el suelo. | L2/M2: marcar contactos pequeños y después suavizar con distancia. Conservar blanco cálido del papel. |

## F1–F2 · pie y sandalia

| Hoja | Lectura | Plan |
|---|---|---|
| F1a–e · cinco dedos | Cada uno tiene largo, eje, apoyo, unión, uña y marcas propios. | Usar [las cinco fichas individuales · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_CINCO_DEDOS.md`), no repetir una silueta. No oscurecer el empeine para modelar estas uniones. |
| F1f · empeine | Piel de textura fina; los cambios de forma son suaves, sin trazos que parezcan pelo. | L1/M2: atenuar marcas largas conservando poro fino, sin añadir sombra amplia. |
| F1g · tira ancha y cruce | La tira se arquea, cambia de ancho y se mezcla con una segunda banda. Bordes y costuras con desgaste desigual. | F1/F2: ajustar el arco y orden del cruce antes de añadir cuero. M2: alternar costura visible y perdida. |
| F1h · canto de la suela | Dos planos legibles, costuras cortas y perforaciones; volumen mayor hacia la parte que toca el suelo. | F2/L2: separar cara superior, canto y contacto con el paño; costuras al final. |
| F2a · talón y hueco | El talón gira bajo la banda, con una junta oscura localizada. | F1/L2: diferenciar la curva del talón de la forma de la correa. |
| F2b · lazada del tobillo | Nudo pequeño, dos extremos visibles; uno cae más corto y se superpone al cuero. | F2: mapa de delante/detrás, tensiones y anclaje; no dibujar dos curvas idénticas. |
| F2c · tobillo y alto de pierna | La luz se pierde hacia el borde cortado; no se ve un tramo completo por encima. | L2/E1: mantener la salida del encuadre, no inferir musculatura ni alargar la pierna. |

## Orden de réplica y criterio de salida

1. **Forma y apoyos:** disco, boca y apoyo del cuenco; cuello con cuerda; dedos y suela; forma base de paño y piedras. Una prueba por hoja y congelar objetos vecinos. Pasar en miniatura.
2. **Luz y oclusión:** sombras de la madera en el cuello y la boca, cuerda que entra y sale, valles y apoyos de paño y piedras, sombras de los dedos. Validar a igual ancho y evitar confundir oscuridad global con contraste. Conservar el sepia medido.
3. **Dirección y material:** veta por caras; torsión de cuerda; trama por pliegue; cuero, piel y mineral. Solo entonces grano fino y marcas del borde.
4. **Integración:** después de cada hoja comprobar contacto con la vecina; al completar un grupo, revisar su figura sin ampliación; al terminar todos los grupos, revisar la escena entera. No integrar una pasada si el defecto reaparece o deja un borde artificial.

**Registro por hoja:** referencia/recorte → observación → diferencia → hipótesis → ajuste único → antes/después → vecino → adoptar, revertir o pendiente. Este plan no declara que los detalles se hayan pintado ni aprobados. Se pintaron solo los cinco microensayos de dedos; la réplica restante sigue pendiente.

[Tablero permanente de progreso](../TABLERO_DE_PROGRESO.md). Después de la siguiente prueba, actualizar la fila cotejada, su evidencia y foco; no subir la nota sin superar su criterio visual.

**Avisos de avance:** enviar solo un aviso breve con enlace al tablero cuando una mejora visual verificada, un criterio cerrado o una subida de nota queden guardados en GitHub. No enviar imágenes ni adelantos al chat. Las pruebas descartadas o las revisiones sin avance se anotan en el ejemplo, sin aviso.

### Rotar sin perder el hilo

Si dos enfoques causales de una zona no pasan, anotar el fallo, la evidencia y qué queda pendiente, y pasar a una zona que no dependa de esa corrección. Reabrir la anterior cuando haya una hipótesis distinta; no esperar confirmación para ensayar los frentes independientes. No convertir una prueba descartada en una subida de nota. El tablero conserva el próximo foco y la última comparativa de dibujo junto al SVG de métricas. Cambiar solo el enlace visible al último ensayo; Git y las fichas conservan las pruebas anteriores.
