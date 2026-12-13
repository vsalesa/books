# Ejemplos de la Escuela de dibujo

[English edition](../../en/ejemplos/README.md)

Estas prácticas ayudan a resolver una pregunta visual concreta. **No son una plantilla ni una prueba ciega.** En un encargo nuevo mandan sus propias referencias; no abrir los ejemplos cuando el examen pida trabajar sin ellos. Las imágenes, editables y scripts son compartidos. Los enlaces a bitácoras y revisiones llevan a los registros originales, que pueden estar en español.

| Práctica | Qué permite comprobar | Evidencia compartida |
|---|---|---|
| Cuenco | Descomponer un conjunto sin perder proporciones ni contactos; distinguir cuero, hilo, tela y piedra. | [Referencia y materiales del caso](../../ejemplos/cuenco/README.md) · [Recortes comparados](../../ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg) · [Tablero vigente](../../ejemplos/cuenco/TABLERO_DE_PROGRESO.md). |
| Jarra | Transferir luz lateral y apoyo a una forma nueva, distinguiendo barro de madera. | [Imagen](../../ejemplos/jarra/ESCUELA_DIBUJO_JARRA.jpg) · [Editable de cuatro capas](../../ejemplos/jarra/ESCUELA_DIBUJO_JARRA.ora) · [Script](../../ejemplos/jarra/estudio_jarra.py). |
| Bodegón de frutas | Diseñar una composición nueva desde varias referencias; separar forma, sombras, color y material. | [Imagen](../../ejemplos/bodegon-frutas/BODEGON_ESTUDIO.jpg) · [Comparativa del limón](../../ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg) · [Historial y referencias](../../ejemplos/bodegon-frutas/README.md). |
| Bodegón de escritorio | Separar cuero, cera, latón y cerámica esmaltada bajo una misma luz, sin calcar composiciones. | [Imagen](../../ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg) · [Comparativa de bloqueo, valores y materiales](../../ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_COTEJO.jpg) · [Auditoría](../../ejemplos/bodegon-escritorio/AUDITORIA_RUBRICA.md). |

## Cuenco: del recorte al conjunto

Partir del original sin mezcla y fijar anclas antes de comparar un recorte. Hacer la prueba en capas separadas; comprobar material, apoyo y visibilidad primero en detalle y luego a tamaño del pie o del conjunto. La superposición es solo diagnóstica y no aporta píxeles al estudio. El original del libro permanece intacto.

El [tablero](../../ejemplos/cuenco/TABLERO_DE_PROGRESO.md) y la [lista vigente](../../ejemplos/cuenco/CHECKLIST_REVISION.md) distinguen lo ensayado de lo aceptado. La prueba más reciente de una pieza no es necesariamente la mejor base: la [ficha de A](../../ejemplos/cuenco/pruebas/pie/correas/a/ULTIMA_VERSION.md) conserva esa distinción. Seguir la [guía de reproducción](../../ejemplos/cuenco/herramientas/README.md) para reconstruir las entradas sin modificar el máster.

## Jarra: luz lateral y unión del asa

La luz entra por la derecha y la sombra cae a la izquierda. Los poros y las estrías cortas del torno distinguen el barro de la madera. La primera asa parecía una cinta adherida; la segunda prueba aclaró su canto interior y oscureció las uniones. La boca del cuello aún es demasiado regular y el papel está demasiado limpio. Es una práctica, no un acabado aprobado ni una prueba de transferencia sin ejemplos.

Desde la [carpeta compartida de la jarra](../../ejemplos/jarra/), ejecutar `python estudio_jarra.py` con Python, Pillow y NumPy. [Revisión original](../../ejemplos/jarra/README.md).

## Frutas: forma, apoyo y materiales

Una pera verde, una manzana roja y un limón se construyen bajo una única luz alta a la izquierda. La pera conserva una curva amplia e irregularidad localizada en el cuello. La manzana gana altura y la concavidad se muestra con valores y cambios de color, no con una raya o un hueco pintado encima. El limón combina poros desiguales, piel satinada y marcas cortas cerca de la unión; el tallo se pinta detrás de la silueta para que la piel cubra su base.

La sombra corta debajo de cada fruta no se confunde con la sombra proyectada. La trama sigue los pliegues y el estaño mate recibe reflejos difusos sin adoptar veta de madera. La evidencia del estudio permite revisar esos efectos; no acredita el acabado ni sustituye la revisión a escala final.

Desde la [carpeta compartida del bodegón](../../ejemplos/bodegon-frutas/), ejecutar `python pintar_bodegon.py BODEGON_ESTUDIO.jpg` con Pillow, NumPy y SciPy. Usar `BODEGON_SOLO_ENTORNO=1 python pintar_bodegon.py entorno.jpg` para examinar mesa, pared y tapete sin fruta ni sus sombras.

## Escritorio: materiales distintos bajo una sola luz

La vela apagada no emite luz. El tintero usa pigmento bajo el esmalte, bordes con reflejos parciales y pozos más oscuros; el libro separa tapas, lomo y bloque claro de páginas; el candelero modela base, bandeja y fuste por separado. La segunda revisión corrigió apoyos, redujo el moteado del latón y conservó reflejos de borde. Aún quedan aristas regulares en el tintero, transiciones suaves en el latón y una trama pobre en el paño.

Desde la [carpeta compartida del escritorio](../../ejemplos/bodegon-escritorio/), ejecutar `python pintar_escritorio.py BODEGON_ESCRITORIO.jpg valores.jpg --pluma` con Pillow, NumPy y SciPy. [Referencias y resultado original](../../ejemplos/bodegon-escritorio/README.md) · [Revisión de la rúbrica](../../ejemplos/bodegon-escritorio/REVISION_RUBRICA.md).

[Volver a la guía de dibujo](../README.md) · [Skill de observación](../skills/copiar-por-observacion/SKILL.md).
