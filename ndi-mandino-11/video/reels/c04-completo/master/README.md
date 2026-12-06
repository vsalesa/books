# C04 · El camino roto
Capítulo íntegro, listo para revisión. **16:03**, vertical 1080 × 1920, 24 fps, con Santa H, música, pausas y subtítulos de esta edición sonora. 97 planos y 97 originales distintos. No se repite una ilustración en otro momento narrativo; dentro de una toma se sostiene una pose dos o tres fotogramas. El 1080p es el tamaño de salida, no la resolución nativa de todas las láminas.

## Descargar y revisar
- [Copia ligera para móvil](../C04_REEL_COMPLETO_DESCARGA.mp4), con menos detalle que el máster.
- [Respaldo del máster en GitHub Actions](https://github.com/vsalesa/books/actions/workflows/exportar-c04-master.yml). Tras una ejecución exitosa se descarga el artefacto `C04-master-1080p`. Si caduca, quedan estas fuentes.
- [Proyecto Blender](C04_PROYECTO_BLENDER.blend), [planos y huellas](PLANOS_MASTER.json) y [control del máster](CONTROL_MASTER.json).
- Puntos de control: **0:29** Daro detiene al grupo sin acercar la carga al borde. **4:47** Elian cubre la tablilla mientras Mara recoge el paño; a **5:36** deja ver la raya. **15:55** la tablilla está en las rodillas y queda espacio arriba para el molino. El fragmento irregular de cerámica se usa solo para el mapa y no reemplaza el registro.

## Regenerar
1. Descarga el repositorio completo. Los [lotes](originales/INDICE.json) guardan los dibujos seleccionados. La pista se toma del propio repositorio, no se duplica ni se vuelve a sintetizar. `C04_AUDIO=/ruta/C04.mp3` permite usar una copia cuyo SHA-256 sea idéntico.
2. Necesitas Python 3 con NumPy, SciPy y Pillow, FFmpeg con los filtros ass/scale y libx264, y Blender 4.3 con editor de secuencias. En este directorio ejecuta `bash regenerar.sh`; emplea `bash regenerar.sh --solo-video` si no necesitas Blender.
3. El script extrae imágenes a `frames/`, monta y comprueba cinco bloques, usa una única pista continua para el máster y guarda `C04_MASTER_1080P_SANTA_A.mp4` y `C04_PROYECTO_BLENDER.blend`. Las rutas de vídeo y voz en Blender son relativas; los subtítulos se añaden al exportar a partir de las marcas de locución. Tras regenerar, puedes reabrir el proyecto con el control incluido.
4. Si cambias máscaras o curvas en `poses_base.tsv`, ejecuta `python escribir_poses.py` y elimina solo el clip temporal `bloqueN/identificador.mp4` que haya cambiado para que no se use el render anterior. Conserva los lotes de originales coherentes con las imágenes si decides cambiar una lámina.
5. Cada revisión actualiza las mismas rutas en Git. No se crean carpetas por versión.
