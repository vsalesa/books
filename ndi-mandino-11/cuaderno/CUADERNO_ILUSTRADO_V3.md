# Cuaderno de Elian V3 · cinco retos visuales

[Abrir el cuaderno A5](CUADERNO_ILUSTRADO_V3_RETOS_DE_ELIAN.pdf) · Cinco láminas originales sobre pergamino, arte de grafito y aguada, soluciones aparte. Sustituye la propuesta de ejercicios V2 en la próxima maqueta; el PDF narrativo anterior no se modifica. No requiere conocer el capítulo, material adicional ni escribir. El dibujo presenta la situación y la consigna define cómo leerla; las pistas necesarias están todas en la misma lámina. No hay respuestas basadas en adivinar lo que pensó el autor.

| Reto | Qué hay que deducir | Dónde encaja |
|---|---|---|
| Las cuatro marcas | Ordenar las cuatro marcas mediante cuatro restricciones. Sustituye el conteo de manos y soles. | C02, al salir del taller |
| ¿Dónde estaba Mara? | Cambiar de punto de vista y cruzar las posiciones relativas del árbol y la roca. | C05, después de ver dos árboles desde lugares distintos |
| Dos balanzas | Encadenar un equilibrio y un peso desigual para comparar dos piezas que no se pesan solas. | C08, después de probar una idea |
| Once minutos | Comparar rutas completas, pasar por el molino y no usar el puente cerrado. | C11, después de decidir qué verificar |
| El recibo que falta | Deducir qué pedido queda sin recibo, asignando tres comprobantes incompletos sin reutilizar un pedido. | C14, después de las entregas |

## Investigación y decisión

- [NRICH, A Mixed-Up Clock](https://nrich.maths.org/problems/mixed-clock-0): encadenar pistas en vez de contar un símbolo aislado. Tomamos el tipo de razonamiento, no su reloj ni su texto.
- [NRICH, A Numbered Route](https://nrich.maths.org/problems/numbered-route): comparar caminos que cumplen varias restricciones en el tramo de 7 a 11 años. Nuestro mapa y los tiempos son propios.
- [NRICH, Number Balance](https://nrich.maths.org/problems/number-balance?tab=help): usar los platos para razonar sobre relaciones, no como decoración. Las dos pesadas y las piezas de la lámina son propias.
- [ThinkFun, juegos de lógica de un jugador](https://www.thinkfun.com/en-US/thinkfun/products/single-player-logic-games): alternativa de tableros con restricciones. No se trasladan tableros ni niveles. Los descarté para este primer cuaderno porque mover muchas piezas mentalmente es menos legible en una sola página.
- [Nikoli, Slitherlink](https://www.nikoli.co.jp/en/puzzles/slitherlink/): ejemplo de deducción por reglas locales. Se descarta aquí para mantener una entrada rápida y evitar que el cuaderno parezca una recopilación de pasatiempos ajenos a la historia.

## Control de la prueba

Comprobé que los cuatro problemas combinatorios tienen una sola salida y que la comparación de las dos balanzas tiene siempre el mismo resultado. [Resultados](CONTROL_RETOS_V3.json). Se volvieron a leer la consigna y la imagen juntas y se inspeccionaron las seis páginas renderizadas. Dificultad editorial propuesta: 2–5 minutos por reto, no probada con lectores reales.

[Composición de láminas](render_retos_v3.py), sin SVG. Para regenerar usar C02, C05 y C11 V1 de aperturas como `C02.png`, `C05.png`, `C11.png`, más C08 V2 como `C08_NINOS.png` y C14 V2 como `C14_NINOS.png`.
