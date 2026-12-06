# Escuela de agentes · Dibujo

Esto es **apuntalamiento progresivo**, no entrenamiento del LLM. No se modifican los pesos ni se construye una aplicación. Los ejemplos, la corrección y las reglas escritas son ayudas que se retiran de una en una cuando hay evidencia de que el agente resuelve otra escena sin ellas. Los ejercicios son independientes del libro: no sustituyen arte aprobado.

## Ruta de consulta

Si la tarea parte de una ilustración que se quiere estudiar o rehacer, abrir [copiador por observación](skills/copiar-por-observacion/SKILL.md) antes de dibujar. Leer el [caso del cuenco](skills/copiar-por-observacion/CASO_CUENCO.md) solo para ver las reglas y el plan de esa escena. No activar esta ruta para cambiar una ilustración aprobada.

Para decidir qué herramienta usar y cómo comprobar su aportación, consultar el [manual operativo detallado](skills/copiar-por-observacion/MANUAL.md).

Para pedir una ilustración **nueva** con referencias a otro agente, usar la [petición y prueba de transferencia](skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md). No necesita este chat ni preparar primero el ejercicio del cuenco.

Para herramientas, ajustes, color y revisión de calidad, usar la [guía técnica](skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md).

## Ejercicio 01 · Volumen, material y apoyo

- **Ejemplo de partida:** [cuenco de madera](../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/APRENDIZAJES.md). Aprendizaje: la veta sigue la curvatura y la sombra debe empezar donde el objeto toca la superficie.
- **Práctica, no examen:** [jarra de barro](ESCUELA_DIBUJO_JARRA.jpg), [editable con cuatro capas](ESCUELA_DIBUJO_JARRA.ora) y [código](estudio_jarra.py). No se importó ni se calcó el cuenco. Se conservaron las dos reglas, se cambió el material, se añadió asa y se puso la luz a la derecha. Dibujado por código con Python, Pillow y NumPy, sin generador ni Actions. Regeneración: `python estudio_jarra.py`.
- **Resultado interno:** el lado derecho recibe la luz, la sombra sale hacia la izquierda y el asa queda en el lado oscuro. El barro se separa de la madera con poros y estrías cortas de torno, no con vetas. El asa aún parece una cinta pegada: falta un cambio de valor en su cara interna y una sombra pequeña en las uniones. La luz y el apoyo se transfirieron; no se acredita un acabado profesional.
- **Siguiente retirada:** cuando el acabado sea suficiente, Víctor elegirá el objeto o escena de examen. No mostrar ejemplos de escuela ni dar la receta de marcado. El agente recibe la consigna, las referencias nuevas y la skill según el protocolo de transferencia. Comprobar si se entiende de dónde viene la luz, dónde apoya y de qué material es antes de explicar la técnica. Registrar avances y fallos, no solo el aprobado.

**Criterio para consolidar una micro-skill:** repetir un acierto en otro material y encuadre, comprobarlo visualmente y documentar con qué ayuda se logró. No llamar «aprendido» a lo que solo salió una vez o requirió la plantilla del ejercicio. Si falla al retirarla, reinstaurar únicamente esa ayuda y probar de nuevo.

## Segunda pasada · unión del asa

Se cambió solo el asa y sus puntos de unión. El canto interno recibe un reflejo más claro y el barro oscurece donde se junta con el cuerpo. Mejora respecto a la primera versión, que parecía una cinta plana. El cuello y su boca siguen demasiado regulares y el papel está limpio en exceso; la jarra sigue siendo práctica, no un examen aprobado. El histórico de Git permite cotejar ambas versiones en la misma ruta.

## Ejercicio 02 · Rehacer una lámina completa a partir de una referencia

[Referencia generada](../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png) · [Dibujo de estudio](ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg) · [original de ocho capas](ESCUELA_DIBUJO_CUENCO_COMPLETO.ora) · [fuente](estudio_lamina_cuenco.py).

Recreación por observación y dibujo por código, sin calcar, importar, transformar ni reutilizar píxeles de la referencia. Repite el encuadre horizontal y todos los elementos: cuenco volcado, cordel que rodea su pie, dos piedras, manta y flecos, suelo y sandalia de Elian. Regeneración: `python estudio_lamina_cuenco.py` con Python, Pillow y NumPy. Sin generador, sin Actions.

**Aprendizaje:** con varios objetos juntos, una sombra uniforme no basta. Piedra, cuenco y suela necesitan sombras estrechas donde de verdad se apoyan; la cuerda necesita la suya siguiendo todo el recorrido. Separar las texturas antes de unificar el contraste evita que piel, madera y lana parezcan lo mismo.

**Diferencias con la referencia:** el nuevo dibujo recupera la composición y el cordel trenzado. La sandalia tiene los dedos demasiado redondos y la correa frontal demasiado rígida; la manta aún no tiene los pliegues profundos ni cambios de trama de la referencia. La ilustración original del libro permanece intacta. Esta práctica todavía no acredita el examen: Víctor elegirá una escena distinta cuando considere el momento.

## Método de práctica: dividir y reunir solo después

Víctor detectó deformación en el pie, poca definición, proporciones relativas inexactas y un cordel poco creíble. Desde aquí, trabajar **un problema por vez**: estudiar aislado, comparar a tamaño real en la lámina, anotar qué mejoró y solo entonces pasar al siguiente. En el montaje se comprobará que las piezas compartan escala, punto de vista y luz. No sustituir arte del libro.

### 02a · Pie y sandalia, sin cordel ni montaje

[Estudio aislado](PIE_SANDALIA_ESTUDIO.jpg) · [capa transparente posicionada respecto al encuadre 1320 × 646](PIE_CAPA_1320x646.png) · [fuente](estudio_pie.py). La vista aislada se amplía para juzgar definición; la capa conserva las proporciones para una futura composición, con ancho útil de aproximadamente un tercio del cuadro, similar a la referencia. Ejecutar `python estudio_pie.py` con Pillow y NumPy.

**Aprendizaje de esta pasada:** los dedos pierden naturalidad cuando se dibujan como cinco círculos aislados. Deben salir de un mismo empeine, tener anchos distintos y solaparse en perspectiva. La sandalia gana definición con la suela afinada, sus puntadas y la sombra que dejan las correas sobre la piel. Todavía hay demasiado orden en las puntadas y las uñas; el pie no está aceptado como acabado final. No se rehízo aquí el cordel ni se ensambló una nueva lámina.

### 02b · Cordel de tres cabos

[Estudio aislado, recorrido y detalle](CORDEL_ESTUDIO.jpg) · [cordel a escala](CORDEL_CAPA_1320x646.png) · [sombra separada](CORDEL_SOMBRA_1320x646.png) · [fuente](estudio_cordel.py). Reproducir con `python estudio_cordel.py` (Pillow, NumPy y SciPy). Sin importar imágenes, sin generador ni Actions.

La primera lámina sugería el trenzado con rayas superpuestas a un trazo uniforme. Aquí cada cabo pasa por delante y luego queda parcialmente tapado por el siguiente. El giro se orienta a lo largo de la curva; una punta muestra fibras sueltas. Se comprobó a tamaño del encuadre 1320 × 646 y en un detalle a la resolución de dibujo: el cuerpo queda en torno a 10 píxeles de ancho y sigue reconociéndose. Ese grosor es provisional hasta contrastar todas las proporciones. La sombra está separada para que en montaje se puedan distinguir los tramos apoyados en la manta de los que rodean el pie del cuenco. El pie y la lámina completa no cambiaron.

### 02c · Mejorar el cuenco volcado aislado

[Vista aislada](CUENCO_VOLCADO_ESTUDIO.jpg) · [cuenco a escala](CUENCO_VOLCADO_CAPA_1320x646.png) · [sombra separada](CUENCO_VOLCADO_SOMBRA_1320x646.png) · [fuente](estudio_cuenco_volcado.py). Reproducir con `python estudio_cuenco_volcado.py` (Pillow y NumPy). Capas comprobadas 1320 × 646 con transparencia; el cuenco ocupa un ancho visible de 465 px, provisional hasta la pasada de proporciones.

**Prioridad del director:** la cuerda es lo más conseguido; el pie aislado, segundo; el cuenco necesita más trabajo. No alterar la cuerda para compensar otra pieza. **Aprendizaje de esta pasada:** resolver primero la semiesfera y el plano de apoyo evita un cuenco hecho de manchas. La huella de sombra debe seguir la elipse que toca el suelo, no ser una mancha difusa cerca. Las primeras vetas periódicas parecían impresas; se redujeron y se añadieron vetas discontinuas con direcciones distintas en el casco y en el pie. La forma y el apoyo mejoraron; las superficies todavía son demasiado uniformes comparadas con el cordel. No mezclar todavía las capas.
