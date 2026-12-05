# Elian · manifiesto del borrador ilustrado V1

[PDF A5](BORRADOR_LECTURA_ILUSTRADO_V1.pdf) · 72 páginas · 4.633.613 bytes. Fuentes narrativas y gráficas fijadas en [14fd403](https://github.com/vsalesa/books/tree/14fd4030d375ce2495dc84d0b04329dd809690d1/ndi-mandino-11). Esta versión es de lectura, no de imprenta.

| Capítulo | Fuente del texto | Apertura | Viñeta interior | Juego opcional |
|---|---|---:|---|---|
| C01 | [C01_PILOTO_V2A_1](../manuscrito/C01_PILOTO_V2A_1.md) | [2](../ilustraciones/aperturas/C01_APERTURA_V1.png) |  |  |
| C02 | [C02_REV_F05_V1](../manuscrito/C02_REV_F05_V1.md) | [11](../ilustraciones/aperturas/C02_APERTURA_V1.png) |  | [p. 16](../cuaderno/J01_FALTA_UNO_V1.svg) |
| C03 | [C03_V1](../manuscrito/C03_V1.md) | [17](../ilustraciones/aperturas/C03_APERTURA_V1.png) |  |  |
| C04 | [C04_REV_F05_V1](../manuscrito/C04_REV_F05_V1.md) | [21](../ilustraciones/aperturas/C04_APERTURA_V1.png) |  |  |
| C05 | [C05_V1](../manuscrito/C05_V1.md) | [26](../ilustraciones/aperturas/C05_APERTURA_V1.png) | [p. 27](../ilustraciones/C05_DOS_ARBOLES_V1.png) | [p. 31](../cuaderno/J02_LOS_ARBOLES_V1.svg) |
| C06 | [C06_V1](../manuscrito/C06_V1.md) | [32](../ilustraciones/aperturas/C06_APERTURA_V1.png) |  |  |
| C07 | [C07_V1](../manuscrito/C07_V1.md) | [36](../ilustraciones/aperturas/C07_APERTURA_V1.png) |  |  |
| C08 | [C08_REV_F05_V1](../manuscrito/C08_REV_F05_V1.md) | [40](../ilustraciones/aperturas/C08_APERTURA_V1.png) | [p. 42](../ilustraciones/C08_CUENCO_PRUEBA_V3.png) | [p. 44](../cuaderno/J03_MENUDO_INVENTO_V1.svg) |
| C09 | [C09_V1](../manuscrito/C09_V1.md) | [45](../ilustraciones/aperturas/C09_APERTURA_V1.png) |  |  |
| C10 | [C10_V1](../manuscrito/C10_V1.md) | [49](../ilustraciones/aperturas/C10_APERTURA_V1.png) |  |  |
| C11 | [C11_V1](../manuscrito/C11_V1.md) | [53](../ilustraciones/aperturas/C11_APERTURA_V1.png) |  | [p. 56](../cuaderno/J04_EL_PRIMER_PASO_V1.svg) |
| C12 | [C12_V1](../manuscrito/C12_V1.md) | [57](../ilustraciones/aperturas/C12_APERTURA_V1.png) |  |  |
| C13 | [C13_V1](../manuscrito/C13_V1.md) | [60](../ilustraciones/aperturas/C13_APERTURA_V1.png) |  |  |
| C14 | [C14_REV_F05_V1](../manuscrito/C14_REV_F05_V1.md) | [63](../ilustraciones/aperturas/C14_APERTURA_V1.png) | [p. 66](../ilustraciones/C14_ENTREGA_PRUEBA_V1.png) | [p. 68](../cuaderno/J05_ULTIMA_COMPROBACION_V1.svg) |
| C15 | [C15_V1](../manuscrito/C15_V1.md) | [69](../ilustraciones/aperturas/C15_APERTURA_V1.png) |  |  |

**Posiciones comprobadas:** C05 después de dibujar; C08 antes de levantar el cuenco del suelo; C14 después de «Entonces soltó.». Soluciones en p. 72, separadas del último párrafo de la novela. Los juegos ocupan su propia página, no abren ni cierran escenas.

**Regresiones:** 15 cuerpos de capítulo extraídos del PDF y comparados con las fuentes completas, texto sin pérdida tras normalizar saltos y separadores gráficos. 15 imágenes de apertura y 3 interiores con archivos distintos; 5 láminas vectoriales con texto seleccionable. A5 148 × 210 mm medido en todas las páginas; 25 páginas de control (portadilla, aperturas, viñetas, juegos y soluciones) renderizadas y revisadas. Controles de márgenes de las imágenes y posición de juegos pasados. No se ha impreso ni hecho una prueba externa.

SHA-256 del archivo: `a806cef1fa885edd0800aa81f19d143af38aca9e3de30ad6c64113867ac5af15`.

Para reproducir: [script de composición](render_borrador_a5.py). Colocar los capítulos de la tabla en `man/Cxx.md`, aperturas en `art/Cxx.png`, viñetas en `art/ICxx.png`, láminas en `svg/Cxx.svg` con el capítulo después del que van y las soluciones en `man/solutions.md`. Ejecutar `python render_borrador_a5.py <carpeta> <salida.pdf>` con ReportLab, PyMuPDF, Pillow, Inkscape y Liberation Fonts. No necesita servicios de pago. Genera prueba de posiciones y digest bajo `check/`.
