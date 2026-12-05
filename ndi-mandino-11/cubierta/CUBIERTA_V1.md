# Cubierta V1 · El pequeño gran vendedor

- [Portada frontal A5](PORTADA_FRONTAL_A5_V1.pdf), para revisar el diseño.
- [Cubierta desplegada KDP](CUBIERTA_KDP_PRUEBA_180P_V1.pdf), **prueba de tapa blanda**, no archivo final. Una sola página: contraportada, lomo y portada continua.
- [Ilustración original de cubierta](ARTE_CUBIERTA_V1.jpg). Elian y Mara conservan la edad y silueta de sus retratos de trabajo. El tiesto y la tablilla anuncian la historia sin revelar el desenlace.
- [Script ajustable](render_cubierta.py) y [control de medidas](CONTROL_CUBIERTA_V1.json). Generar en una carpeta con el JPG, Pillow, ReportLab y Liberation: `python render_cubierta.py . --pages 180 --paper white`.

**Geometría de prueba:** tamaño de corte personalizado 148 × 210 mm; interior B/N sobre papel blanco como hipótesis, 180 páginas pares como valor de cálculo, no el recuento final. Sangrado exterior 3,175 mm, lomo 10,296 mm, cubierta 312,646 × 216,350 mm. Tipos incrustados; texto del lomo alejado de los pliegues; sin ISBN inventado ni texto en el espacio del código. Calcular de nuevo con el número de páginas reconocido por KDP y el papel elegido. Si se conservan aguadas sepia o color en el interior impreso, confirmar opción de color antes del cálculo final.

**Pendiente de imprenta:** el arte de esta prueba tiene ~122 ppp nativos al tamaño de la cubierta; el requisito de Amazon es 300 ppp. Conseguir un máster con resolución suficiente y cotejarlo con plantilla y previsualizador; remuestrear el JPG no recupera detalle. Este documento no certifica una publicación ni se ha subido a Amazon. El interior de lectura tampoco incluye aún el sangrado de producción necesario para las ilustraciones a página completa.

Fuentes: [tamaños y opciones de impresión](https://kdp.amazon.com/en_US/help/topic/G201834180), [cubiertas de tapa blanda](https://kdp.amazon.com/es_ES/help/topic/G201953020), [calculadora y plantilla oficial](https://kdp.amazon.com/es_ES/cover-templates) y [códigos de barras](https://kdp.amazon.com/es_ES/help/topic/G5HDYGP4BXLX4RUW).
