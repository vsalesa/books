# Audiolibro V5.12 · segunda narración (H · Amplia)

**Grabación completa, con verificación técnica.** H fue la opción elegida tras comparar las tres muestras de apertura. La [primera narración completa](../produccion-v1/ESCUCHAR.md) sigue disponible y no se modifica. El texto sigue fijado a V5.12; no es una actualización editorial del manuscrito.

## Dirección

- Voz Santa, en español, sintetizada localmente. Misma partitura, con pasajes de solo música.
- En la pista 1: título del libro, 5,5 s de música, «Capítulo uno», 1,1 s de música, título del capítulo, 6,3 s de música y primera frase.
- Para los demás capítulos se mantiene la separación entre número y título y la pausa de 6,3 s antes del texto. Entre escenas: 3,3 s de música.
- Dentro del texto: coma 0,16 s cuando articula una frase, punto y coma 0,31 s, dos puntos 0,38 s, punto y seguido 0,52 s, interrogación o exclamación 0,56 s, puntos suspensivos 0,67 s, punto y aparte 0,88 s. La pausa mayor sustituye a la menor cuando coinciden. Ajuste de entonación por frase; no se fuerzan cortes en comas que dejarían un grupo demasiado corto.
- El control de segmentación pasó en las 17 pistas de origen: extrae las locuciones sin cambiar ni omitir palabras. No es una prueba de escucha ni acredita que los MP3 estén listos.

## Reanudación y verificación

Usar el mismo directorio de trabajo de [la primera narración](../produccion-v1/), con sus fuentes `src/`, sus modelos verificados y `score_voice.py`. Copiar aquí los dos scripts de esta carpeta y ejecutar:

```sh
.kok/bin/python verificar_segmentacion_h.py
.kok/bin/python producir_h.py C01 C02
```

El segundo comando acepta cualquier lista de C01–C15, Q16 y Q17. Los resultados se escriben en `out-h/` con SHA-256, duración, pico y marcas de música. Las locuciones se guardan por separado y las pistas ya verificadas se saltan al reanudar. Las soluciones siguen separadas.

## Pistas verificadas

### Relato

- [C01 · Más allá de la puerta](pistas/C01.mp3) (16:03).
- [C02 · Las marcas del taller](pistas/C02.mp3) (22:39).
- [C03 · Dos manos para un cesto](pistas/C03.mp3) (12:29).
- [C04 · El camino roto](pistas/C04.mp3) (16:03).
- [C05 · Lo que otros no ven](pistas/C05.mp3) (12:07).
- [C06 · El día que nos queda](pistas/C06.mp3) (17:09).
- [C07 · Una palabra de más](pistas/C07.mp3) (9:06).
- [C08 · La demostración del siglo](pistas/C08.mp3) (8:00).
- [C09 · Volver a hablar](pistas/C09.mp3) (13:22).
- [C10 · El dibujo que todos entendían](pistas/C10.mp3) (9:37).
- [C11 · Antes de que cierre la feria](pistas/C11.mp3) (8:29).
- [C12 · El primer paso](pistas/C12.mp3) (6:55).
- [C13 · Cuando no sabes qué elegir](pistas/C13.mp3) (14:05).
- [C14 · La entrega](pistas/C14.mp3) (22:10).
- [C15 · Una mesa más grande](pistas/C15.mp3) (13:03).

### Cuaderno (fuera de la reproducción automática)

- [Q16 · Pistas del viaje. Preguntas](pistas/Q16.mp3) (4:06).
- [Q17 · Pistas del viaje. Soluciones](pistas/Q17.mp3) (1:45).

[Escuchar o descargar](ESCUCHAR.md).
