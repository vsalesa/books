# Reel de capítulo completo · C01: Más allá de la puerta

Versión vertical del **capítulo 1 íntegro**, no un avance. Es una pieza de la serie en la que cada vídeo corresponde a un capítulo del audiolibro. No se ha subido a Facebook ni a otras redes.

- **Narración:** Santa, edición H · Amplia con la frase corregida. Se incluyen título, todas las escenas, pausas, música y final del capítulo. [Capítulo de audio fuente](https://raw.githubusercontent.com/vsalesa/books/766749c06deec0a93ace69a0332601c881494c8d/ndi-mandino-11/audiolibro/produccion-v2/pistas/C01.mp3).
- **Imagen:** ocho ilustraciones en grafito y aguada. Se reutilizan las cuatro del [piloto](../c01-piloto/README.md) y se incorporan cuatro nuevas: revisión de las jarras, el pan de Mara, el examen de la pieza dudosa y la tablilla ante Salma.
- **Movimiento:** desplazamiento, cambio de profundidad de encuadre y paso de vista general a detalle según la escena. Es vídeo ilustrado con cámara animada, no filmación ni actuación de personajes animados.
- **Subtítulos:** se generan de la partitura de locución original, con las pausas respetadas. [Tiempos de la pista](timing.json) y [planos](planos.json).

## Para continuar la serie

Para cada capítulo, partir de la pista H íntegra. Localizar los cambios de escena y, dentro de cada una, ilustrar al menos un objeto o gesto con consecuencias. Mantener el diseño infantil de Elian y Mara, el grafito con aguada y la voz de Santa. Montar y revisar un vídeo por capítulo, sin añadir narración que adelante el capítulo siguiente.

Para regenerar C01, reunir `frames/p01.jpg` … `frames/p04.jpg` desde el piloto y las cuatro imágenes nuevas de esta carpeta. Ejecutar `python montar_completo.py /ruta/al/C01.mp3` (FFmpeg con libass y Pillow). Se conservan el montaje y las marcas de subtítulos.

## Montaje vigente del capítulo

**76 planos y 76 ilustraciones de origen distintas**, sin volver a una lámina usada en otro tramo ni repetir la misma toma en bucle. [Máster de alta calidad, proyecto Blender y regeneración](master/README.md) · [MP4 de descarga ligero, en la misma ruta de GitHub](C01_REEL_COMPLETO_DESCARGA.mp4). Versiones anteriores en el historial.

## Máster de alta calidad (primera prueba, referencia histórica)

[Proyecto Blender, dibujos y regeneración](master/README.md): 20 ilustraciones, cinco planos animados y 1080 × 1920. Las copias ligeras siguen siendo pruebas separadas.

## Comparación de cadencia

[Capítulo 1 completo A/B, dos cadencias](comparativa-ab/README.md). Saltar a 5:35 para ver el giro de la jarra. El resto del montaje sigue siendo el piloto largo.

## Descargar en un solo archivo

**[MP4 ligero directamente en GitHub](C01_REEL_COMPLETO_DESCARGA.mp4)**: usa la revisión vigente de 76 planos. No depende de Pages. La copia de comparación anterior está en el historial.

[Prueba de animación por poses](animacion-jarra/README.md) (plano suelto, aún no insertado) · [Plan de los 15 capítulos](../PLAN_SERIE_CAPITULOS.md).

### Original de mayor resolución

[MP4 completo en GitHub Pages](https://vsalesa.github.io/books/audiolibros/reels/C01_REEL_COMPLETO_SANTA.mp4) (versión original, 16:02, sin recomprimir).

## MP4 archivado en GitHub

El MP4 completo se entregó en ChatGPT. Aquí sus cuatro fragmentos binarios se recomponen **sin volver a codificar**. Descárgalos juntos:

- [Fragmento 1](C01_REEL_COMPLETO_SANTA.mp4.part01)
- [Fragmento 2](C01_REEL_COMPLETO_SANTA.mp4.part02)
- [Fragmento 3](C01_REEL_COMPLETO_SANTA.mp4.part03)
- [Fragmento 4](C01_REEL_COMPLETO_SANTA.mp4.part04)

`cat C01_REEL_COMPLETO_SANTA.mp4.part0[1-4] > C01_REEL_COMPLETO_SANTA.mp4`

**Control de entrega:** 16:02, 720 × 1280, 24 fps, H.264 + AAC; 27 planos a partir de ocho ilustraciones. Decodificación completa, subtítulos revisados en puntos de comprobación y coincidencia de la pista de audio con el capítulo corregido en seis muestras, incluido el cierre. SHA-256 `ce89fdfe73a1394a064ba0ba236c5c5ae4c4b4e48e505b71a542d9d3198e7a49`.

[Propuesta de ampliación visual a 26 ilustraciones distintas](AMPLIACION_VISUAL.md). La propuesta no está incorporada en esta prueba.
