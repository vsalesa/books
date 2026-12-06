# El cuenco volcado · prueba técnica, no arte final

[Previsualizar la lámina](C08_CUENCO.jpg) · [Descargar el original editable OpenRaster](C08_CUENCO.ora) · [Comprobación de apertura y exportación con Krita](https://github.com/vsalesa/books/actions/workflows/verificar-prueba-krita.yml).

Boceto original del capítulo 8: cuenco de madera boca abajo, dos piedras, cordel, manta y sandalia de Elian. Tiene seis capas; cuenco y cordel/piedras están separados del papel y de la sombra. No sustituye una ilustración del montaje.

El patrón de fibra, los lavados y los trazos se construyen en `muestra.py` (Python con NumPy y Pillow; Inkscape convierte los trazos a capas raster). No se emplearon servicios de generación. [CLI-Anything para Krita](https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/skills/cli-anything-krita/SKILL.md) es una interfaz de comandos, no un MCP ni un generador de ilustraciones. Se instaló la CLI en un entorno aislado; en el equipo de trabajo, el arranque interactivo de Krita no tiene pantalla. El flujo de verificación usa Krita real bajo una pantalla virtual en un runner estándar. No se afirma que la CLI haya dibujado los píxeles. GIMP también es una opción para editar el formato OpenRaster.

Para regenerar: en un directorio escribible, instala las dependencias citadas y ejecuta `python muestra.py`. El script genera el ORA y la vista JPEG en el directorio de trabajo.

## Continuación de la prueba

- [PNG a pincel nativo de GIMP](PINCEL_GIMP_C08.png) y [original editable XCF](PINCEL_GIMP_C08.xcf). La primera pasada prueba las pinceladas desde un lienzo vacío; la segunda añade trama de la manta, veta dentro del volumen y sombra de contacto. Ambas quedan en el historial Git de las mismas rutas. [Script](pincel_gimp.py) y [ejecución verificada](https://github.com/vsalesa/books/actions/runs/47627133851). Siguen siendo bocetos técnicos: no alcanzan todavía la densidad de grafito ni la credibilidad de las texturas del original.
- [Prueba de presión de Krita](https://github.com/vsalesa/books/actions/workflows/presion-krita-c08.yml): tres trazos comparables (presión baja, alta y rampa), más curvas del cuenco. El flujo mide masa óptica, no calidad de ilustración. [Script](presion_krita.py).
- [Receta de generación local sin cuota](generar_local.sh): dos pasadas con Stable Diffusion 1.5, una desde texto y otra a partir del cuenco original dibujado en la primera prueba nativa de GIMP. La referencia de estilo no se usa como entrada ni se calca. Los pesos públicos no se incluyen en el repositorio. La receta no es certificación de que el modelo, su salida o el acabado ya hayan superado la prueba.

**Criterio visual antes de tocar el vídeo:** cotejar [la referencia generada](../../../../ilustraciones/C08_CUENCO_PRUEBA_V1.png) por trama del grafito, separación de materiales (madera, cordel, manta, piedra), sombra de contacto y plausibilidad del vuelco. Esa prueba de referencia no está aprobada para insertarse en el libro. Como controles de familia, usar las láminas de [grafito y aguada ya aceptadas](../../../../ilustraciones/INVENTARIO.md). Nada de este directorio se considera arte final de C08.

[Aprendizajes observados y criterios de aceptación](APRENDIZAJES.md).
