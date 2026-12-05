# Integración de Pistas del viaje · V5.12

El director pidió incorporar los juegos ilustrados al libro. V5.12 conserva como base las páginas 1–116 del [PDF V5.11](../lectura/LECTURA_AMPLIADA_V5_11.pdf) y añade seis páginas A5 de Cuaderno de Elian. Es una sección adicional, no el capítulo 16 ni una prolongación de la última escena. La portada de lectura base y las 15 aperturas permanecen iguales. La escena de Elian con el mapa sigue siendo la última página del relato.

| Página | Lámina y función |
|---:|---|
| 117 | Entrada a «Pistas del viaje», rotulada como extra del libro. |
| 118 | La jarra que sí llega: cuatro jarras dibujadas, tres restricciones, decisión y segunda vuelta. |
| 119 | Tres turnos en el taller: herramientas y tareas, cuatro pistas, casillas de orden y segunda vuelta. |
| 120 | Las dos caras del mapa: dos vistas ilustrativas del barro, tres tarjetas de evidencia y preguntas interpretativas. |
| 121 | Pistas de rescate, opcionales y sin destapar las soluciones. |
| 122 | Soluciones y lecturas posibles en otra vuelta de página. |

**Diseño:** grafito y aguada monocroma sobre papel de aspecto pergamino, ilustraciones originales en mapa de bits a página completa. Se afinó la posición de las preguntas tras revisar los renders para que no cayeran sobre sombras del dibujo. Preguntas y números de página son texto, no SVG ni texto generado en la imagen. El folio se superpone centrado abajo en la misma altura que en el relato. El juego del final no exige formular una moraleja.

**Verificación:** el ensamblado comparó las 116 páginas originales en tamaño, texto e imágenes, incluidos cierres y cinco láminas previas; comprobó coincidencia visual de primera y última página de la historia, 6 fondos a página completa, sus 6 folios y los marcadores. Las páginas añadidas se revisaron renderizadas. El [control de acertijos](CONTROL_CUADERNO_PISTAS_V1.md) y el [ensamblador](../cuaderno/render_pistas_del_viaje_v1.py) verifican que cada acertijo lógico tiene una única solución y que todas sus pistas contribuyen. No hubo prueba con lectores reales ni prueba de imprenta. La figura nativa de las páginas ilustradas ronda 181 ppp a tamaño A5; aumentar el tamaño del JPEG exportado no sustituye un original de imprenta.

**Fuentes:** [consignas](../cuaderno/PISTAS_DEL_VIAJE_V1.md), [soluciones](../cuaderno/SOLUCIONES_PISTAS_DEL_VIAJE_V1.md) y arte en [jarra](../cuaderno/laminas-pistas-v1/jar.jpg), [taller](../cuaderno/laminas-pistas-v1/work.jpg) y [mapa](../cuaderno/laminas-pistas-v1/map.jpg). Render reproducible: `python cuaderno/render_pistas_del_viaje_v1.py lectura/LECTURA_AMPLIADA_V5_11.pdf cuaderno/laminas-pistas-v1 lectura/LECTURA_AMPLIADA_V5_12.pdf`. Si cambia el manuscrito, regenerar el cuerpo y volver a ensamblar el cuaderno, ajustando la etiqueta de versión del ensamblador; los folios se calculan según el nuevo total del relato.

[PDF V5.12, apertura del cuaderno](../lectura/LECTURA_AMPLIADA_V5_12.pdf#page=117) · [control de paginación y huella](../lectura/CONTROL_AMPLIADO_V5_12.json). No se cambian notas literarias ni gates.
