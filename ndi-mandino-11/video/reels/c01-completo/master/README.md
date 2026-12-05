# C01 · máster del capítulo en cadencia A

**Más allá de la puerta**, capítulo íntegro con Santa H revisada, música, pausas y subtítulos. 20 ilustraciones (12 nuevas respecto del Reel inicial) en 48 planos. Cinco planos tienen actuación o movimiento localizado: el barco y su reflejo, los pescadores que levantan la red, Elian trazando el mapa, Daro y las mulas llegando y el giro de la jarra. Otros planos conservan el dibujo fijo o cambian de encuadre. No se animó cada personaje o elemento de los 16 minutos.

Salida vertical H.264/AAC de 1080 × 1920 a 24 fps. Las ilustraciones tienen resoluciones nativas distintas: el archivo de salida no convierte automáticamente en originales 1080p las imágenes más pequeñas. Edición nueva; la copia ligera y las comparativas previas se conservan.

## Qué descargar

- [Proyecto del capítulo (Blender 4.3.2)](C01_PROYECTO_BLENDER.blend), 48 planos y pista de Santa en una línea de tiempo editable. No descargar solo el proyecto para trabajar: necesita frames/, audio/ y las tomas *_A_HD*.mp4, conservando la estructura.
- [Proyecto Blender de la toma del carbón](CARBON_C01_A.blend) y [hoja de exposiciones](poses_carbon.json): 57 muestras, 132 fotogramas de vídeo. Las muestras intermedias proceden de poses manuales y no son 57 ilustraciones independientes hechas a mano.
- [Planos y tiempos](PLANOS_MASTER.json) · [subtítulos ASS](subtitulos.ass) · [tiempos de locución](timing.json).

## Regenerar el máster sin volver a crear los dibujos

1. Clonar o descargar **el repositorio completo**. Conservar dentro de c01-completo/ las cuatro partes del MP4 del piloto, que aportan la pista estéreo de referencia. El proyecto de Blender incluye además un MP3 listo para editar.
2. Tener **Python 3 y FFmpeg** (incluidos ffprobe, libx264 y libass). Para montarlo no se necesita Blender si las tomas están ya renderizadas.
3. En esta carpeta ejecutar:

       bash regenerar.sh

   Produce C01_MASTER_1080P_SANTA_A.mp4. Las tomas intermedias quedan en hd_shots/, lo que permite reanudar si el montaje se interrumpe. Si se edita una imagen o toma existente, borrar solo su plano intermedio de hd_shots/ (o vaciar esa carpeta si cambia la configuración global).
4. El script comprueba la huella de los fragmentos reconstruidos, decodifica el MP4, verifica que los datos de audio se han copiado sin cambios, y muestra duración y SHA-256. El objetivo es 16:02, 23.095 fotogramas y las dimensiones anteriores. Distintas versiones de FFmpeg/libx264 pueden dar huellas de MP4 distintas con el mismo contenido.

También se puede pasar el MP4 íntegro de referencia explícitamente:

    bash regenerar.sh /ruta/C01_REEL_COMPLETO_SANTA.mp4

No se recodifica el audio. No apuntar a la edición ligera ni a una pista distinta si se quiere esta dirección.

## Rehacer o revisar poses (opcional)

- **Carbón:** con Pillow, NumPy y SciPy, ejecutar **python3 animar_carbon.py** para regenerar dibujos y hoja. Luego ejecutar **blender -b --factory-startup --python blender_carbon.py**. Blender fija las exposiciones y exporta carbon_A_HD_v2.mp4. Borrar poses_carbon_refinadas/ antes si se cambian las poses.
- **Puerto:** **python3 animar_puerto.py barco** y **python3 animar_puerto.py redes**. **Llegada de Daro:** **python3 animar_llegada.py**. Se animan localmente los personajes, objetos o el agua, no el encuadre entero.
- **Jarra:** el [proyecto A/B](../animacion-jarra/comparativa/README.md) contiene la cadencia y los dibujos. Para el plano del máster, componer la secuencia A de 8 exposiciones/s en una pista de 24 fps, manteniendo cada dibujo tres fotogramas, y exportar como jarra_A_HD.mp4.
- **Proyecto del capítulo:** abrir el proyecto ya guardado o regenerarlo con **blender -b --factory-startup --python proyecto_capitulo.py**. Los subtítulos del proyecto son editables; el script de salida usa subtitulos.ass para reproducir los estilos de la entrega.

No se publicó en Facebook ni se utilizaron créditos de vídeo.

[Exportación de respaldo en GitHub Actions](https://github.com/vsalesa/books/actions/workflows/exportar-c01-master.yml): abre la última ejecución correcta y baja el artefacto **C01-master-1080p**. La descarga de Actions puede requerir entrar en GitHub y el artefacto caduca; el proyecto y las fuentes de regeneración permanecen en el repositorio.
