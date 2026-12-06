# C08 · La demostración del siglo
Versión completa: 53 ilustraciones distintas, voz Santa H y subtítulos sincronizados.

## Descargar y revisar
- [Copia ligera para móvil](../C08_REEL_COMPLETO_DESCARGA.mp4), con menos detalle que el máster.
- [Máster 1080p en la Release canónica](https://github.com/vsalesa/books/releases/download/elian-video-masters/C08_MASTER_1080P_SANTA_A.mp4). Los originales y el proyecto Blender quedan en este directorio. El informe de control distingue la huella de la exportación local; GitHub verifica la huella de su propia exportación antes de darla por archivada.
- [Proyecto Blender](C08_PROYECTO_BLENDER.blend), [planos y huellas](PLANOS_MASTER.json) y [control del máster](CONTROL_MASTER.json).
- Puntos de control: en **2:27** el cuenco resbala y tira del cordel; en **2:40** empieza a rodar una piedra y en **2:50** el cuenco llega a la sandalia. Desde **4:22** el trapo cambia el apoyo del pie. En **5:16** se ve pasar el bulto de una carga a la otra. **6:14** Elian reconoce que Mara le mostró la huella. En el cierre quedan las dos piedras al borde del camino.

[Fotogramas de control de cuatro movimientos](COTEJO_MOMENTOS.jpg) · [Subtítulos de Santa H](SUBTITULOS_SANTA_H.srt).

## Regenerar
1. Descarga el repositorio completo. Los [lotes](originales/INDICE.json) guardan los dibujos seleccionados. Se usa la pista existente, no se duplica ni se resintetiza. `C08_AUDIO=/ruta/C08.mp3` permite usar una copia cuyo SHA-256 sea idéntico.
2. Necesitas Python 3 con NumPy, SciPy y Pillow, FFmpeg con los filtros ass/scale y libx264, y Blender 4.3 con editor de secuencias. Ejecuta `bash regenerar.sh` en este directorio. Con `--solo-video` se omite Blender.
3. Los originales se extraen a `frames/`. El script monta y comprueba tres bloques y exporta `C08_MASTER_1080P_SANTA_A.mp4` con una única pista continua. Las rutas de vídeo y voz en `C08_PROYECTO_BLENDER.blend` son relativas; los subtítulos se añaden al exportar a partir de las marcas de locución.
4. Si cambias máscaras o curvas en `poses_base.tsv`, ejecuta `python escribir_poses.py` antes de regenerar. El montaje invalida automáticamente el clip cuando cambia su fotograma de origen, el guion de animación, la trayectoria o la duración. Conserva los lotes de originales coherentes con las imágenes si decides cambiar una lámina.
5. Cada revisión actualiza las mismas rutas en Git. No se crean carpetas por versión.
