# Escuela de agentes · Dibujo

Esto es **apuntalamiento progresivo**, no entrenamiento del LLM. No se modifican los pesos ni se construye una aplicación. Los ejemplos, la corrección y las reglas escritas son ayudas que se retiran de una en una cuando hay evidencia de que el agente resuelve otra escena sin ellas. Los ejercicios son independientes del libro: no sustituyen arte aprobado.

## Ruta de consulta

Para crear una escena nueva o estudiar una referencia, comienza por [SKILL.md](skills/copiar-por-observacion/SKILL.md) ([Versión en inglés](../en/skills/copiar-por-observacion/SKILL.md)). Conserva toda esa carpeta a un mismo commit: la entrada abre el [flujo y mapa de rutas](skills/copiar-por-observacion/PORTABLE_WORKFLOW.md), no solo un prompt. Los [ejemplos](../ejemplos/README.md) son opcionales; exclúyelos de una prueba de transferencia no asistida. No sustituir ilustraciones aprobadas.

Para decidir qué herramienta usar y cómo comprobar su aportación, consultar el [manual operativo detallado](skills/copiar-por-observacion/MANUAL.md).

Para pedir una ilustración **nueva** con referencias a otro agente, usar la [petición y prueba de transferencia](skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md). No necesita este chat ni preparar primero una práctica anterior.

Para herramientas, ajustes, color y revisión de calidad, usar la [guía técnica](skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md).

**Criterio para consolidar una micro-skill:** repetir un acierto en otro material y encuadre, comprobarlo visualmente y documentar con qué ayuda se logró. No llamar «aprendido» a lo que solo salió una vez o requirió la plantilla del ejercicio. Si falla al retirarla, reinstaurar únicamente esa ayuda y probar de nuevo.

[Archivo de ejemplos](../ejemplos/README.md).

[Norma de organización del repositorio de dibujo](AGENTS.md): cada subparte tiene su carpeta con scripts, imágenes y revisión separados; cada revisión conserva una lista con casillas y estado.

[Buscador Markdown para las tandas](buscador/README.md) · Wiki de conocimiento y evidencias: [Español](wiki/INDEX.md) · [English](../en/wiki/INDEX.md). Las dos vistas leen los mismos archivos versionados; una búsqueda no sustituye al checklist ni a inspeccionar una prueba visual.

[Inventario y criterios de paridad ES/EN](../archivo/AUDITORIA_PORTABILIDAD.md#paridad-de-idiomas-y-control-de-duplicados).
