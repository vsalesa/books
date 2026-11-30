# CUANTO MEJOR, PEOR — REV02.8 · EPUB corregido

**Fecha:** 2026-11-30  
**Estado:** EPUB3 validado estructuralmente, pendiente de última comprobación en Kindle Previewer.

## Problema detectado

La edición REV02.7 separaba la galería de personajes en **11 documentos XHTML** y además imponía un salto de página `page-break-before:always` a cada galería. En algunos lectores estos dos mecanismos se sumaban, dejando páginas en blanco o con un exceso de espacio vacío.

## Corrección REV02.8
- Las 11 secciones se han reunido en **un único documento XHTML fluido**.
- Se han eliminado los saltos de página forzados de la galería.
- Los **42 retratos** y sus nombres se mantienen, en el mismo orden y asociados a las mismas descripciones.
- Las ilustraciones se muestran con tamaño proporcional limitado, descripción debajo y sin cortes entre imagen y pie.
- El índice mantiene «Galería de personajes» y enlaces internos a los **11 grupos temáticos**.
- Se han retirado los 10 documentos duplicados del manifiesto y del orden de lectura, reduciéndose las entradas del spine de 32 a 22.
- Se ha asignado un nuevo identificador EPUB para evitar la reutilización de la maquetación antigua por caché de lectores.
- **No se ha cambiado ningún texto o imagen fuera de la galería.**

## Archivo de entrega

`CUANTO_MEJOR_PEOR_REV02_8_KINDLE_PERSONAJES_COMPACTOS.epub`

- Tamaño: **8.962.113 bytes**
- SHA-256: `4e967f113d1403ce8f5f92d0f28c22fc42400a19e7723bd025dd2f6afc8d5f59`
- **El archivo EPUB binario se entregó en el chat como adjunto descargable, pero no está alojado en GitHub.** No confundir este registro con una copia binaria del eBook.

## Validación efectuada
- Integridad ZIP: correcta.
- `mimetype` primera entrada sin compresión.
- OPF, navegación y XHTML se pueden analizar como XML.
- Referencias manifiesto/spine y recursos de imagen coherentes.
- Los 42 retratos y 11 grupos se preservan exactamente.
- Comparación binaria: todos los textos narrativos, imágenes y documentos no pertenecientes a la galería son idénticos a REV02.7.
- Prueba de paginación aproximada a 6 × 8 pulgadas mediante WeasyPrint: **19 páginas con contenido, 0 páginas completamente vacías**. Esta prueba **no sustituye** Kindle Previewer ni garantiza idéntica paginación en todos los dispositivos.

## Pendiente antes de KDP
1. Abrir **REV02.8** como libro nuevo en Kindle Previewer (o eliminar la copia previa del lector para evitar caché).
2. Revisar la galería en vista móvil y con letra ampliada.
3. Cotejar el manuscrito del PDF origen con la última edición Canva REV02.7.
4. Subir a KDP la REV02.8 en sustitución de la REV02.7, pero no publicar hasta finalizar los controles.

**Histórico:** conservar REV02.7 como respaldo, sin sobrescribirla.
