# Auditoría de portabilidad de la skill de dibujo · 13 de diciembre de 2026

[Contraste de aprendizajes del chat con las guías del repositorio](AUDITORIA_CHAT_A_SKILL.md).

**Base auditada:** commit 476e484b642a7ff64254e64d271b7dfbdb2c8d81, 25 archivos originales del paquete. **Disparador:** Víctor comunicó un resultado insuficiente en un bodegón con Muse y rutas que el agente no llegó a usar. No se recibió la traza de Muse; este informe distingue hallazgos del repositorio de causas todavía no comprobadas en esa plataforma.

| Antes | Cambio y verificación |
|---|---|
| Los archivos locales existían, pero varias rutas decisivas quedaban implícitas, enterradas o a un idioma de distancia. No es lo mismo un enlace válido que una instrucción que lo activa. | Ambas entradas llevan en el primer bloque al [flujo ejecutable](skills/copiar-por-observacion/PORTABLE_WORKFLOW.md): capacidad → observación → ruta según síntoma/material → corrección → evidencia. Se comprobaron destinos y anclas de enlaces locales del paquete. |
| Tela alcanzable desde la técnica pictórica en español; en inglés, su sección daba esencialmente un resumen y remitía a la rúbrica. | Ruta directa desde ambas entradas y procedimiento en inglés para fuerzas, pliegues, perfiles y trama deformada por el volumen. |
| La autodescripción enumeraba rasgos de material sin exigir una alternativa que refutara la primera etiqueta. Una suposición errónea podía sobrevivir a muchos cotejos. | [Identificación de texturas](skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md) enlazada desde composición nueva y revisión. Cara, giro y canto por separado, dos explicaciones refutables y distinción entre lo observado, el acabado y la identidad probable. La técnica de fibra basta queda en la sección de telas; los diagnósticos particulares no pasan a la skill. |
| Las dos entradas mezclaban guías técnicas y ejecución; no era obvio qué debía hacer un agente incapaz de editar o de seguir enlaces. | Arranque con prueba real de herramienta, paquete completo fijado a un commit y salida declarada según capacidades. La transferencia incorpora un prompt inglés equivalente y distingue falta de ruta, de herramienta, de criterio o fallo al aplicarlo. No se añadieron comandos no probados ni se da por demostrado soporte de presión. |
| La plantilla y el validador eran poco visibles desde el proceso. Un conjunto compuesto solo de espacios pasaba el control documental. | Ruta a plantilla y validador. Pruebas: una ficha válida pasa; conjunto en blanco, zona de soporte sin fila y evidencia vacía se rechazan. La revisión de imagen sigue siendo aparte. |
| Cambiar intensidad de una técnica fallida podía producir muchas iteraciones casi iguales. | Cortar tras dos pruebas comparables con el mismo defecto, cambiar de causa/mecanismo o de zona y guardar un control. La regla no confunde recortes, versiones o gradientes equivalentes con evidencia independiente. |

| Leer o mencionar una página se podía confundir con haber aplicado conocimiento de ella. También se mezclaban las aportaciones del usuario, de referencias externas y de la propia skill. | El [plan de técnicas](skills/copiar-por-observacion/PLAN_TECNICAS.md#uso-de-la-skill-y-análisis-de-carencias) registra qué regla cambió la decisión, qué se descartó y por qué, evidencia y la primera carencia: ruta, conocimiento/evidencia, herramienta o ejecución. Enlazado antes del primer trazo en los dos idiomas. |

**Validación de esta revisión:** rutas ES/EN de entrada, enlaces/anclas locales del paquete y casos positivos y negativos de cobertura. Rúbrica intacta: 185 IDs principales únicos, 100 puntos. No se revisó el funcionamiento de plataformas externas ni se atribuye a Muse una causa no observada.

**La prueba que falta:** repetir el mismo encargo y las mismas referencias en una sesión nueva de Muse, si permite inspeccionar y producir arte, sin conversación previa ni ejemplos antiguos. Darle el paquete completo; antes del primer trazo debe mostrar qué rutas abrió para 1) objetos, 2) paño y entorno, 3) luces y sombras, y 4) textura/material. Comparar después las imágenes a ciegas y revisar solo entonces la ficha del agente. Si no puede abrir rutas o inspeccionar el resultado, registrar la limitación; no llamar a eso un pase artístico ni una transferencia demostrada.

## Segunda pasada: detección autónoma

El control anterior verificaba la existencia de una fila por región, pero una fila podía agrupar una superficie, dos cantos, dos costuras y reflejos aunque no se hubiera comprobado cada relación por separado. Se añadió [revisión autónoma](skills/copiar-por-observacion/REVISION_AUTONOMA.md): diagnóstico fechado antes del feedback, inventario de relaciones, evaluación separada de forma, luz y materia, y examen en una escena nueva con lista de fallos reservada. Se distingue calidad visual de autonomía y de capacidad técnica. La comprobación opcional del registro no determina si la detección ocurrió realmente ni si el agente pinta bien; no se ha ejecutado todavía el examen visual externo.

## Paridad de idiomas

Se contrastaron las rutas de español e inglés de la skill. Se ampliaron en inglés las fichas que antes solo tenían un resumen, incluido el recorrido de observación, las etapas de revisión, las técnicas pictóricas, las herramientas, la validación y la transferencia. La entrada española incorpora los controles útiles que estaban solo en inglés. Ambas conservan acceso al flujo operativo y a la lista obligatoria por revisión.

La [rúbrica en inglés](skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.en.md) mantiene los 185 criterios y los 100 puntos base, las variantes de tela y cerámica, las fórmulas, los umbrales y los ejemplos. El [control de pesos e IDs](skills/copiar-por-observacion/verificar_paridad_rubrica.py) comprueba sincronía mecánica, no calidad de traducción ni éxito artístico. Cada cambio posterior de una regla debe actualizar las dos ediciones en el mismo commit.
