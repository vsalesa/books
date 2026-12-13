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

## Desglose dentro de Material · 16 puntos, sin añadir peso

Las 13 observaciones y sus pesos se mantienen en la [variante de Material para tela del documento unificado](RUBRICA_CORRESPONDENCIA_VISUAL.md#variante-de-material-para-tela). Esta página describe la técnica; la puntuación y los criterios se mantienen en un solo sitio.

## English: apply the same material gate

See the [canonical cloth Material gate](RUBRICA_CORRESPONDENCIA_VISUAL.md#variante-de-material-para-tela) and [shared scoring instructions](RUBRICA_CORRESPONDENCIA_VISUAL.md#english-applying-the-rubric). Keep cloth construction and lighting causally separate before adding weave.

1. Map supporting surfaces, weight, tension and overlap before touching the weave. Trace each main fold from origin to ridge to valley to fade; mark unproven forces as uncertain.
2. Paint separate light, halftone and shadow masses before any weave. Keep a quiet area. Set each transition width and dark endpoint by the local fold, not one repeated wave. Untextured cloth must already read as heavy, light, stretched or draped as appropriate.
3. Check cross-sections near the origin, center and tail of each dominant fold. Compare transition width, darkest value and apparent direction against an equivalent view. If the geometry survives but weave does not turn with the fold, repair orientation and foreshortening, not contrast. If the fold disappears when texture is hidden, go back to values.
4. Add broken weave and, where present, hem or grouped frayed fibres that catch light and cast short shadows. Check the lit face, valley and edge independently and then at output size. A generic weave stamp on a flat mask fails even if the zoomed texture looks detailed.

## Fibra basta, cordaje y bordes deshilachados / Coarse fibres, cordage and frayed edges

- **Identifica la construcción antes que el nombre.** Contrasta dos hipótesis visuales, p. ej., superficie continua y fibrosa frente a tejido de haces: coteja cara expuesta, giro y canto a resolución nativa; decide qué evidencia distingue ambas (cruces, torsión, filamentos que salen del tejido, poros o grietas). Una superposición no identifica materiales; abre también cada imagen por separado. Sin evidencia suficiente, registra el tipo de construcción como provisional y no inventes la especie de fibra.
- **Orden de pintura:** cara, espesor, giro y apoyo sin trama → haces en la dirección del material, con el cruce observable y el espaciado aparente que impone el escorzo → hebras sueltas en bordes y zonas de roce. Alterna densidad y dirección con causa, no con ruido global. Una hebra levantada puede presentar un claro corto y una microsombra en el plano que la recibe; se pierde al entrar en sombra o bajo otra capa. No blanquear todo el canto. Para una base formada por capas, separar orientación y desgaste de cada estrato sin dibujar bandas paralelas perfectas.
- **Prueba:** con fibras apagadas sigue habiendo peso, giro y apoyo; al encenderlas se distingue el material a tamaño final y el origen de los grupos ampliados. Si hay peine de pelos, puntos sueltos o puntadas idénticas en toda la pieza, falla. Para tejido usa los criterios de tela; para cordaje o estructuras mixtas selecciona las hojas de Material que correspondan, sin duplicarlas.

**EN:** Identify the construction before naming the material. Inspect the bare source, study and optional overlay separately at native scale: compare the exposed face, turn and edge; look for actual crossings, twist and bundles catching at the edge versus pores or cracks. Record uncertain fibre identity without guessing. Model face, thickness, turn and contact first; then place mid-scale bundles that foreshorten with the plane, followed by short edge fibres with a lit side and local shadow. Avoid a uniform fuzz filter or tidy parallel sole bands. With fibre off, it still has weight; with fibre on, the material reads at output size and the fibre groups have visible roots in the crop.
