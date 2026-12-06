# C07 · Una palabra de más
Capítulo íntegro, listo para revisión. **9:06**, vertical 1080 × 1920, 24 fps, con Santa H, música, pausas, subtítulos y 52 ilustraciones distintas sin reutilizar una toma en otra escena. El 1080p describe el tamaño de salida.

## Descargar y revisar
- [Copia ligera para móvil](../C07_REEL_COMPLETO_DESCARGA.mp4), con menos detalle que el máster.
- [Respaldo del máster en GitHub Actions](https://github.com/vsalesa/books/actions/workflows/exportar-c07-master.yml). Tras una ejecución exitosa se descarga el artefacto `C07-master-1080p`. Si caduca, quedan estas fuentes.
- [Proyecto Blender](C07_PROYECTO_BLENDER.blend), [planos y huellas](PLANOS_MASTER.json) y [control del máster](CONTROL_MASTER.json).
- Puntos de control: desde **0:12**, el brocal bajo y la cuerda explican el lugar; **2:12**, Elian no da el nombre del taller; **3:51**, el mensajero explica a quién transmitió el primer aviso; **6:17**, Elian se defiende a costa de Mara; **8:55**, ella cambia el cesto de brazo y pasa al otro lado de Salma.

## Regenerar
1. Descarga el repositorio completo. Los [lotes](originales/INDICE.json) guardan los dibujos seleccionados. Se usa la pista existente, no se duplica ni se resintetiza. `C07_AUDIO=/ruta/C07.mp3` permite usar una copia cuyo SHA-256 sea idéntico.
2. Necesitas Python 3 con NumPy, SciPy y Pillow, FFmpeg con los filtros ass/scale y libx264, y Blender 4.3 con editor de secuencias. Ejecuta `bash regenerar.sh` en este directorio. Con `--solo-video` se omite Blender.
3. Los originales se extraen a `frames/`. El script monta y comprueba tres bloques y exporta `C07_MASTER_1080P_SANTA_A.mp4` con una única pista continua. Las rutas de vídeo y voz en `C07_PROYECTO_BLENDER.blend` son relativas; los subtítulos se añaden al exportar a partir de las marcas de locución.
4. Si cambias máscaras o curvas en `poses_base.tsv`, ejecuta `python escribir_poses.py` antes de regenerar. El montaje invalida automáticamente el clip cuando cambia su fotograma de origen, el guion de animación, la trayectoria o la duración. Conserva los lotes de originales coherentes con las imágenes si decides cambiar una lámina.
5. Cada revisión actualiza las mismas rutas en Git. No se crean carpetas por versión.
