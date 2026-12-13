# Skills y manuales externos de pintura: qué aprovechar

Revisión de fuentes originales, 2026-12-06. **Consultadas, no instaladas ni ejecutadas.** Los ejemplos de sus autores no prueban que resuelvan una escena nueva. La habilidad local sigue a cargo de la observación, las referencias autorizadas, la comparación y la decisión sobre calidad.

| Fuente | Aporta | Qué no importar |
|---|---|---|
| [paint-watercolour · timbrinded](https://raw.githubusercontent.com/timbrinded/watercolour/main/.claude/skills/paint-watercolour/SKILL.md) ([repositorio](https://github.com/timbrinded/watercolour)) | Es la más útil como guía pictórica: separar aguadas y veladuras, controlar bordes, reservar zonas claras y terminar solo con los acentos necesarios. Consultar [veladuras](https://raw.githubusercontent.com/timbrinded/watercolour/main/.claude/skills/paint-watercolour/references/glazing-and-economy.md) y, para personajes, [rostros y detalle](https://raw.githubusercontent.com/timbrinded/watercolour/main/.claude/skills/paint-watercolour/references/faces-and-detail.md). | Sus concentraciones, tiempos y controles son de su simulador; no copiarlos tal cual a Krita, GIMP o nuestro código. No adoptar «sin deshacer» como norma: conservar la posibilidad de regresar a una capa anterior. |
| [Claude Drawing · cloveric](https://github.com/cloveric/claude-drawing-skill) | Mejor primera candidata para una comparación de ejecución local: grafito, aguada y ejemplos de ilustración por código en Python, NumPy y Pillow; ya usamos esa familia de herramientas. | Sus escenas de ejemplo no prueban nuestro estilo; no cargar todos los estilos ni reemplazar la observación por un preset. Antes de ejecutar, revisar una versión fijada, licencias y dependencias, sin instalar de forma global. |
| [Claude Painting · bosphorify](https://github.com/bosphorify/claude-painting-skill) | Método de miniaturas, valores, capas, revisión y A/B; útil como contraste del ciclo propio. Trae motores de medios secos y óleo. | Su diseño no trabaja desde imágenes de referencia; no sustituye nuestro control del original al lado. El motor y sus dependencias son más de lo necesario para la primera prueba. No copiar éxitos declarados como resultados propios. |
| [Krita · Color Smudge](https://docs.krita.org/en/reference_manual/brushes/brush_engines/color_smudge_engine.html) | Documentación de herramienta, no skill de pintura. Buen puente para contrastar mezcla, bordes y aguada al seguir con Krita. | El comportamiento de un pincel y sus ajustes no prueban calidad ni presión de tableta. |

Ver [las técnicas ya convertidas en recetas de la skill](TECNICAS_PICTORICAS.md).

## English summary

Primary sources reviewed 2026-12-06. **Read, not installed or execution-tested.** Their authors' examples do not demonstrate success on a new local task. This skill retains responsibility for observation, authorized sourcing, comparison and quality decisions.

| Source | Useful contribution | Do not import |
|---|---|---|
| [paint-watercolour · timbrinded](https://raw.githubusercontent.com/timbrinded/watercolour/main/.claude/skills/paint-watercolour/SKILL.md) ([repository](https://github.com/timbrinded/watercolour)) | First choice for separating washes/glazes, controlling edges, reserving paper and ending with selective accents. See [glazing](https://raw.githubusercontent.com/timbrinded/watercolour/main/.claude/skills/paint-watercolour/references/glazing-and-economy.md), [faces and detail](https://raw.githubusercontent.com/timbrinded/watercolour/main/.claude/skills/paint-watercolour/references/faces-and-detail.md). | Simulator concentrations, times and controls are not portable to Krita, GIMP or our code. Do not make “no undo” a rule; keep earlier states recoverable. |
| [Claude Drawing · cloveric](https://github.com/cloveric/claude-drawing-skill) | Closest first candidate for a controlled CPU comparison: graphite, wash and Python/NumPy/Pillow illustration examples. | Examples don't prove our style. Don't load all styles or substitute presets for observation. Before execution, inspect a pinned revision, license and dependencies; avoid global installation. |
| [Claude Painting · bosphorify](https://github.com/bosphorify/claude-painting-skill) | Thumbnail, value, layers, A/B critique and dry/oil media engines. | Not a reference-image workflow, so it cannot replace side-by-side observation. Its engine is unnecessary for a first experiment. Never report external results as ours. |
| [Krita · Color Smudge](https://docs.krita.org/en/reference_manual/brushes/brush_engines/color_smudge_engine.html) | Editor documentation, not a painting skill. Useful for testing blending, edges and wash behavior in Krita. | A brush setting does not establish illustration quality or physical pressure. |

See the [local painting recipes](PAINTING_TECHNIQUES.en.md) to apply one controlled technique after the observation gate.
