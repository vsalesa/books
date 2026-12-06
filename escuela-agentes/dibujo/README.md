# Escuela de agentes · Dibujo

Esto es **apuntalamiento progresivo**, no entrenamiento del LLM. No se modifican los pesos ni se construye una aplicación. Los ejemplos, la corrección y las reglas escritas son ayudas que se retiran de una en una cuando hay evidencia de que el agente resuelve otra escena sin ellas. Los ejercicios son independientes del libro: no sustituyen arte aprobado.

## Ruta de consulta

Si la tarea parte de una ilustración que se quiere estudiar o rehacer, abrir [copiador por observación](skills/copiar-por-observacion/SKILL.md) antes de dibujar. Consultar el [archivo de ejemplos](ejemplos/README.md) solo para ver una aplicación del método. No activar esta ruta para cambiar una ilustración aprobada.

Para decidir qué herramienta usar y cómo comprobar su aportación, consultar el [manual operativo detallado](skills/copiar-por-observacion/MANUAL.md).

Para pedir una ilustración **nueva** con referencias a otro agente, usar la [petición y prueba de transferencia](skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md). No necesita este chat ni preparar primero una práctica anterior.

Para herramientas, ajustes, color y revisión de calidad, usar la [guía técnica](skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md).

## Ejercicio 01 · Volumen, material y apoyo

- **Práctica, no examen:** [jarra de barro](ESCUELA_DIBUJO_JARRA.jpg), [editable con cuatro capas](ESCUELA_DIBUJO_JARRA.ora) y [código](estudio_jarra.py). El dibujo se construyó sin calcar una referencia. Se conservaron las dos reglas, se cambió el material, se añadió asa y se puso la luz a la derecha. Dibujado por código con Python, Pillow y NumPy, sin generador ni Actions. Regeneración: `python estudio_jarra.py`.
- **Resultado interno:** el lado derecho recibe la luz, la sombra sale hacia la izquierda y el asa queda en el lado oscuro. El barro se separa de la madera con poros y estrías cortas de torno, no con vetas. El asa aún parece una cinta pegada: falta un cambio de valor en su cara interna y una sombra pequeña en las uniones. La luz y el apoyo se transfirieron; no se acredita un acabado profesional.
- **Siguiente retirada:** cuando el acabado sea suficiente, Víctor elegirá el objeto o escena de examen. No mostrar ejemplos de escuela ni dar la receta de marcado. El agente recibe la consigna, las referencias nuevas y la skill según el protocolo de transferencia. Comprobar si se entiende de dónde viene la luz, dónde apoya y de qué material es antes de explicar la técnica. Registrar avances y fallos, no solo el aprobado.

**Criterio para consolidar una micro-skill:** repetir un acierto en otro material y encuadre, comprobarlo visualmente y documentar con qué ayuda se logró. No llamar «aprendido» a lo que solo salió una vez o requirió la plantilla del ejercicio. Si falla al retirarla, reinstaurar únicamente esa ayuda y probar de nuevo.

## Segunda pasada · unión del asa

Se cambió solo el asa y sus puntos de unión. El canto interno recibe un reflejo más claro y el barro oscurece donde se junta con el cuerpo. Mejora respecto a la primera versión, que parecía una cinta plana. El cuello y su boca siguen demasiado regulares y el papel está limpio en exceso; la jarra sigue siendo práctica, no un examen aprobado. El histórico de Git permite cotejar ambas versiones en la misma ruta.

[Archivo de ejemplos](ejemplos/README.md) · [Tableros de ejercicios](ejemplos/README.md#tableros-de-ejercicios).
