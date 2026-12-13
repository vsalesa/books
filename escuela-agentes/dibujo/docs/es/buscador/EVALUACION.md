# Evidencia de recuperación · 13 dic. 2026

**Corpus de prueba:** `512555413a231bb6f1c80f354333ec0e70b1a795`, 75 Markdown de la Escuela de dibujo. Estas pruebas se hicieron antes de sumar al corpus este buscador y las páginas de síntesis nuevas.

| Batería | FTS5 solo | FTS5 + rutas verificables, alias y enlaces |
|---|---:|---:|
| Desarrollo, 7 consultas y 1 fuera del corpus | 4/8 | 8/8 |
| Secundaria, 4 consultas redactadas sin ver el ranking | 4/4 | 4/4 |

Se cuenta si al menos una fuente esperada aparece entre los primeros cinco resultados (o si se abstiene en el caso fuera del corpus). No puntúa si el agente dibuja bien ni si un documento entero responde por sí solo. La primera batería influyó en las rutas; no es una validación independiente. En la secundaria ambos métodos pasaron por documento. En alguna pregunta sobre el estado de la sandalia el híbrido devolvió antes historia; **por eso el perfil de decisión lee rutas vigentes obligatoriamente**, no se fía del orden de una búsqueda general.

La búsqueda de desarrollo devolvió como máximo 5.964 caracteres por consulta con techo 6.000. El paquete visual de correa A recuperó cinco requisitos documentales, cuatro filas exactas de la rúbrica y enlaces a original y estudio. Indicó que las imágenes todavía se debían inspeccionar. Al imponer 2.400 caracteres dejó registradas las piezas de contexto que no cabían y no autorizó una conclusión. Al repetir un commit sin cambios no descargó ni reindexó documentos.

La ensalada de términos de una consulta larga puede empeorar la búsqueda, y unos pocos casos no prueban cobertura general. Probar de nuevo con zonas no usadas al redactar las rutas, preguntas de otra familia y búsquedas ES/EN antes de evaluar embeddings. Comparar alcance, calidad de cita y si faltó una fuente decisiva, no solo cantidad de resultados.
