# Dirección del audiolibro · Elegir las pausas de apertura

Voz C · Santa, misma música original y mismo [pasaje de 100 palabras](PASAJE.txt) en las tres tomas. Las locuciones y las pausas dentro del texto no cambian de una opción a otra. Solo cambian las dos pausas grandes de la entrada.

| Toma | Tras el título del libro | Entre número y título del capítulo | Antes de «Aún no había salido el sol» | Comienza el texto |
|---|---:|---:|---:|---:|
| [F · Apertura contenida](F_Apertura_contendida.mp3) | 4 s | 1.1 s | 4.2 s | 17.13 s |
| [G · Apertura con aire](G_Apertura_con_aire.mp3) | 4.5 s | 1.1 s | 5 s | 18.43 s |
| [H · Apertura amplia](H_Apertura_amplia.mp3) | 5.5 s | 1.1 s | 6.3 s | 20.73 s |

**Escucha comparada:** basta escuchar los primeros 21 segundos. El número «Capítulo uno» y «Más allá de la puerta» son locuciones distintas. La pausa inmediatamente anterior al relato es la más larga en las tres. Durante esas pausas se oye música sin voz.

## Escala de puntuación de la toma

| Signo o corte | Pausa añadida |
|---|---:|
| Coma | 0,16 s |
| Punto y coma | 0,31 s |
| Dos puntos | 0,38 s |
| Punto y seguido | 0,52 s |
| Interrogación o exclamación | 0,56 s, con inflexión antes de cerrar |
| Puntos suspensivos | 0,67 s |
| Punto y aparte | 0,88 s |

Si un signo termina el párrafo se usa la pausa de párrafo y no se acumula con la pausa de la última oración. Los tiempos se ajustarán al sentido de la frase al extender el tratamiento; no son una norma de pronunciación. La muestra sirve en particular para comprobar comas, puntos seguidos y punto y aparte. No contiene punto y coma; queda definido en el perfil y el código, no se introduce artificialmente en el texto de Elian.

Tres MP3 comprobados, con la misma sonoridad medida de −21,2 LUFS y pico −3,8 dBTP. Se fijó un recorte idéntico al terminar el segundo párrafo. Las pausas son añadidas entre locuciones y pueden sumarse al final de aire natural de la voz. [Perfil](PERFIL_PAUSAS.json) · [control con marcas y huellas](CONTROL.json) · [render](elegir_apertura.py). Ejecutar el script desde el directorio de producción de audio, con el modelo y [los scripts previos](../produccion-v1/README.md).

**Pendiente:** elegir F, G o H. El [audiolibro completo ya guardado](../produccion-v1/ESCUCHAR.md) se conserva intacto.
