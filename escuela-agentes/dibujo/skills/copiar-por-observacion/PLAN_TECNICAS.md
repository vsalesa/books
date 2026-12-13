# Plan previo de técnicas para un encargo

**No pintar mientras falte una técnica o comprobación decisiva.** La ficha visual dice qué se observa. Este plan dice qué conocimiento se trae, de dónde, en qué orden y con qué prueba. No copiar una biblioteca entera: cargar la sección pertinente y hacer una lista explícita de lo que se usa, se difiere o no aplica. La lista se revisa antes del primer trazo y antes de dar cada parte por cerrada.

Usa la [rúbrica de luces, sombras y gradientes](RUBRICA_CORRESPONDENCIA_VISUAL.md#luz-y-valores--22-puntos) si se revisa el volumen: prefija muestras, perfiles, tolerancias y dependencias antes de pintar.

## Plantilla

| Campo | Escribir antes de empezar |
|---|---|
| Objetivo de calidad | Qué debe poder verse en el mejor resultado, cómo se decide que ha pasado, y qué defecto obliga a repetir. Separar meta y nivel actual. |
| Evidencia | Vincular referencia, punto de partida y prueba antes/después; explicar criterio, resultado observado e invariantes. Conservar evidencia de regresiones o descartes. |
| Encargo y versión | Escena, tamaño de salida, material, luz, referencias comparables, versión de partida. |
| Riesgos por zona | Cuadrícula/recorte, ancla, diferencia decisiva, por qué importa al conjunto. |
| Técnica y procedencia | Regla local o apartado de una skill, enlace o revisión y alcance de su evidencia. No traer técnicas incompatibles con la herramienta o el encargo. |
| Aplicación | Capa y orden; primera variable a cambiar y valores iniciales cuando sean reproducibles; qué debe permanecer congelado. |
| Prueba | Resultado que se pueda señalar en el recorte, y lectura que tiene que sobrevivir al reducir. Comparar original, antes y ensayo sin amplificación. |
| Qué no se trae | Técnicas superpuestas, parámetros de otro motor, tema, pose o estilo que no pertenece a esta escena. Justificar exclusiones clave. |
| Decisión tras la vuelta | Probar, adoptar para este alcance, revertir o dejar pendiente. Si aparece un defecto nuevo, volver al análisis y actualizar el plan. |

**Recorrido corto para no olvidarse de nada:** formulario visual → lista de riesgos → técnica y prueba por riesgo → marcar las demás no aplicables o diferidas → confirmar orden y dependencias → pintar → observar/apuntar/corregir/volver a observar. Precisión antes que cantidad: si una sola regla resuelve la misma causa para dos zonas, reutilizar la regla con dos comprobaciones locales, no duplicar contenido.

## English template

Before painting, record: `brief/baseline · crop/anchor · visible risk · named local technique or source section/revision · why it fits · layer and order · one variable/settings · what stays fixed · crop and output-size acceptance checks · deliberately omitted/deferred methods`. Cover shape/perspective, light/shadow/support, and surface only where relevant. Load the targeted section, not all references. Return after each pass; record adopted, reverted, or open, and update the plan if the cause changes. Keep the primary reference beside the work.

## Uso de la skill y análisis de carencias

Abre una fila por **decisión artística**, no por documento leído. Antes de pintar puedes tener una regla elegida, pero solo cuenta como **aplicada y comprobada** cuando dejas prueba. Cita archivo, sección o ID y revisión. Una idea de un tutorial, otra imagen o conocimiento aportado por la persona va como fuente externa, no como contenido ya presente en la skill.

| Riesgo y prueba visible | Conocimiento extraído y procedencia | Estado de uso | Carencia y acción |
|---|---|---|---|
| Qué rasgo debe leerse, en qué zona y a qué escala | Regla específica y decisión que cambió; anota también un método descartado si sería una alternativa plausible | Seleccionado / aplicado sin verificar / aplicado con evidencia / descartado con razón / diferido con motivo | Qué falta, si bloquea, cómo resolverlo y evidencia que cerraría la brecha |

**Clasifica la primera carencia causal**, no solo el síntoma:

- **Ruta:** la regla sí existe, pero no se abrió a tiempo. Conecta el punto de entrada o el disparador; no copies otra vez la regla.
- **Regla o evidencia:** no hay instrucción útil, muestra suficiente o prueba que distinga dos resultados. Registra la pregunta, busca una fuente complementaria o diseña el control; si procede, generaliza al terminar una vez haya evidencia.
- **Herramienta:** el entorno no puede inspeccionar, editar o exportar como pide el método. Prueba una alternativa autorizada o marca el límite. No lo conviertas en un suspenso artístico ni digas que la técnica se aplicó.
- **Ejecución:** la regla estaba conectada y se aplicó, pero el resultado no pasa. Localiza el primer paso que falla, compara con el control y cambia un mecanismo, no solo el porcentaje de un ajuste.

**Ejemplo genérico:** funda textil plana. Elegida: mapear apoyos y pliegues desde la guía de tela; aplicada si la versión sin trama muestra cresta y valle y así se guardó. No usada: presión nativa si solo hay una herramienta de pincel sin tableta; no reclamar esa prueba. Hueco: el recorte frontal no distingue trama de fibra suelta; buscar canto con luz rasante antes de añadir grano. Si no resuelve el nombre de la fibra, mantenerlo como incierto sin paralizar lo que sí se puede observar.

Revisar el registro al inicio y al cierre: separar **qué enseñó la skill**, **qué aportó otra fuente** y **qué sigue dependiendo de intervención humana**. Incluir carencias no resueltas en entregas de transferencia. No contar como hallazgo confirmado lo que sigue siendo hipótesis.

## English: rule extraction and gap analysis

Use one row per artistic decision, not per file read: **risk and visible gate · exact rule/section or criterion ID, source and pinned revision · what decision it changed · selected / applied-unverified / applied-with-evidence / rejected with reason / deferred with reason · first gap, severity, next action and closure evidence**. Keep knowledge from a web reference or human correction separate from knowledge already packaged in the skill.

Classify the first missing dependency: **routing** (rule exists but was not opened), **knowledge/evidence** (rule, counterexample or decisive source is missing), **tool** (cannot inspect, edit or export as required), or **execution** (rule applied, crop/output still fails). Fix that dependency before repeating. Searching the folder or mentioning a technique is not applying it. With an unseen session, report what came from the skill, what came from elsewhere, and which unresolved choices still need human help.
