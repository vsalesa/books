# Lectura V5.16 · El pequeño gran vendedor

[**PDF de lectura A5, 122 páginas**](LECTURA_AMPLIADA_V5_16.pdf) · [control de verificación](CONTROL_AMPLIADO_V5_16.json) · [balance de cierre](../editorial/CIERRE_CORTE_V5_16.md).

Integra las fuentes de la revisión de línea y los recortes de ritmo C11–C13. Se conservan las 116 páginas de lectura, los cinco juegos intercalados, los seis extras del Cuaderno de Elian y las 29 colocaciones de arte con sus mismas coordenadas. Las cinco páginas de juego y las seis páginas del cuaderno se conservaron de la prueba anterior sin cambios. C15 no se reescribió; la última página del relato coincide visualmente con V5.15. Esta edición de lectura no es una prueba de imprenta.

## Fuentes de esta compilación

- [C01](../manuscrito/C01_EMOCION_V3_1.md) · `C01_EMOCION_V3_1.md`
- [C02](../manuscrito/C02_LAS_BOLSAS_V5_2.md) · `C02_LAS_BOLSAS_V5_2.md`
- [C03](../manuscrito/C03_EMOCION_V3_2.md) · `C03_EMOCION_V3_2.md`
- [C04](../manuscrito/C04_DECISION_V4_2.md) · `C04_DECISION_V4_2.md`
- [C05](../manuscrito/C05_REFUGIO_V3_2.md) · `C05_REFUGIO_V3_2.md`
- [C06](../manuscrito/C06_NOCHE_V4_4.md) · `C06_NOCHE_V4_4.md`
- [C07](../manuscrito/C07_EMOCION_V3_2_1.md) · `C07_EMOCION_V3_2_1.md`
- [C08](../manuscrito/C08_CONSECUENCIA_V4_2.md) · `C08_CONSECUENCIA_V4_2.md`
- [C09](../manuscrito/C09_CONSECUENCIA_V5_3.md) · `C09_CONSECUENCIA_V5_3.md`
- [C10](../manuscrito/C10_LA_OFERTA_V4.md) · `C10_LA_OFERTA_V4.md`
- [C11](../manuscrito/C11_EMOCION_V4_2.md) · `C11_EMOCION_V4_2.md`
- [C12](../manuscrito/C12_EMOCION_V3_5.md) · `C12_EMOCION_V3_5.md`
- [C13](../manuscrito/C13_LA_ESPERA_V4_4.md) · `C13_LA_ESPERA_V4_4.md`
- [C14](../manuscrito/C14_DECISION_V5_6.md) · `C14_DECISION_V5_6.md`
- [C15](../manuscrito/C15_EMOCION_V5_2.md) · `C15_EMOCION_V5_2.md`

### Reproducción

- Base verificable: [PDF V5.15](https://raw.githubusercontent.com/vsalesa/books/aabc4f9143b2378ba695d9d482e81aa1040428d5/ndi-mandino-11/lectura/LECTURA_AMPLIADA_V5_15.pdf), SHA-256 `dfd1c74ddf666d6390ab707de6f9f4bf21ae72c89f187b1f97bcad246c288925`.
- En un directorio de trabajo `D`, copiar las fuentes del [mapa TSV](FUENTES_AMPLIADO_V5_16.tsv) a `D/man/C01.md` a `D/man/C15.md`. Ejecutar **python recuperar_arte_v5_15.py D V5_15.pdf** para extraer las colocaciones de arte en JPEG del PDF de base y montar el banco de juegos.
- Con PyMuPDF, ReportLab, Pillow y las fuentes Liberation disponibles, ejecutar **python render_lectura_ampliada_v5_16.py D core.pdf**. Si es necesario, especificar la ruta de Liberation con BOOKS_FONT_DIR.
- Ejecutar **python ensamblar_cuaderno_v5_16.py V5_15.pdf core.pdf LECTURA_AMPLIADA_V5_16.pdf**. Los cinco juegos se sustituyen por sus páginas originales en las mismas posiciones, y se verifica que C15, el cuaderno y todo el arte coincidan. El render de cuerpo comprueba el texto de los quince capítulos frente al manuscrito.

Prosa y arte verificados como prueba A5. La edición de audio H se conserva por separado; no se vuelve a locutar en esta tanda.
