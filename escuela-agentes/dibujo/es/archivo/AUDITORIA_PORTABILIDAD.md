# Auditoría de portabilidad de la skill de dibujo · 13 de diciembre de 2026

[Contraste de aprendizajes del chat con las guías del repositorio](#aprendizajes-de-dibujo-del-chat-al-repositorio).

**Base auditada:** commit 476e484b642a7ff64254e64d271b7dfbdb2c8d81, 25 archivos originales del paquete. **Disparador:** Víctor comunicó un resultado insuficiente en un bodegón con Muse y rutas que el agente no llegó a usar. No se recibió la traza de Muse; este informe distingue hallazgos del repositorio de causas todavía no comprobadas en esa plataforma.

| Antes | Cambio y verificación |
|---|---|
| Los archivos locales existían, pero varias rutas decisivas quedaban implícitas, enterradas o a un idioma de distancia. No es lo mismo un enlace válido que una instrucción que lo activa. | Ambas entradas llevan en el primer bloque al [flujo ejecutable](../skills/copiar-por-observacion/PORTABLE_WORKFLOW.md): capacidad → observación → ruta según síntoma/material → corrección → evidencia. Se comprobaron destinos y anclas de enlaces locales del paquete. |
| Tela alcanzable desde la técnica pictórica en español; en inglés, su sección daba esencialmente un resumen y remitía a la rúbrica. | Ruta directa desde ambas entradas y procedimiento en inglés para fuerzas, pliegues, perfiles y trama deformada por el volumen. |
| La autodescripción enumeraba rasgos de material sin exigir una alternativa que refutara la primera etiqueta. Una suposición errónea podía sobrevivir a muchos cotejos. | [Identificación de texturas](../skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md) enlazada desde composición nueva y revisión. Cara, giro y canto por separado, dos explicaciones refutables y distinción entre lo observado, el acabado y la identidad probable. La técnica de fibra basta queda en la sección de telas; los diagnósticos particulares no pasan a la skill. |
| Las dos entradas mezclaban guías técnicas y ejecución; no era obvio qué debía hacer un agente incapaz de editar o de seguir enlaces. | Arranque con prueba real de herramienta, paquete completo fijado a un commit y salida declarada según capacidades. La transferencia incorpora un prompt inglés equivalente y distingue falta de ruta, de herramienta, de criterio o fallo al aplicarlo. No se añadieron comandos no probados ni se da por demostrado soporte de presión. |
| La plantilla y el validador eran poco visibles desde el proceso. Un conjunto compuesto solo de espacios pasaba el control documental. | Ruta a plantilla y validador. Pruebas: una ficha válida pasa; conjunto en blanco, zona de soporte sin fila y evidencia vacía se rechazan. La revisión de imagen sigue siendo aparte. |
| Cambiar intensidad de una técnica fallida podía producir muchas iteraciones casi iguales. | Cortar tras dos pruebas comparables con el mismo defecto, cambiar de causa/mecanismo o de zona y guardar un control. La regla no confunde recortes, versiones o gradientes equivalentes con evidencia independiente. |

| Leer o mencionar una página se podía confundir con haber aplicado conocimiento de ella. También se mezclaban las aportaciones del usuario, de referencias externas y de la propia skill. | El [plan de técnicas](../skills/copiar-por-observacion/PLAN_TECNICAS.md#uso-de-la-skill-y-análisis-de-carencias) registra qué regla cambió la decisión, qué se descartó y por qué, evidencia y la primera carencia: ruta, conocimiento/evidencia, herramienta o ejecución. Enlazado antes del primer trazo en los dos idiomas. |

**Validación de esta revisión:** rutas ES/EN de entrada, enlaces/anclas locales del paquete y casos positivos y negativos de cobertura. Rúbrica intacta: 185 IDs principales únicos, 100 puntos. No se revisó el funcionamiento de plataformas externas ni se atribuye a Muse una causa no observada.

**La prueba que falta:** repetir el mismo encargo y las mismas referencias en una sesión nueva de Muse, si permite inspeccionar y producir arte, sin conversación previa ni ejemplos antiguos. Darle el paquete completo; antes del primer trazo debe mostrar qué rutas abrió para 1) objetos, 2) paño y entorno, 3) luces y sombras, y 4) textura/material. Comparar después las imágenes a ciegas y revisar solo entonces la ficha del agente. Si no puede abrir rutas o inspeccionar el resultado, registrar la limitación; no llamar a eso un pase artístico ni una transferencia demostrada.

## Segunda pasada: detección autónoma

El control anterior verificaba la existencia de una fila por región, pero una fila podía agrupar una superficie, dos cantos, dos costuras y reflejos aunque no se hubiera comprobado cada relación por separado. Se añadió [revisión autónoma](../skills/copiar-por-observacion/REVISION_AUTONOMA.md): diagnóstico fechado antes del feedback, inventario de relaciones, evaluación separada de forma, luz y materia, y examen en una escena nueva con lista de fallos reservada. Se distingue calidad visual de autonomía y de capacidad técnica. La comprobación opcional del registro no determina si la detección ocurrió realmente ni si el agente pinta bien; no se ha ejecutado todavía el examen visual externo.

## Paridad de idiomas

Se contrastaron las rutas de español e inglés de la skill. Se ampliaron en inglés las fichas que antes solo tenían un resumen, incluido el recorrido de observación, las etapas de revisión, las técnicas pictóricas, las herramientas, la validación y la transferencia. La entrada española incorpora los controles útiles que estaban solo en inglés. Ambas conservan acceso al flujo operativo y a la lista obligatoria por revisión.

La [rúbrica en inglés](../../en/skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md) mantiene los 185 criterios y los 100 puntos base, las variantes de tela y cerámica, las fórmulas, los umbrales y los ejemplos. El [control de pesos e IDs](../../common/herramientas/observacion/verificar_paridad_rubrica.py) comprueba sincronía mecánica, no calidad de traducción ni éxito artístico. Cada cambio posterior de una regla debe actualizar las dos ediciones en el mismo commit.

## Paridad de idiomas y control de duplicados

### Revisión inicial

Inventario del commit [`bdffab0b`](https://github.com/vsalesa/books/tree/bdffab0bc580aed62ab3897a292746198bfea781/escuela-agentes/dibujo). Los nombres no prueban paridad de contenido. En la skill actual hay **22 documentos de origen y siete equivalentes EN en ficheros separados**. En los otros quince puede haber texto inglés dentro del mismo archivo, desde secciones paralelas hasta resúmenes; no se contabilizan como traducción completa.

| Documento de origen | Edición inglesa al inicio |
|---|---|
| [`BOCETO_Y_SUPERPOSICION.md`](../skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md) | Sin fichero EN independiente; revisar y completar |
| [`BUCLE_REVISION_VISUAL.md`](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | Sin fichero EN independiente; revisar y completar |
| [`CONTROL_COBERTURA.md`](../skills/copiar-por-observacion/CONTROL_COBERTURA.md) | Sin fichero EN independiente; revisar y completar |
| [`EDITORES_Y_PRESION.md`](../skills/copiar-por-observacion/EDITORES_Y_PRESION.md) | [Existe (edición en inglés)](../../en/skills/copiar-por-observacion/EDITORES_Y_PRESION.md); revisar contenido |
| [`GESTION_CONTEXTO.md`](../skills/copiar-por-observacion/GESTION_CONTEXTO.md) | Sin fichero EN independiente; revisar y completar |
| [`HERRAMIENTAS_Y_CALIDAD.md`](../skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md) | [Existe (edición en inglés)](../../en/skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md); revisar contenido |
| [`IDENTIFICAR_TEXTURAS.md`](../skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md) | Sin fichero EN independiente; revisar y completar |
| [`MANUAL.md`](../skills/copiar-por-observacion/MANUAL.md) | [Existe (edición en inglés)](../../en/skills/copiar-por-observacion/MANUAL.md); revisar contenido |
| [`MATERIAL_TELA.md`](../skills/copiar-por-observacion/MATERIAL_TELA.md) | Sin fichero EN independiente; revisar y completar |
| [`PLAN_TECNICAS.md`](../skills/copiar-por-observacion/PLAN_TECNICAS.md) | Sin fichero EN independiente; revisar y completar |
| [`PORTABLE_WORKFLOW.md`](../skills/copiar-por-observacion/PORTABLE_WORKFLOW.md) | Sin fichero EN independiente; revisar y completar |
| [`PRUEBA_TRANSFERENCIA.md`](../skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md) | Sin fichero EN independiente; revisar y completar |
| [`REFERENCIAS_WEB.md`](../skills/copiar-por-observacion/REFERENCIAS_WEB.md) | [Existe (edición en inglés)](../../en/skills/copiar-por-observacion/REFERENCIAS_WEB.md); revisar contenido |
| [`REGLAS_TRANSFERIBLES.md`](../skills/copiar-por-observacion/REGLAS_TRANSFERIBLES.md) | Sin fichero EN independiente; revisar y completar |
| [`REVISION_AUTONOMA.md`](../skills/copiar-por-observacion/REVISION_AUTONOMA.md) | Sin fichero EN independiente; revisar y completar |
| [`RUBRICA_CORRESPONDENCIA_VISUAL.md`](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md) | [Existe (edición en inglés)](../../en/skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md); revisar contenido |
| [`RUBRICA_LUCES_SOMBRAS_GRADIENTES.md`](../skills/copiar-por-observacion/RUBRICA_LUCES_SOMBRAS_GRADIENTES.md) | Sin fichero EN independiente; revisar y completar |
| [`SKILL.md`](../skills/copiar-por-observacion/SKILL.md) | [Existe (edición en inglés)](../../en/skills/copiar-por-observacion/SKILL.md); revisar contenido |
| [`SKILLS_PINTURA_EXTERNAS.md`](../skills/copiar-por-observacion/SKILLS_PINTURA_EXTERNAS.md) | Sin fichero EN independiente; revisar y completar |
| [`TECNICAS_PICTORICAS.md`](../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md) | [Existe (edición en inglés)](../../en/skills/copiar-por-observacion/TECNICAS_PICTORICAS.md); revisar contenido |
| [`subskills/observacion/AUTODESCRIPCION.md`](../skills/copiar-por-observacion/subskills/observacion/AUTODESCRIPCION.md) | Sin fichero EN independiente; revisar y completar |
| [`subskills/observacion/SKILL.md`](../skills/copiar-por-observacion/subskills/observacion/SKILL.md) | Sin fichero EN independiente; revisar y completar |

### Estructura y verificación

- [Wiki ES](../wiki/INDEX.md) y [wiki EN (edición en inglés)](../../en/wiki/INDEX.md): mismas tres rutas, una edición íntegra por idioma. Los enlaces antiguos de navegación abren un selector.
- La skill va en `es/skills/copiar-por-observacion/` y `en/skills/copiar-por-observacion/`, con las mismas rutas internas, incluidas las subskills. Las guías se leen en la ruta del idioma elegido. Las rutas anteriores son accesos de compatibilidad; el buscador resuelve las fuentes equivalentes en los árboles nuevos.
- Mantener una sola copia de scripts ejecutables e imágenes. La documentación y las referencias de uso deben existir en ambos idiomas; los expedientes de evidencia son fuentes enlazadas, no copias que puedan divergir.
- Para cada pareja: verificar títulos y secciones, reglas, excepciones, ejemplos, referencias, comandos, métricas/IDs/ponderaciones, pruebas y límites. No basta con igualar la longitud, contar párrafos o tener archivos con el mismo nombre.
- Cambiar las dos traducciones en el mismo commit. Comprobar enlaces/anclas en ambos árboles y que la recuperación en cada idioma trae lo necesario para tomar la misma decisión. Donde una página enlaza a evidencia histórica en el otro idioma, indicarlo.

### Resultado de la migración

- **22 parejas en la skill**, incluidas las dos páginas de Observación.
- **3 parejas en la wiki** y **5 parejas en las guías de entrada, organización y buscador**.
- Cada edición conserva su propia navegación. Las direcciones antiguas de las guías apuntan al texto del idioma correspondiente; no son una tercera versión. Los scripts de cobertura, presión y paridad siguen siendo compartidos.
- La validación recorrió la estructura y los enlaces de ambos idiomas, comprobó los 185 IDs/pesos base y los dos perfiles de 13 criterios, y probó que el buscador resuelve una ruta nueva sin indexar la copia antigua. No equivale a certificar ejecución de Krita/GIMP ni aprendizaje autónomo.
- Este alcance cubre el **conocimiento reutilizable**. El historial de cada ejercicio, los tableros y las pruebas originales siguen enlazados en su carpeta, sin duplicar puntuaciones ni estado vigente.


Consolidar el contenido reutilizable en la guía canónica de cada tema antes de crear otra. Las auditorías registran evidencia, alcance y decisiones; no son una segunda guía. Los apuntes de una tanda se incorporan a la ficha o tablero existente y el historial de variantes queda en Git.

**Consolidación temática:** el detalle de revisión por capa, elemento y composición vive en el bucle; la entrada de la skill activa ese paso, no vuelve a copiar el procedimiento. La comprobación y el comando de cobertura tienen un único punto en la guía de cobertura. Rúbrica, técnica, estado de caso y síntesis wiki mantienen funciones distintas; un enlace antiguo no constituye una segunda regla vigente.

## Aprendizajes de dibujo: del chat al repositorio

**Corte: 13 de diciembre de 2026. Alcance: Escuela de dibujo, ejercicios de cuenco y bodegones.** Se contrastaron los criterios que han guiado las pruebas con las guías y ejemplos que otro agente puede abrir en GitHub. Esto no es un examen artístico, ni una revisión de conversaciones ajenas a la escuela. La [auditoría de portabilidad](#auditoría-de-portabilidad-de-la-skill-de-dibujo--13-de-diciembre-de-2026) revisa rutas e idiomas; esta matriz comprueba si el aprendizaje está escrito, si se quedó solo en un caso o si todavía requiere prueba.

| Aprendizaje | Localización en GitHub | Veredicto |
| --- | --- | --- |
| Análisis antes del primer trazo, autodescripción, búsqueda de la vista que falta | [Observación de objetos](../skills/copiar-por-observacion/subskills/observacion/AUTODESCRIPCION.md), [referencias](../skills/copiar-por-observacion/REFERENCIAS_WEB.md) | **Volcado.** Diferencia entre observado, inferido, incierto y oculto. |
| Trocear por zonas y microformas; volver al conjunto; cuadrícula según vista | [Despiece y bucle](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md), [entrada](../skills/copiar-por-observacion/SKILL.md) | **Volcado.** No se trata un recorte aprobado como aprobación de la escena. |
| Superponer al 50 % después de dibujar; anclas, escala uniforme, imagen sola | [Boceto y superposición](../skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md) | **Volcado.** La opacidad concreta es un control de diagnóstico, no un calco. |
| Iterar encaje, sombras y después gradientes; cambiar de mecanismo si no mejora | [Flujo ejecutable](../skills/copiar-por-observacion/PORTABLE_WORKFLOW.md) | **Volcado.** Cambiar ruido o intensidad sobre la misma base no es una hipótesis nueva. |
| Dedo a dedo: largo y grosor proyectados, uñas, falanges, curvatura y sombra lateral | [Manual](../skills/copiar-por-observacion/MANUAL.md), [boceto](../skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md) | **Volcado.** Conservar por separado geometría y efecto de luces que ensanchan visualmente. |
| Si la geometría parece un símbolo, separar causas y conservar curvas amplias con variación justificada | [Reglas por síntoma](../skills/copiar-por-observacion/REGLAS_TRANSFERIBLES.md) | **Volcado.** Variar por peso, crecimiento, desgaste y compresión; no añadir ondulación por defecto. |
| Luz propia, apoyo y sombra proyectada; anchura, pendiente, valor, inicio/fin y ramas en gradientes | [Rúbrica de luz](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md#luz-y-valores--22-puntos) | **Volcado.** Mantiene comprobaciones y pesos; contraste y rapidez de caída no se confunden con altura por sí solos. |
| Cuero, hilo y canto tienen brillos distintos; diagnóstico cuero vs. fibra no se decide por hebras sueltas | [Identificar texturas](../skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md#material-compuesto-en-una-misma-pieza) | **Brecha cerrada en la guía.** Se explicitó separación de sustrato, unión y elemento añadido y qué prueba descarta una lectura. Falta que el acabado del ejemplo pase. |
| Correas visibles: medir cada pieza, continuidad, espesor, cruce y oclusión, sin duplicar la tira | [Rúbrica de piezas flexibles](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md#piezas-flexibles-repetidas-o-cruzadas) | **Volcado.** A2, 452 y 365 son controles del caso, no moldes para otras correas. |
| Controlar también lo no intervenido: no perder las otras tiras ni el resto de la escena | [Arrastre de pendientes](../skills/copiar-por-observacion/CONTROL_COBERTURA.md#arrastre-de-pendientes) y [control de las correas](../ejemplos/cuenco/pruebas/pie/correas/conjunto/revision/CONTROL_CORREAS.md) | **Brecha cerrada en la guía.** El foco cambia; el inventario no se reduce. Una zona no observada no cambia de puntuación. |
| Grafito duro con microrreservas; grano de papel, de material y desgaste por separado | [Microdetalle y entorno](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | **Volcado.** El claro se consigue dejando papel visible, no aplicando puntitos blancos encima. |
| Manta: origen, cresta, valle, caída, trama siguiendo el giro y flecos agrupados | [Método de tela](../skills/copiar-por-observacion/MATERIAL_TELA.md) | **Volcado.** El volumen debe pasar sin trama antes de comprobar los hilos. |
| Piedra redondeada pero facetada, claros rotos y rugosidad no difuminada; gravilla con grupos y apoyos | [Rúbrica](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md), [bucle visual](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | **Volcado.** La exacta forma de un claro ramificado se mantiene en el ejemplo. |
| Fruta orgánica, cavidades en el pedúnculo, piel porosa satinada, posición de tallo y escala | [Autodescripción](../skills/copiar-por-observacion/subskills/observacion/AUTODESCRIPCION.md), [microdetalle](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md#microdetalle-verificable-y-referencias-complementarias) | **Volcado.** La geometría y paleta exactas del limón/manzana se quedan en su bodegón. |
| Entorno, mesa, tapete y pared; rebotes difusos en metal mate y esmalte separado de cerámica | [Rúbrica de material y color](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md), [entorno](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | **Volcado.** Variación del metal no significa manchas al azar; el reflejo depende de una fuente y la pátina no. |
| Recuperar lo útil de fuentes y técnicas sin asumir acceso, pago ni capacidad del editor | [Herramientas](../skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md), [fuentes](../skills/copiar-por-observacion/SKILLS_PINTURA_EXTERNAS.md), [presión](../skills/copiar-por-observacion/EDITORES_Y_PRESION.md) | **Volcado; capacidad pendiente por entorno.** Prueba de presión, edición y calidad artística se acreditan por separado. |
| Pesos, microcriterios, puntuaciones intermedias sin inventar evidencia y vínculo de cada corrección a su ID | [Rúbrica ES](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md), [rúbrica EN (edición en inglés)](../../en/skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md) | **Volcado.** No duplicar causas ni convertir un dato no medido en una nota. |
| Detectar fallos sin que el usuario los señale, y separar diagnóstico, ejecución y capacidad | [Revisión autónoma](../skills/copiar-por-observacion/REVISION_AUTONOMA.md) y [prueba de transferencia](../skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md) | **Protocolo escrito; verificación pendiente.** El caso de la correa ya discutido no demuestra detección autónoma. Falta un ensayo visual en escena inédita con otro agente. |
| Entrega, actualizaciones históricas, cantidad mínima antes de mostrar y no sobrescribir máster | [Normas de la escuela](../AGENTS.md), [última versión](../ejemplos/cuenco/pruebas/pie/correas/a/ULTIMA_VERSION.md) | **Separado a propósito.** Las rutas, conteos de entrega y autorizaciones de este ejemplo no son destrezas pictóricas universales. |
| Contexto acotado, qué queda resumido y qué solo se reabre si es necesario | [Gestión de contexto](../skills/copiar-por-observacion/GESTION_CONTEXTO.md) y [paquete de la tanda](../ejemplos/cuenco/documentacion/CONTEXTO_DE_TANDA.md) | **Brecha cerrada en documentación.** El paquete debe servir para retomar del repo; queda por comprobarlo en nuevas sesiones limpias. |

**Conclusión:** el contraste documental está hecho para las líneas de trabajo de esta escuela. Los cambios de hoy cierran los huecos de arrastre de pendientes, separación de materiales compuestos y selección de contexto. Eso no demuestra que otro agente pinte bien ni que las partes abiertas hayan mejorado. El siguiente examen es visual y sin pistas; no se realiza sobre la misma escena repetida.

**Ejemplos:** los 41 Markdown de los cuatro casos tienen parejas completas con ruta relativa idéntica en los árboles de idioma. La carpeta común conserva imágenes, editables, gráficos y scripts, no una tercera edición de los textos.
