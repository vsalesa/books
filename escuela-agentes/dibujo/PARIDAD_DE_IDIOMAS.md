# Paridad de idiomas · Escuela de dibujo

## Revisión inicial

Inventario del commit [`bdffab0b`](https://github.com/vsalesa/books/tree/bdffab0bc580aed62ab3897a292746198bfea781/escuela-agentes/dibujo). Los nombres no prueban paridad de contenido. En la skill actual hay **22 documentos de origen y siete equivalentes EN en ficheros separados**. En los otros quince puede haber texto inglés dentro del mismo archivo, desde secciones paralelas hasta resúmenes; no se contabilizan como traducción completa.

| Documento de origen | Edición inglesa al inicio |
|---|---|
| [`BOCETO_Y_SUPERPOSICION.md`](skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md) | Sin fichero EN independiente; revisar y completar |
| [`BUCLE_REVISION_VISUAL.md`](skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | Sin fichero EN independiente; revisar y completar |
| [`CONTROL_COBERTURA.md`](skills/copiar-por-observacion/CONTROL_COBERTURA.md) | Sin fichero EN independiente; revisar y completar |
| [`EDITORES_Y_PRESION.md`](skills/copiar-por-observacion/EDITORES_Y_PRESION.md) | [Existe](skills/copiar-por-observacion/EDITORS.en.md); revisar contenido |
| [`GESTION_CONTEXTO.md`](skills/copiar-por-observacion/GESTION_CONTEXTO.md) | Sin fichero EN independiente; revisar y completar |
| [`HERRAMIENTAS_Y_CALIDAD.md`](skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md) | [Existe](skills/copiar-por-observacion/TOOLS_AND_QUALITY.en.md); revisar contenido |
| [`IDENTIFICAR_TEXTURAS.md`](skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md) | Sin fichero EN independiente; revisar y completar |
| [`MANUAL.md`](skills/copiar-por-observacion/MANUAL.md) | [Existe](skills/copiar-por-observacion/MANUAL.en.md); revisar contenido |
| [`MATERIAL_TELA.md`](skills/copiar-por-observacion/MATERIAL_TELA.md) | Sin fichero EN independiente; revisar y completar |
| [`PLAN_TECNICAS.md`](skills/copiar-por-observacion/PLAN_TECNICAS.md) | Sin fichero EN independiente; revisar y completar |
| [`PORTABLE_WORKFLOW.md`](skills/copiar-por-observacion/PORTABLE_WORKFLOW.md) | Sin fichero EN independiente; revisar y completar |
| [`PRUEBA_TRANSFERENCIA.md`](skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md) | Sin fichero EN independiente; revisar y completar |
| [`REFERENCIAS_WEB.md`](skills/copiar-por-observacion/REFERENCIAS_WEB.md) | [Existe](skills/copiar-por-observacion/WEB_REFERENCES.en.md); revisar contenido |
| [`REGLAS_TRANSFERIBLES.md`](skills/copiar-por-observacion/REGLAS_TRANSFERIBLES.md) | Sin fichero EN independiente; revisar y completar |
| [`REVISION_AUTONOMA.md`](skills/copiar-por-observacion/REVISION_AUTONOMA.md) | Sin fichero EN independiente; revisar y completar |
| [`RUBRICA_CORRESPONDENCIA_VISUAL.md`](skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md) | [Existe](skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.en.md); revisar contenido |
| [`RUBRICA_LUCES_SOMBRAS_GRADIENTES.md`](skills/copiar-por-observacion/RUBRICA_LUCES_SOMBRAS_GRADIENTES.md) | Sin fichero EN independiente; revisar y completar |
| [`SKILL.md`](skills/copiar-por-observacion/SKILL.md) | [Existe](skills/copiar-por-observacion/SKILL.en.md); revisar contenido |
| [`SKILLS_PINTURA_EXTERNAS.md`](skills/copiar-por-observacion/SKILLS_PINTURA_EXTERNAS.md) | Sin fichero EN independiente; revisar y completar |
| [`TECNICAS_PICTORICAS.md`](skills/copiar-por-observacion/TECNICAS_PICTORICAS.md) | [Existe](skills/copiar-por-observacion/PAINTING_TECHNIQUES.en.md); revisar contenido |
| [`subskills/observacion/AUTODESCRIPCION.md`](skills/copiar-por-observacion/subskills/observacion/AUTODESCRIPCION.md) | Sin fichero EN independiente; revisar y completar |
| [`subskills/observacion/SKILL.md`](skills/copiar-por-observacion/subskills/observacion/SKILL.md) | Sin fichero EN independiente; revisar y completar |

## Estructura y verificación

- [Wiki ES](wiki/es/INDEX.md) y [wiki EN](wiki/en/INDEX.md): mismas tres rutas, una edición íntegra por idioma. Los enlaces antiguos de navegación abren un selector.
- La skill va en `skills/es/copiar-por-observacion/` y `skills/en/copiar-por-observacion/`, con las mismas rutas internas, incluidas las subskills. Mientras se migra, conservar los enlaces, argumentos, IDs y fuentes del buscador que usan el punto de entrada actual. No declarar disponible como paquete completo un árbol que aún tenga huecos.
- Mantener una sola copia de scripts ejecutables e imágenes. La documentación y las referencias de uso deben existir en ambos idiomas; los expedientes de evidencia son fuentes enlazadas, no copias que puedan divergir.
- Para cada pareja: verificar títulos y secciones, reglas, excepciones, ejemplos, referencias, comandos, métricas/IDs/ponderaciones, pruebas y límites. No basta con igualar la longitud, contar párrafos o tener archivos con el mismo nombre.
- Cambiar las dos traducciones en el mismo commit. Comprobar enlaces/anclas en ambos árboles y que la recuperación en cada idioma trae lo necesario para tomar la misma decisión. Donde una página enlaza a evidencia histórica en el otro idioma, indicarlo.
