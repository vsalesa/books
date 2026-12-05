# C02 · Las marcas del taller
Capítulo íntegro, listo para revisión. **22:39**, vertical 1080 × 1920, 24 fps, con Santa H y sus pausas y música. 128 planos y 128 originales distintos. No se repiten dibujos en otros puntos de la historia: se mantiene una pose varios fotogramas para la exposición A dentro de la toma. El 1080p es el tamaño de salida, no la resolución nativa de todas las láminas.

## Descargar y revisar
- [Copia ligera para móvil](../C02_REEL_COMPLETO_DESCARGA.mp4) con menos detalle, no es el máster.
- [Respaldo del máster en GitHub Actions](https://github.com/vsalesa/books/actions/workflows/exportar-c02-master.yml). El resultado de cada ejecución exitosa se descarga como artefacto `C02-master-1080p`. Si caduca, se puede regenerar con las fuentes de este directorio.
- [Blender editable](C02_PROYECTO_BLENDER.blend), [planos y huellas](PLANOS_MASTER.json) y [control del máster](CONTROL_MASTER.json).
- Puntos útiles al revisar la actuación: **0:27**, las manos levantan el cuenco; **4:48**, Daro arrastra el cesto vacío; **6:08**, Mara borra parte del carbón; **16:09**, el palillo entra en el nudo. Se trabajan zonas y contactos, no el movimiento de todo el cuadro. En el cierre las sandalias apuntan hacia la calle y Elian aún no sale.

## Regenerar
1. Descarga el repositorio completo. Los [lotes](originales/INDICE.json) guardan los dibujos seleccionados. El guion de planos, las exposiciones y los tiempos de locución están en este directorio. La pista se toma del propio repositorio, no se duplica ni se vuelve a sintetizar.
2. Necesitas Python 3 con NumPy, SciPy y Pillow; FFmpeg con los filtros ass/scale y libx264; Blender 4.3 con editor de secuencias. Desde este directorio lanza `bash regenerar.sh`. Puedes fijar `C02_AUDIO=/ruta/C02.mp3`; si no coincide el SHA-256, el script se detiene.
3. Los lotes se despliegan en `frames/`. El script monta y comprueba cuatro bloques, concatena el vídeo, monta una sola pista de audio continua, genera `C02_MASTER_1080P_SANTA_A.mp4` y guarda `C02_PROYECTO_BLENDER.blend`. Usa `bash regenerar.sh --solo-video` si no necesitas Blender. El proyecto permite editar vídeo/audio con rutas relativas; los subtítulos se colocan al exportar a partir de las marcas de locución.
4. Si cambias una lámina o gesto, elimina solo su clip temporal `bloqueN/identificador.mp4` antes de montar otra vez para que no se reutilice el render anterior. Raster, máscaras y guion son fuentes; el empaquetado no requiere acceder al generador de imágenes.
5. Cada revisión cambia las mismas rutas en Git. No se crea una carpeta por versión ni se sube una copia de la pista fuente.
