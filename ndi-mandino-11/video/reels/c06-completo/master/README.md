# C06 · El día que nos queda
Capítulo íntegro, listo para revisión. **17:09**, vertical 1080 × 1920, 24 fps, con Santa H, música, pausas y subtítulos de esta edición sonora. 103 planos y 103 originales distintos; las poses de aguada se sostienen dos o tres fotogramas dentro de una toma. El 1080p describe el tamaño de salida, no la resolución nativa del dibujo.

## Descargar y revisar
- [Copia ligera para móvil](../C06_REEL_COMPLETO_DESCARGA.mp4), con menos detalle que el máster.
- [Respaldo del máster en GitHub Actions](https://github.com/vsalesa/books/actions/workflows/exportar-c06-master.yml). Tras una ejecución exitosa se descarga el artefacto `C06-master-1080p`. Si caduca, quedan estas fuentes.
- [Proyecto Blender](C06_PROYECTO_BLENDER.blend), [planos y huellas](PLANOS_MASTER.json) y [control del máster](CONTROL_MASTER.json).
- Puntos de control: **0:22** cuatro panes en el paño en un corte del narrador, no desde los ojos de Elian; **4:22** una gota cae del tapón y no de una raja; **7:04** dos palmadas de Mara sin efectos agregados a la pista; **9:07** tres monedas, una perforada; **12:51** llegan dos cabras, solo la pequeña con cencerro; y al cierre Elian mantiene derecho el pellejo con la mano por debajo.

## Regenerar
1. Descarga el repositorio completo. Los [lotes](originales/INDICE.json) guardan los dibujos seleccionados. Se usa la pista existente, no se duplica ni se resintetiza. `C06_AUDIO=/ruta/C06.mp3` permite usar una copia cuyo SHA-256 sea idéntico.
2. En Linux, macOS o WSL, necesitas Python 3 con NumPy, SciPy y Pillow, FFmpeg con los filtros ass/scale y libx264, y Blender 4.3 con editor de secuencias. Ejecuta `bash regenerar.sh` en este directorio. Con `--solo-video` se omite Blender.
3. Los originales se extraen a `frames/`. El script monta y comprueba cinco bloques y exporta `C06_MASTER_1080P_SANTA_A.mp4` con una única pista continua. Las rutas de vídeo y voz en `C06_PROYECTO_BLENDER.blend` son relativas; los subtítulos se añaden al exportar a partir de las marcas de locución.
4. Si cambias máscaras o curvas en `poses_base.tsv`, ejecuta `python escribir_poses.py` antes de regenerar. El montaje invalida automáticamente el clip cuando cambia su fotograma de origen, el guion de animación, la trayectoria o la duración. Conserva los lotes de originales coherentes con las imágenes si decides cambiar una lámina.
5. Cada revisión actualiza las mismas rutas en Git. No se crean carpetas por versión.
