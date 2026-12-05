# C01 · Máster sin reutilizar ilustraciones

**Más allá de la puerta**, capítulo íntegro con Santa H revisada, música, pausas y subtítulos. 76 planos, cada uno con una ilustración de origen distinta. Prohibido cortar y volver a una ilustración ya usada, aunque se amplíe o recorte. Tampoco se repiten clips animados en bucle. Se mantiene la cadencia A: los dibujos se sostienen durante dos o tres fotogramas de vídeo en el gesto y se permiten pausas dentro de un plano.

La revisión prioriza más movimiento (actuación y deformaciones localizadas en vez de bambolear toda la lámina) y cambios de imagen acordes con la narración. Barcos, agua, red y pescadores abren la historia; hay acciones añadidas al descargar, sacar pan, volver la mirada, apoyar el carbón y examinar la jarra. No se afirma que cada fotograma se haya redibujado manualmente: también se usan poses interpoladas con control local. El fondo no se traslada para simular que actúa un personaje.

Salida vertical H.264/AAC de 1080 × 1920 a 24 fps. Las ilustraciones conservan resoluciones nativas distintas, sin confundir resolución de salida con resolución de origen. Se conserva la pista de Santa sin recodificar.

## Proyecto y generación

- [Blender editable](C01_PROYECTO_BLENDER.blend) · [Planos y huellas](PLANOS_MASTER.json) · [control técnico](CONTROL_MASTER.json). Son 23.095 fotogramas, 16:02, y una huella distinta de imagen por plano.
- El proyecto se exporta como una línea de tiempo de clips ya animados y pista de audio. Primero se preparan los clips en hd_shots/ con el script de regeneración: no basta con descargar el proyecto solo. Las hojas originales de cuatro ilustraciones se guardan bajo frames/laminas/. Cada cuadrante se usa en un único plano.
- Clona o descarga el repositorio. Con FFmpeg con libass, Python, Pillow, NumPy y SciPy instalados, ejecuta **bash regenerar.sh** desde la carpeta master/. La pista de Santa se recupera del MP4 íntegro de referencia que ya está archivado en cuatro partes en la carpeta anterior. Puede pasarse otro ejemplar idéntico del MP4 fuente como único argumento.
- Después de regenerar el máster, puedes reconstruir la línea de tiempo con **blender -b --factory-startup --python proyecto_capitulo.py** desde la misma carpeta. El guion de planos tiene tiempos y hashes para evitar cortes incompletos y duplicados.
- Los clips de barco, pescadores, llegada, carbón y jarra se conservan aparte para poder cambiar solo la toma indicada. Para rehacer la toma del carbón, usar animar_carbon.py y blender_carbon.py. Para las de barca y redes: animar_puerto.py barco 5.25 y animar_puerto.py redes 6.25, respectivamente. El máster no se publica en redes.

Una revisión por commit; no se crean carpetas por versión. Las revisiones anteriores de esta carpeta están en el historial del repositorio. [Exportaciones de respaldo en GitHub Actions](https://github.com/vsalesa/books/actions/workflows/exportar-c01-master.yml), accesibles tras iniciar sesión mientras no caduquen.
