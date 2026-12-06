# C05 · Lo que otros no ven
Capítulo íntegro, listo para revisión. **12:06**, vertical 1080 × 1920, 24 fps, con Santa H, música, pausas y subtítulos de esta edición sonora. 81 planos y 81 originales distintos. No se repite una ilustración en otro momento narrativo; dentro de una toma se sostiene una pose dos o tres fotogramas. El 1080p es el tamaño de salida, no la resolución nativa de todas las láminas.

## Descargar y revisar
- [Copia ligera para móvil](../C05_REEL_COMPLETO_DESCARGA.mp4), con menos detalle que el máster.
- [Respaldo del máster en GitHub Actions](https://github.com/vsalesa/books/actions/workflows/exportar-c05-master.yml). Tras una ejecución exitosa se descarga el artefacto `C05-master-1080p`. Si caduca, quedan estas fuentes.
- [Proyecto Blender](C05_PROYECTO_BLENDER.blend), [planos y huellas](PLANOS_MASTER.json) y [control del máster](CONTROL_MASTER.json).
- Puntos de control: **0:44** aparecen separados el árbol cercano entero y el de atrás partido; a **1:27** el cercano oculta parte del otro desde la piedra de Salma, y a **2:23** se vuelven a separar desde el primer lado. Son tres dibujos nuevos, no un paneo ni un recorte reciclado. **10:30** Elian acerca el pan al muchacho que sigue con el cordero. El dibujo que entrega a Daro al cierre está en el reverso de un fragmento irregular de cerámica, no en la tablilla de encargos.

## Regenerar
1. Descarga el repositorio completo. Los [lotes](originales/INDICE.json) guardan los dibujos seleccionados. La pista se toma del propio repositorio, no se duplica ni se vuelve a sintetizar. `C05_AUDIO=/ruta/C05.mp3` permite usar una copia cuyo SHA-256 sea idéntico.
2. Necesitas Python 3 con NumPy, SciPy y Pillow, FFmpeg con los filtros ass/scale y libx264, y Blender 4.3 con editor de secuencias. En este directorio ejecuta `bash regenerar.sh`; emplea `bash regenerar.sh --solo-video` si no necesitas Blender.
3. El script extrae imágenes a `frames/`, monta y comprueba tres bloques, usa una única pista continua para el máster y guarda `C05_MASTER_1080P_SANTA_A.mp4` y `C05_PROYECTO_BLENDER.blend`. Las rutas de vídeo y voz en Blender son relativas; los subtítulos se añaden al exportar a partir de las marcas de locución. Tras regenerar, puedes reabrir el proyecto con el control incluido.
4. Si cambias máscaras o curvas en `poses_base.tsv`, ejecuta `python escribir_poses.py` y elimina solo el clip temporal `bloqueN/identificador.mp4` que haya cambiado para que no se use el render anterior. Conserva los lotes de originales coherentes con las imágenes si decides cambiar una lámina.
5. Cada revisión actualiza las mismas rutas en Git. No se crean carpetas por versión.
