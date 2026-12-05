# C01 · comparativa de cadencia para validar

Dos vídeos del mismo plano, sin audio, con el mismo dibujo, duración, encuadre y acciones. No se han aplicado al capítulo. La elección es visual, no sonora; la versión final conserva la pista completa de Santa.

- **A · Marcada:** [MP4](A_JARRA.mp4), ocho exposiciones por segundo, tres fotogramas de vídeo por dibujo.
- **B · Suave:** [MP4](B_JARRA.mp4), doce exposiciones por segundo, dos fotogramas de vídeo por dibujo.

En ambas, el pulgar se acerca al borde, el agarre cambia y la cámara permanece quieta. Las diferencias entre dibujos se mantuvieron discretas para conservar la aguada: no se partió de dos ilustraciones distintas ni se cambió la iluminación. Los dibujos salen de las mismas 13 poses principales. El montaje de exposiciones se hizo en el editor de secuencias de Blender 4.3.2. No es generación de vídeo ni una prueba de Grease Pencil.

## Reabrir y editar

1. Recuperar la [base](../../../../shorts/c01-piloto/p02.jpg) como `base.jpg` en la carpeta de la prueba de la jarra.
2. Ejecutar `python comparativa/preparar_dibujos.py` desde esa carpeta. Genera `comparativa/A` y `comparativa/B`, necesarias para volver a abrir `CADENCIA_JARRA.blend`.
3. Abrir la escena A o B para mover y alargar exposiciones, o ejecutar `blender -b --factory-startup --python comparativa/montar_blender.py` para regenerar ambos MP4.

No trasladar una cadencia al resto de capítulos hasta que Víctor la valide.

## Referencias comprobadas para continuar

- [Skill Grease Pencil de Scenario Labs](https://github.com/scenario-labs/skills/blob/main/skills/dcc/blender/scenario-blender-grease-pencil/SKILL.md): animación por capas, exposiciones y revisión de fotogramas. Escrita para 5.x; no copiar tal cual el código en Blender 4.3.2. Consultar el [manual de animación Grease Pencil de Blender](https://docs.blender.org/manual/en/4.2/grease_pencil/animation/introduction.html) como guía de conceptos.
- [Skills oficiales de Remotion](https://www.remotion.dev/docs/agents/skills): útiles si después queremos automatizar portada, rótulos y subtítulos de los quince capítulos. No resuelven la actuación de manos o personajes. FFmpeg ya resuelve la exportación y comprobación de esta serie.
- [Animación en Krita](https://docs.krita.org/en/user_manual/animation.html): referencia para dibujo raster fotograma a fotograma y visualización simultánea de poses vecinas; no se ha usado Krita en esta prueba.

No se instalaron skills externas ni se usaron créditos.
