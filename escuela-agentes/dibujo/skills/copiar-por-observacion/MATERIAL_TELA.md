# Pintar tela por fuerzas, masas y bordes / Cloth by forces, masses and edges

Usa esta técnica cuando el paño o la ropa parezcan una máscara geométrica, bandas decorativas o una superficie lisa con ruido encima. La geometría inicial establece apoyos, tamaño y perspectiva; **no la reutilices como contorno, brillo ni patrón final**. Esto es un método para probar, no una garantía de transferencia.

## Fuentes y técnica elegida

- [Steven Michael Hampton, introducción a drapería en Proko](https://www.proko.com/course-lesson/intro-to-drapery): localizar tensión y apoyos antes de clasificar pliegues; elegir los dominantes en vez de contar arrugas. Trasladar el principio a paños sobre superficies sin importar el catálogo entero de formas.
- [*Pommes et oranges*, Musée d’Orsay](https://www.musee-orsay.fr/en/artworks/pommes-et-oranges-1470): referencia visual para comparar una zona de tela sobre el plano, otra que cambia de dirección y otro tramo sin pliegue dominante. No copiar su composición ni deducir causas invisibles con certeza.
- [Pincel a mano alzada de Krita](https://docs.krita.org/en/reference_manual/tools/freehand_brush.html) y [opacidad y flujo](https://docs.krita.org/en/reference_manual/brushes/brush_settings/opacity_and_flow.html): pintar masas en capas de pintura con tamaño, flujo y presión variables cuando la entrada lo permita. Un preset no define el pliegue. Si solo hay script, usa trazos locales de ancho, ápice y salida independientes, no una onda global ni un patrón aplicado a toda la máscara. No afirmar prueba nativa de presión si solo se simuló en un script.

## Prueba de proceso: salir de la geometría

1. **Mapa físico.** En la referencia de conjunto y dos recortes anota qué carga, tira, apoya, comprime o cuelga. Para cada pliegue dominante dibuja en hoja aparte: origen → cresta → valle → dónde muere. Marca lo incierto. Antes de pintar, elige distinto tipo de transición en el plano apoyado, al girar y al caer. Deja una zona tranquila.
2. **Pinceladas de valor sin guías.** Retira la cuadrícula. Bloquea luz, media tinta y sombra como masas irregulares *con causa*. Construye cada valle con una rampa propia y estrecha solo donde se comprime. En vez de pasar un trazo igual de extremo a extremo, agota la pincelada cuando se pierde la tensión. Alterna bordes firmes, suaves y perdidos donde corresponda. Apaga trama, contornos y adornos: el paño debe tener espesor, peso y una relación clara con el soporte sin ellos.
3. **Perfiles y comprobación causal.** Cruza cada pliegue principal con tres secciones (origen, centro, salida). Registra ancho de cresta, ancho de transición, valor más oscuro y distancia desde el punto de apoyo. No uses medidas absolutas de una foto con otra luz. Alinea solo las vistas equivalentes. Si todos los perfiles se repiten en ancho, contraste o recorrido sin causa, **falla**, aunque el patrón sea muy detallado. Si desaparecen al apagar el grano, vuelve a valores. Si sobreviven pero no giran al cambiar de plano, vuelve al mapa de fuerzas.
4. **Materia sobre el volumen.** Añade trama siguiendo la dirección local y compresión del plano, no según coordenadas de pantalla. Sitúa el canto, el dobladillo o la costura siguiendo ese mismo giro y decide dónde se pierden. Revisa primero una cresta y un valle, luego la transición entre ellos, luego el conjunto. Si una corrección local no se lee en conjunto, no la integres solo para subir nota.

## Desglose dentro de Material · 10 puntos, sin añadir peso

| ID | Peso | Variable | Evidencia para aceptarla |
| --- | ---: | --- | --- |
| M1a | 1 | Anclaje, tensión y peso: cada pliegue dominante sale de un contacto, tirón, compresión o caída identificable. | El mapa sin textura permite seguir el pliegue desde su causa hasta que se pierde. |
| M1b | 1 | Rigidez y grosor: el material cambia cuánto puede cerrarse y cómo redondea una cresta. | Comparar un tramo de valle estrecho con uno amplio según la referencia; no repetir la misma sección. |
| M1c | 1 | Organización: pliegues principales, secundarios y zonas tranquilas. | Comparar anchos, separación y longitudes; no aceptar bandas periódicas sin causa en una tela suelta. |
| M2a | 0.5 | Identidad de trama: hilos, fibra o superficie lisa según material. | En macro se reconoce el tipo y no parece grano de otro material. |
| M2b | 0.75 | Orientación y continuidad del tejido. | Seguir un hilo del plano apoyado al que gira; se curva, se pierde o queda ocluido, no atraviesa el relieve recto. |
| M2c | 0.75 | Escorzo y densidad aparente. | La separación se comprime en el plano fugitivo sin que cambie el hilo real; dos recortes comparables. |
| M3a | 0.75 | Cresta y valle: ancho, dirección y velocidad del degradado. | Tomar tres cortes transversales en zonas homólogas; las rampas y el lado oscuro responden al giro real, no a una onda común. |
| M3b | 0.75 | Sombra de solape y oclusión entre capas. | Debe estar justo bajo la capa que tapa; se estrecha en contacto y se abre al separarse, según la luz. |
| M3c | 0.5 | Brillo textil: amplitud, intensidad y fragmentación. | Cresta mate o brillo rasante según fibra. No perfilar de blanco todos los pliegues. |
| M4a | 1 | Canto, dobladillo, grosor y fleco. | El borde se acorta, quiebra o pliega donde gira la tela; no es una máscara independiente de las sombras. |
| M4b | 1 | Desgaste, costura y accidentes localizados. | Solo donde roce, quede expuesto o lo indique la referencia. Nada de arañazos o motas repartidos uniformemente. |
| M5a | 0.5 | Microdetalle selectivo: fibra e hilo donde el motivo lo admite. | Al 100 % el material no se reduce a ruido y no se pierde el foco de la escena. |
| M5b | 0.5 | Lectura del material a tamaño final. | La tela sigue pareciendo tela, no una plancha pintada, con o sin aumentar. |

Usa 0/25/50/75/100 % por fila. Suma las contribuciones de cada letra al padre M1–M5 y de los cinco padres a Material. No cuentes padres e hijas dos veces. Si una fila no aplica, justifícala antes del cotejo y normaliza dentro de su padre; si falta evidencia, marca pendiente y conserva el rango. Para una escena con varios materiales, consigna su ponderación por presencia e importancia antes de pintar; repite el patrón causa, respuesta, evidencia y escala con hojas apropiadas para cada material. Las variables de cresta/valle dentro de M evalúan si **el comportamiento identifica el tejido**; L puntúa la coherencia de la luz y N la construcción general. No copies automáticamente un castigo de un bloque al otro. Un pliegue dominante sin causa o una caída que no responde al apoyo son bloqueantes para la tela, aun cuando la trama sea buena.

## English: apply the same material gate

Replace a shared periodic field with a map of forces: support, pull, compression and gravity. Mark each dominant fold from origin to crest, valley and termination. Hide construction lines and texture; paint locally placed value masses and let transitions taper or disappear as the force changes. Compare three cross-sections per dominant fold and at least one quiet area. Then bend and foreshorten the weave, reflecting the same orientation in the hem and wear. Score the same 13 leaves under M1–M5 without double counting. Keep a failed material-specific prerequisite blocking the result even when a weighted average looks good.
