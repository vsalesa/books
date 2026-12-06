# El cuenco volcado · prueba técnica, no arte final

[Previsualizar la lámina](C08_CUENCO.jpg) · [Descargar el original editable OpenRaster](C08_CUENCO.ora) · [Comprobación de apertura y exportación con Krita](https://github.com/vsalesa/books/actions/workflows/verificar-prueba-krita.yml).

Boceto original del capítulo 8: cuenco de madera boca abajo, dos piedras, cordel, manta y sandalia de Elian. Tiene seis capas; cuenco y cordel/piedras están separados del papel y de la sombra. No sustituye una ilustración del montaje.

El patrón de fibra, los lavados y los trazos se construyen en `muestra.py` (Python con NumPy y Pillow; Inkscape convierte los trazos a capas raster). No se emplearon servicios de generación. [CLI-Anything para Krita](https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/skills/cli-anything-krita/SKILL.md) es una interfaz de comandos, no un MCP ni un generador de ilustraciones. Se instaló la CLI en un entorno aislado; en el equipo de trabajo, el arranque interactivo de Krita no tiene pantalla. El flujo de verificación usa Krita real bajo una pantalla virtual en un runner estándar. No se afirma que la CLI haya dibujado los píxeles. GIMP también es una opción para editar el formato OpenRaster.

Para regenerar: en un directorio escribible, instala las dependencias citadas y ejecuta `python muestra.py`. El script genera el ORA y la vista JPEG en el directorio de trabajo.
