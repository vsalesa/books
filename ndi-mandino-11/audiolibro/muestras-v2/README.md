# Audiolibro · Muestras con título y música

Escucha antes de elegir. Se lee el mismo [pasaje de C01](../muestras-v1/PASAJE.txt) que en la primera comparación. Las tres locuciones de Kokoro están en español y dicen **«El pequeño gran vendedor»** en voz alta. El título se oye a los 3,2 segundos. El motivo instrumental original es el mismo en las tres.

| Opción | Audio | Duración | Interludio sin voz |
|---|---|---:|---|
| A · Dora | [A_Dora_con_musica.mp3](A_Dora_con_musica.mp3) | 60.7 s | 36.6–41.1 s |
| B · Alex | [B_Alex_con_musica.mp3](B_Alex_con_musica.mp3) | 61.6 s | 37.3–41.8 s |
| C · Santa | [C_Santa_con_musica.mp3](C_Santa_con_musica.mp3) | 62.0 s | 37.6–42.1 s |

**Mezcla:** presenta el tema antes de hablar, baja el acompañamiento al entrar la voz y lo deja respirar tras el título, en un interludio narrativo de 4,5 s y al salir. No se lee encima de esos tramos. Se igualó la sonoridad medida de las tres entregas (−21,6 a −21,7 LUFS) para que el volumen no incline la elección. Se confirmó decodificación MP3 y ausencia de recorte. Una preferencia por voz, cadencia y timbre solo se valida al escuchar.

**Música:** [Motivo del viaje](MUSICA_Motivo_del_viaje.mp3), composición instrumental original sintetizada para esta prueba, sin pistas ni grabaciones de terceros. Disponible por separado para la edición larga.

**Fuente:** [generar_mezclas.py](generar_mezclas.py) crea bases y locuciones; usa el pasaje y los modelos indicados en [muestras-v1](../muestras-v1/). La ganancia final para cada muestra está en [CONTROL.json](CONTROL.json); se aplica a la mezcla de salida con `ffmpeg -i ENTRADA -af volume=GANANCIA_dB -c:a libmp3lame -b:a 112k SALIDA`. El control contiene las huellas de los MP3 entregados.

**Tras elegir:** conservar locución del título del libro en la apertura, decir número y título de cada capítulo, y usar pausas musicales en transiciones que lo admitan; no intercalar música en el punto alto de un diálogo. Separar juegos y respuestas del relato. **Audiolibro completo todavía no producido.**
