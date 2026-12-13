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

Run the [unassisted review](REVISION_AUTONOMA.md#english) in each task: inventory relationships, freeze the initial diagnosis before feedback, and return evidence.

**0 · Verify actual capabilities.** Open a visual source, make and export an authorized sample, and inspect the file. See [Krita/GIMP controls](EDITORS.en.md) or [tool selection, parameter diagnosis and delivery](HERRAMIENTAS_Y_CALIDAD.md). Distinguish generation, local editing, export and physical pressure. Text alone is not a painting. Give a clean session the full folder at one commit. If its loader recognizes only SKILL.md, use that entry to route to SKILL.en.md. Do not assume it can follow missing links or install a specific editor.

**1 · Open the routes that apply before painting.**

| Case | Required reading | Observable output |
|---|---|---|
| Every scene | [Observation](subskills/observacion/SKILL.md#english-meticulous-observation), [technique plan](PLAN_TECNICAS.md#english-template), [current rubric](RUBRICA_CORRESPONDENCIA_VISUAL.md#english-applying-the-rubric), [coverage](CONTROL_COBERTURA.md) | Frame, view, light, anchors, visible-zone inventory including surroundings/support, critical risks and tests. |
| New scene / insufficient references | [Object self-description](subskills/observacion/AUTODESCRIPCION.md#english-object-self-description), [reference search and synthesis](WEB_REFERENCES.en.md) | Assign each source a role; find form and material views if accessible. Mark blocking unknowns rather than guessing. |
| Overgeometric shape, floating or pasted-on join | [Sketch and overlay](BOCETO_Y_SUPERPOSICION.md#english-construction-sketch-and-overlay-qa), [transferable corrections](REGLAS_TRANSFERIBLES.md#english) | Filled silhouette, two fixed anchors, support and occlusion order. Preserve justified geometry and introduce only purposeful variation. |
| Weak light or volume | [Value and gradient checks](RUBRICA_CORRESPONDENCIA_VISUAL.md#luz-y-valores--22-puntos), [painting techniques](PAINTING_TECHNIQUES.en.md) | Value and contact map; three gradient cross-sections with endpoints, value jump, transition width, slope and variation across the form. Separate form, contact and cast shadows. |
| Cloth, table linen or clothing | [Cloth method](MATERIAL_TELA.md#english-apply-the-same-material-gate), [cloth rubric](RUBRICA_CORRESPONDENCIA_VISUAL.md#variante-de-material-para-tela) | Support, pull, main folds, ridges and valleys. Turn off weave; folds must still read. |
| Uncertain material or texture | [Identify textures](IDENTIFICAR_TEXTURAS.md#english) | Face, turn and edge; two competing hypotheses. Report structure and finish separately from exact identity. |
| Coarse fibres, cordage or frayed edges | [Weave, bundles and frayed edges](MATERIAL_TELA.md#fibra-basta-cordaje-y-bordes-deshilachados--coarse-fibres-cordage-and-frayed-edges) | Test two material hypotheses in face, turn and edge crops. Identify construction before choosing texture. |
| Mixed materials / colour / realism | [Object-family profiles](RUBRICA_CORRESPONDENCIA_VISUAL.md#perfiles-por-familia-qué-activar-y-qué-buscar), [realism checks](RUBRICA_CORRESPONDENCIA_VISUAL.md#perfil-transversal-de-realismo), [surface and setting checks](BUCLE_REVISION_VISUAL.md#verifiable-micro-detail-and-complementary-references) | Local colour, mixed hues, thermal shift, finish, reflected neighbour colour, surface texture and justified wear. Distinguish soft reflections from patina. Avoid blanket blur or geometry-plus-noise. |
| Fresh-session handoff | [Transfer prompt and test](PRUEBA_TRANSFERENCIA.md#english) | Pin the package and log agent, tool, references, any external help and missing capabilities. |

Before painting, complete [rule extraction and gap analysis](PLAN_TECNICAS.md#english-rule-extraction-and-gap-analysis). Name the rules used and not used, why, and the first missing dependency. Update their status with evidence at delivery.

**2 · Paint by causal stages and verify.** Record **object/part · source/crop and anchors · flaw/cause · uncertainty · layer/action/settings · frozen variables · owning criterion and weight · crop + output-size gate · evidence · decision/next**. Use the [review loop](BUCLE_REVISION_VISUAL.md#english-summary). Work from **silhouette/placement → shadows/contact → gradient profiles → material/colour → fine detail → whole scene**. If the approved shape is not the problem, freeze it. On a plastic-looking surface, separate face, edge, turn and contact; then paint mid-scale structure before microtexture. Compare both sides of a turn.

After **two trials with the same unresolved symptom**, change mechanism or switch zone. Keep one control per zone; more of the same parameter is not a new hypothesis. Use side-by-side and an optional aligned 50% overlay anchored outside the changed area; never stretch non-matching views or introduce reference pixels in the art. Compare the assigned trait in new art, not the whole layout. Check native crop, whole object, output size and unmarked thumbnail.

**3 · Record and deliver.** Create and update the [per-review checklist](CONTROL_COBERTURA.md#lista-de-cada-revisión--checklist-for-each-review). Leave the total open while any applicable check remains unresolved. Fill the [coverage template](COBERTURA_PLANTILLA.json); run the [coverage validator](verificar_cobertura.py) if Python is available. Inspect the art separately. Preserve editable/recipe, reopen export, record gaps, and share only authorized references. Store each study under its case at pruebas/element/subpart/, with an extra series folder if it grows. Separate scripts/, imagenes/ and revision/. Use descriptive illustration and script names; filenames do not replace folders. Connect general rules to their reading route with symptom, cause, action, acceptance test, limits and evidence. Do not call a local experiment transferable until it passes a new scene.
