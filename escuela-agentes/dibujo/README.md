# Escuela de agentes · Dibujo

Esto es **apuntalamiento progresivo**, no entrenamiento del LLM. No se modifican los pesos ni se construye una aplicación. Los ejemplos, la corrección y las reglas escritas son ayudas que se retiran de una en una cuando hay evidencia de que el agente resuelve otra escena sin ellas. Los ejercicios son independientes del libro: no sustituyen arte aprobado.

## Ejercicio 01 · Volumen, material y apoyo

- **Ejemplo de partida:** [cuenco de madera](../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/APRENDIZAJES.md). Aprendizaje: la veta sigue la curvatura y la sombra debe empezar donde el objeto toca la superficie.
- **Práctica, no examen:** [jarra de barro](ESCUELA_DIBUJO_JARRA.jpg), [editable con cuatro capas](ESCUELA_DIBUJO_JARRA.ora) y [código](estudio_jarra.py). No se importó ni se calcó el cuenco. Se conservaron las dos reglas, se cambió el material, se añadió asa y se puso la luz a la derecha. Dibujado por código con Python, Pillow y NumPy, sin generador ni Actions. Regeneración: `python estudio_jarra.py`.
- **Resultado interno:** el lado derecho recibe la luz, la sombra sale hacia la izquierda y el asa queda en el lado oscuro. El barro se separa de la madera con poros y estrías cortas de torno, no con vetas. El asa aún parece una cinta pegada: falta un cambio de valor en su cara interna y una sombra pequeña en las uniones. La luz y el apoyo se transfirieron; no se acredita un acabado profesional.
- **Siguiente retirada:** cuando el acabado sea suficiente, Víctor elegirá el objeto o escena de examen. No mostrar un ejemplo ni dar la receta de marcado. Se conserva solo la consigna. Comprobar si se entiende de dónde viene la luz, dónde apoya y de qué material es antes de explicar la técnica. Registrar avances y fallos, no solo el aprobado.

**Criterio para consolidar una micro-skill:** repetir un acierto en otro material y encuadre, comprobarlo visualmente y documentar con qué ayuda se logró. No llamar «aprendido» a lo que solo salió una vez o requirió la plantilla del ejercicio. Si falla al retirarla, reinstaurar únicamente esa ayuda y probar de nuevo.

## Segunda pasada · unión del asa

Se cambió solo el asa y sus puntos de unión. El canto interno recibe un reflejo más claro y el barro oscurece donde se junta con el cuerpo. Mejora respecto a la primera versión, que parecía una cinta plana. El cuello y su boca siguen demasiado regulares y el papel está limpio en exceso; la jarra sigue siendo práctica, no un examen aprobado. El histórico de Git permite cotejar ambas versiones en la misma ruta.
