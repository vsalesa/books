# Flujo mínimo ejecutable / Portable execution workflow

<a id="es"></a>

## En español

La [revisión autónoma](REVISION_AUTONOMA.md#protocolo-en-español) se ejecuta en cada encargo: inventario por relaciones, registro anterior a pistas y salida con evidencia.

**0 · Verifica capacidades.** Abre una referencia, crea una prueba pequeña con el medio autorizado, expórtala y vuelve a verla. Consulta [Krita/GIMP](EDITORES_Y_PRESION.md) o [dibujo por script, ajustes y diagnóstico](HERRAMIENTAS_Y_CALIDAD.md). Poder generar no equivale a poder corregir una zona del mismo dibujo. Una plataforma de solo texto entrega un análisis, no una pintura. Da a otro agente toda la carpeta a un mismo commit: si su instalador solo descubre SKILL.md, esa entrada enruta a SKILL.en.md cuando se trabaje en inglés. Si no puede seguir enlaces, pásale la carpeta completa. No se presupone ningún editor ni servicio de pago.

**1 · Abre las rutas aplicables antes del primer trazo.**

| Tarea o síntoma | Abre | Qué debe quedar antes de pintar |
|---|---|---|
| Cualquier escena | [Observación](subskills/observacion/SKILL.md), [plan de técnicas](PLAN_TECNICAS.md), [rúbrica](RUBRICA_CORRESPONDENCIA_VISUAL.md), [cobertura](CONTROL_COBERTURA.md) | Encuadre, cámara, luz, anclas e inventario de zonas, incluyendo fondo y apoyos. Una prueba por riesgo crítico. |
| Composición nueva o imagen insuficiente | [Autodescripción por objeto](subskills/observacion/AUTODESCRIPCION.md), [búsqueda y síntesis](REFERENCIAS_WEB.md) | Buscar referencias autorizadas, en conjunto para la forma y en macro para el material si hace falta. Asignar qué resuelve cada una. Si no hay acceso, usar las aportadas y declarar lo incierto. |
| Forma, solapes o geometría artificial | [Boceto y superposición](BOCETO_Y_SUPERPOSICION.md), [reglas por síntoma](REGLAS_TRANSFERIBLES.md) | Contorno relleno, 2+ anclas fijas, apoyo y orden de las piezas. Identificar dónde la irregularidad tiene causa y dónde la forma sí es regular. |
| Luz plana, sombras o gradientes | [Diagnóstico tonal](RUBRICA_CORRESPONDENCIA_VISUAL.md#luz-y-valores--22-puntos), [técnicas pictóricas](TECNICAS_PICTORICAS.md) | Mapa de masas y de contacto. Tres perfiles de la transición difícil: principio/fin, salto de valor, anchura, pendiente y cambio en los flancos. Separar contraste global, extensión, oscuridad y borde de la sombra. |
| Tela, mantel, tapete o ropa | [Método de tela](MATERIAL_TELA.md), [perfil de tela](RUBRICA_CORRESPONDENCIA_VISUAL.md#variante-de-material-para-tela) | Mapa de fuerzas y apoyos; cresta, valle y salida de cada pliegue dominante. Prueba con la trama apagada, aunque la tela sea secundaria. |
| Textura o material dudoso | [Identificar texturas](IDENTIFICAR_TEXTURAS.md) | Cara, giro y canto del original solo. Dos hipótesis que se puedan refutar; estructura y acabado por separado del nombre del material. |
| Fibra basta, cordaje o borde deshilachado | [Trama, haces y flecos](MATERIAL_TELA.md#fibra-basta-cordaje-y-bordes-deshilachados--coarse-fibres-cordage-and-frayed-edges) | Dos hipótesis de material comparadas en cara, giro y canto; identificar la construcción antes de elegir textura. |
| Materiales, color y realismo | [Perfiles por familia](RUBRICA_CORRESPONDENCIA_VISUAL.md#perfiles-por-familia-qué-activar-y-qué-buscar), [realismo](RUBRICA_CORRESPONDENCIA_VISUAL.md#perfil-transversal-de-realismo), [microdetalle y entorno](BUCLE_REVISION_VISUAL.md#microdetalle-verificable-y-referencias-complementarias) | Color local y mezcla, temperatura, acabado, rebote de vecinos, rugosidad y desgaste. Distinguir mancha, relieve y reflejo. Un metal mate puede reflejar colores con bordes difusos. |
| Probar con otro agente | [Prueba de transferencia](PRUEBA_TRANSFERENCIA.md) | Commit, fuentes, herramientas y límites; sin historial ni activos de prácticas antiguas, salvo prueba declarada asistida. |

Antes de pintar, rellena [uso de la skill y análisis de carencias](PLAN_TECNICAS.md#uso-de-la-skill-y-análisis-de-carencias): regla extraída, descartada o pendiente, prueba y primera brecha que impide avanzar. Al final actualiza el estado con evidencia.

**2 · Pinta y corta los bucles que no aportan.**

1. Sigue el [bucle de revisión](BUCLE_REVISION_VISUAL.md). Una ficha por rasgo: **objeto/parte · fuente/recorte y anclas · fallo · causa observada o hipótesis · capa/ajuste · qué se mantiene fijo · ID y peso nominal/efectivo o pendiente · prueba en recorte y a tamaño final · decisión y siguiente acción**.
2. **Encaje → sombras y apoyos → gradientes → material/color → microdetalle → conjunto.** No reabras una forma aprobada para corregir textura. Si parece plástico, separa primero cara, canto, giro y contacto sin grano; añade luego irregularidad media que siga los planos; al final, micrograno, desgaste o acentos. Revisa el plano vecino donde la marca debe seguir o perderse.
3. **Dos ensayos con el mismo fallo: cambia de mecanismo o de zona.** Cambiar solo el porcentaje de ruido o contraste no prueba otra causa. Guarda un control por zona. Ejemplo: en cuero liso, modela primero el canto y la unión; en cerámica, prueba la anchura y el borde del reflejo antes de aumentar la pátina.
4. Si las vistas son homólogas, compara lado a lado y con superposición diagnóstica al 50 %, anclada fuera de la zona corregida, sin deformar la fuente. En una escena nueva compara por rasgo con su fuente, no el encuadre entero. No traslades píxeles. Coteja recorte nativo, objeto entero, escala final y miniatura sin guías. Lo que solo luce en un zoom no aprueba un rasgo que debe verse en la lámina.

**3 · Registra y entrega.** Genera y actualiza la [lista por revisión](CONTROL_COBERTURA.md#lista-de-cada-revisión--checklist-for-each-review); no se cierra el total mientras quede una comprobación aplicable abierta. Rellena [la plantilla](COBERTURA_PLANTILLA.json) y ejecuta [el validador de cobertura](verificar_cobertura.py) si tienes Python; sin él, comprueba los mismos campos a mano. Cobertura no equivale a calidad. Entrega la exportación reabierta, el editable o receta, la comparación y limitaciones. Registra aprendizajes como **síntoma → causa → acción → prueba → límites → evidencia**, y enlázalos desde la ruta que los necesita. Los casos y tableros no van en la skill. Guarda cada prueba bajo el ejemplo en pruebas/elemento/subparte/, añade una serie si crece y separa scripts/, imagenes/ y revision/. Mantén un nombre descriptivo para cada dibujo o script: los nombres no sustituyen la clasificación por carpetas. Una hipótesis no se convierte en regla transferida hasta funcionar en una escena nueva.

<a id="en"></a>

## In English

Run the [unassisted review](REVISION_AUTONOMA.md#english) on every assignment: inventory visible relationships, freeze the initial diagnosis before feedback and return evidence.

**0 · Verify actual capabilities.** Open a reference, make a small sample with an authorized tool, export it and reopen it. See [Krita/GIMP](EDITORS.en.md) or [drawing by script, settings and diagnosis](TOOLS_AND_QUALITY.en.md). Generating a picture is not the same as editing one area of that same picture. A text-only platform delivers an analysis, not a painting. Give another agent the whole folder at one commit: if its installer only discovers SKILL.md, use that entry to route to SKILL.en.md when working in English. If it cannot follow links, provide the entire folder. No particular editor or paid service is assumed.

**1 · Open the routes that apply before the first mark.**

| Task or symptom | Open | What must exist before painting |
|---|---|---|
| Any scene | [Observation](subskills/observacion/SKILL.md#english-meticulous-observation), [technique plan](PLAN_TECNICAS.md#english-template), [rubric](RUBRICA_CORRESPONDENCIA_VISUAL.en.md), [coverage](CONTROL_COBERTURA.md#english-visual-coverage-gate) | Frame, camera, light, anchors and inventory of regions including background and supports. One test per critical risk. |
| New scene or insufficient reference | [Object self-description](subskills/observacion/AUTODESCRIPCION.md#english-object-self-description), [reference search and synthesis](WEB_REFERENCES.en.md) | Find authorized overviews for shape and close-ups for material if needed. Assign one purpose to each source. If search is unavailable, use supplied sources and report uncertainties. |
| Shape, overlaps or artificial geometry | [Sketch and overlay](BOCETO_Y_SUPERPOSICION.md#english-construction-sketch-and-overlay-qa), [rules by symptom](REGLAS_TRANSFERIBLES.md#english) | Filled silhouette, two or more fixed anchors, support and occlusion order. Identify both justified irregularities and genuinely regular forms. |
| Flat lighting, shadows or gradients | [Tonal diagnosis](RUBRICA_CORRESPONDENCIA_VISUAL.en.md#light-and-values--22-points), [painting techniques](PAINTING_TECHNIQUES.en.md) | Value masses and contact map. Three profiles for the difficult transition: start/end, value jump, width, slope and variation across the sides. Separate global contrast from shadow extent, darkness and edge. |
| Fabric, tablecloth, mat or clothing | [Cloth method](MATERIAL_TELA.md#english-apply-the-same-material-gate), [cloth profile](RUBRICA_CORRESPONDENCIA_VISUAL.en.md#material-variant-for-cloth) | Map of forces and supports; ridge, valley and fade of each dominant fold. Test weave off, even when cloth is secondary. |
| Uncertain texture or material | [Texture identification](IDENTIFICAR_TEXTURAS.md#english) | Face, turn and edge of the unblended reference. Two falsifiable hypotheses; report structure and finish independently of the name of the material. |
| Coarse fibers, cordage or frayed edges | [Weave, bundles and frayed edges](MATERIAL_TELA.md#fibra-basta-cordaje-y-bordes-deshilachados--coarse-fibres-cordage-and-frayed-edges) | Compare two material hypotheses in face, turn and edge crops. Identify the construction before choosing texture. |
| Materials, color and realism | [Family profiles](RUBRICA_CORRESPONDENCIA_VISUAL.en.md#13-object-family-profiles), [realism](RUBRICA_CORRESPONDENCIA_VISUAL.en.md#cross-cutting-realism-profile), [fine detail and setting](BUCLE_REVISION_VISUAL.md#verifiable-micro-detail-and-complementary-references) | Local color and mixing, temperature, finish, bounced color from nearby objects, roughness and wear. Distinguish stain, relief and reflection. Matte metal can still give softly edged colored reflections. |
| Test with another agent | [Transfer test](PRUEBA_TRANSFERENCIA.md#english) | Commit, sources, tools and limits; no prior chat or practice assets unless the run is explicitly labeled assisted. |

Before painting, fill in [rule use and gap analysis](PLAN_TECNICAS.md#english-rule-extraction-and-gap-analysis): extracted, rejected or pending rule, test and first blocking gap. At the end update the record with evidence.

**2 · Paint and stop unproductive loops.**

1. Follow the [review loop](BUCLE_REVISION_VISUAL.md#english-summary). One record per feature: **object/part · source/crop and anchors · defect · observed cause or hypothesis · layer/settings · frozen variables · ID and nominal/effective weight or pending · crop and output-size test · decision and next action**.
2. **Fit → shadows and supports → gradients → material/color → microdetail → whole.** Do not reopen an approved form to repair texture. If it looks plastic, separate face, edge, turn and contact without grain first, then add mid-scale irregularity that follows the planes, and finally fine grain, wear or accents. Check the neighboring plane where a mark should continue or fade.
3. **Two tests with the same defect: change mechanism or region.** Changing only the percentage of noise or contrast does not test another cause. Keep one control per region. Example: for flat leather, model the edge and join first; in ceramics, test the reflection's width and edge before adding patina.
4. If the views match, compare side by side and in a diagnostic 50% overlay anchored outside the edited area, without warping the source. In new art compare the trait with its assigned source, not the entire frame. Do not copy pixels. Review native crop, whole object, output size and a thumbnail with guides off. A feature that must read in the final picture does not pass if it is only visible enlarged.

**3 · Record and deliver.** Create and update the [per-review checklist](CONTROL_COBERTURA.md#lista-de-cada-revisión--checklist-for-each-review); keep the total open while any applicable check remains unresolved. Complete the [template](COBERTURA_PLANTILLA.json) and run the [coverage validator](verificar_cobertura.py) if Python is available; otherwise check the same fields manually. Coverage is not quality. Deliver the reopened export, editable or recipe, comparison and limitations. Record learning as **symptom → cause → action → test → limits → evidence** and link it from the route that needs it. Case assets and dashboards do not go into the skill. Store each study under its case at pruebas/element/subpart/, with an extra series folder if it grows. Separate scripts/, imagenes/ and revision/. Use descriptive illustration and script names; filenames do not replace folders. A hypothesis is not a transferred rule until it works on a new scene.
