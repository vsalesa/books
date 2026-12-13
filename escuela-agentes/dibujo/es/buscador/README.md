# Buscador de evidencia Markdown · Escuela de dibujo

Recuperación local para un agente: SQLite FTS5, párrafos completos con su encabezado, alias auditables, prioridad a rutas pertinentes y **un salto por enlaces Markdown explícitos**. No requiere Obsidian, servicio de grafos, API de pago ni instalar dependencias Python. GitHub guarda la verdad; una base SQLite es una caché reconstruible. Solo se indexan los Markdown versionados de escuela-agentes/dibujo; no el chat, imágenes, credenciales ni otros proyectos.

## Uso

Desde [el directorio que contiene el ejecutable compartido](../../common/herramientas/buscador/), con Python 3 y SQLite FTS5:

```bash
python rag_md.py --db /tmp/escuela.sqlite sync --remote vsalesa/books --ref SHA_COMPLETO
python rag_md.py --db /tmp/escuela.sqlite search 'hilo cosido del canto' --expect-commit SHA_COMPLETO --limit 5 --chars 6000
python rag_md.py --db /tmp/escuela.sqlite decision 'giro y brillo del cuero antes de volver al hilo de la correa A' --profile correa-a --expect-commit SHA_COMPLETO
```

Con un clon se puede usar `sync --clone /ruta/a/books --ref HEAD`. Solo cuenta contenido confirmado en el commit, no archivos editados en el clon; cada documento remoto se verifica por su hash Git. Repetir al cambiar el SHA: solo se incorporan altas/cambios y se eliminan rutas que ya no están. No se debe versionar el fichero SQLite. El JSON devuelve ruta, enlace fijado al commit con rango de líneas, clase (regla, historial o estado), indicio de estado citado, modo de búsqueda o enlace seguido y texto. Una etiqueta detectada en el texto **no** es una calificación ni una aprobación.

## La decisión tiene requisitos, no solo un presupuesto

- El modo **search** limita a seis resultados y 18.000 caracteres como techo total de JSON, con un valor habitual de 6.000. Devuelve párrafos completos con su encabezado y rango de líneas, conservando también las tablas y recetas técnicas como unidades. Si no cabe una unidad necesaria, devuelve el enlace y no inventa un sustituto. `--mode fts` permite comparar texto puro, `--scope` y `--kind` filtran ruta o clase.
- El modo **decision** exige un perfil explícito. Para **correa-a** trae la ficha vigente y control, lista del foco, resumen de las piezas vecinas no intervenidas, regla de material, filas exactas de la rúbrica y enlaces al original y la prueba. Para **transferencia**, trae procedimiento sin pistas, prueba y control de contexto. Si falta una fuente, el SHA no coincide, o el presupuesto no permite incluir una sección necesaria completa, no procede una decisión: recuperar la fuente o pedir un paquete más amplio.
- `requires_visual_review` significa que el índice **no vio** original y prueba. Ábrelos por separado y coteja antes de juzgar. En los casos no visuales, `requires_review` indica que las fuentes están localizadas, no que la respuesta esté aprobada. Ante consultas fuera de este corpus, no inferir hechos de otro ámbito. Para el estado de trabajo manda la lista canónica, no una coincidencia antigua.

## Cascada de decisión

Empieza con FTS5. Abre las fuentes requeridas del mismo idioma con `decision --lang es` o `decision --lang en`; los dos árboles enlazan a las mismas imágenes y scripts. Para una consulta general usa `cascade --require-path RUTA` si sabes qué documento debe aparecer, o `--semantic-fallback` si necesitas contrastar una paráfrasis. QMD es opcional, solo local y secundario: propone documentos, pero no sustituye un requisito obligatorio ni un original no inspeccionado. Un índice QMD a otro commit se rechaza; la salida queda marcada y se conservan las vías directas.

Si el texto no se recupera íntegro o falta evidencia, usa el enlace fijado al commit o `source --expect-commit SHA_COMPLETO --path RUTA` para abrir el Markdown original. Con `--from-line` y `--to-line` puedes ver el entorno de una cita. Que no aparezca en la búsqueda no demuestra que no exista. Para código, un grafo local como el que usamos con Graphify también puede orientar hacia el archivo; igual se verifica leyendo la fuente.

Para preparar QMD si hace falta: exporta el corpus verificado con `qmd-export --clone CLON --expect-commit SHA_COMPLETO --directory CORPUS`, indexa la colección local y calcula sus vectores. Usa `cascade` o `decision` con `--qmd-bin`, `--qmd-db`, `--qmd-model` y `--qmd-commit` para habilitarlo en ese conjunto. Sin índice QMD verificado, sigue con FTS5 y la lectura directa. No envíes el corpus a un servicio remoto.

## Wiki sobre las fuentes, no otra fuente de verdad

El [índice de síntesis](../wiki/INDEX.md) aplica una parte del [LLM Wiki de Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): fuentes originales versionadas y páginas intermedias breves con reglas, evidencia y límites. No se duplican estados vivos ni se copian conversaciones. FTS5 y los enlaces buscan también en esas síntesis; si hace falta una decisión, se recuperan las fuentes obligatorias igualmente. La curación de la wiki no es automática ni se declara validada una síntesis nueva por el mero hecho de indexarla.

## Pruebas y alternativas

`python -m unittest -q test_rag` prueba cambios incrementales, borrado, estado viejo, alcance, evidencia asistida por enlaces, abstención y el techo de salida. `python evaluar.py --db /tmp/escuela.sqlite --ref SHA_COMPLETO` y `python holdout.py --db /tmp/escuela.sqlite --ref SHA_COMPLETO` comparan métodos. Ver [resultados y límites](EVALUACION.md).

- **FTS5 solo:** simple y bueno para identificadores exactos; pierde sinónimos e idioma.
- **FTS5 + secciones, alias y enlaces:** elegido para este corpus. Las relaciones son explícitas, así que se puede auditar por qué llegó una prueba.
- **Obsidian:** interfaz opcional sobre el mismo Markdown. Su CLI depende de la app; la búsqueda de las tandas no.
- **Embeddings multilingües locales:** alternativa razonable si las paráfrasis o ES/EN fallan en pruebas nuevas. Antes de añadirlos medir si mejoran la recuperación sin ocultar el estado vigente ni introducir mantenimiento injustificado. No se instalaron ni se enviaron documentos a uno.
- **Índice web estático o GraphDB aparte:** útiles si se requiere buscar en un sitio público construido o explorar grafos complejos, respectivamente. Aquí el índice de archivos y un salto explícito bastan como primera versión comprobada.

La wiki tiene dos árboles con las mismas rutas internas. Para buscar exclusivamente en uno, usa `search "consulta" --scope escuela-agentes/dibujo/es/wiki/ --lang es-or-shared` o `search "query" --scope escuela-agentes/dibujo/en/wiki/ --lang en`. Los paquetes de decisión siguen leyendo sus fuentes de evidencia obligatorias.

## Graphify para relaciones de código

Usa el [grafo nativo](../../common/herramientas/graphify-out/graph.json) cuando necesites localizar llamadas o dependencias entre scripts. Se generó con [Graphify](https://github.com/Graphify-Labs/graphify) 0.9.129, sin modelo externo, sobre nueve Python verificados del commit `ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c`: las herramientas del buscador y de observación y los dos scripts de reproducción del cuenco. No incluye los ensayos históricos ni la documentación.

Desde la raíz de dibujo: `graphify callers parse --graph common/herramientas/graphify-out/graph.json`. La prueba encontró `draw()` y `draw_checklist()` como llamadores; el propio comando señaló llamadas de nivel superior fuera del grafo. Verifica las relaciones con el código. Para texto y decisiones conserva FTS5 → QMD si hace falta → fuente original; el grafo no se inserta en SQLite.

## Índices descargables

[SQLite FTS5](../../common/indices/escuela.sqlite) · [SQLite semántico QMD](../../common/indices/qmd.sqlite) · [configuración QMD](../../common/indices/cfg/index.yml). Ambos están fijados a los 147 Markdown de `ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c`, no al HEAD de la rama de artefactos. FTS5 funciona solo. QMD 2.9.0 requiere el [GGUF oficial](https://huggingface.co/ggml-org/embeddinggemma-300M-GGUF/resolve/main/embeddinggemma-300M-Q8_0.gguf), que no se versiona.

Desde la raíz de la Escuela de dibujo de esta rama, coloca ese GGUF en la ruta `M` indicada abajo. El adaptador valida su SHA‑256 y el commit antes de aceptar candidatos. Trabaja sobre una copia si vas a sincronizar un índice. Para uso habitual omite `--semantic-fallback`: en este ejemplo se fuerza solo para probar la segunda capa. Si falta contexto, abre la fuente exacta antes de decidir.

```bash
D="$(pwd)/common/indices"
M="$D/cache/qmd/models/hf_ggml-org_embeddinggemma-300M-Q8_0.gguf"
python common/herramientas/buscador/rag_md.py --db "$D/escuela.sqlite" cascade \
  "estado de todo el conjunto" --expect-commit ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c \
  --qmd-bin "$(command -v qmd)" --qmd-db "$D/qmd.sqlite" --qmd-model "$M" \
  --qmd-commit ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c --semantic-fallback
```
