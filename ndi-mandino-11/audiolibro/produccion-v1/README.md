# Producción con la voz C · Santa

**Decisión de dirección:** Víctor eligió la voz C · Santa, código de Kokoro `em_santa`, después de comparar las [muestras con título y música](../muestras-v2/README.md). Se mantiene el corte [V5.12](../../lectura/LECTURA_AMPLIADA_V5_12.pdf), fijado en [20dcd3b](https://github.com/vsalesa/books/tree/20dcd3ba9d1fc2f7fe24d8bfc4052ce467cdc11a/ndi-mandino-11). No se sustituye el texto por cortes posteriores mientras se produce esta edición sonora.

- Quince pistas de relato (`C01`–`C15`). Título del libro hablado en la primera, número y nombre de capítulo al entrar en todas. Sin dramatización ni diálogo añadido.
- Música original de cuerdas pulsadas y motivo de aire: baja bajo la voz y respira sola al entrar, entre escenas y al salir. No se lee encima de las pausas marcadas.
- `Q16` adapta al oído los tres retos nuevos del [cuaderno](../../cuaderno/PISTAS_DEL_VIAJE_V1.md); `Q17` tiene solo el solucionario. Los cinco retos visuales anteriores remiten al PDF porque dependen de ver la lámina. No se anuncian soluciones dentro de la novela.
- **Estado de este corte:** dos capítulos verificados y guardados en GitHub. Todavía no es un audiolibro completo. [Índice de descarga](ESCUCHAR.md).

## Reproducción del montaje

Con Python 3.12 y FFmpeg, ejecutar `bash preparar.sh` desde una copia de esta carpeta. El guion descarga prosa en GitHub del corte fijado y modelos de la distribución pública de Kokoro ONNX; no envía texto a un proveedor de voz. Usa `.kok/bin/python producir.py C01 C02 … C15 Q16 Q17`. Se puede poner varios lotes en paralelo si hay memoria; reanudar solo IDs que no tengan pareja MP3/JSON con huella válida. El render conserva cada locución por su huella en checkpoints; permite continuar dentro de un capítulo si se corta la sesión. Los resultados se guardan en `out/`. Para los dispositivos móviles, publicar el índice y los MP3 por pista, no un único archivo adjunto de tres horas.

Control pendiente: recorte, pausas sin voz y con música, orden del texto, verificación de archivo descargable y duración final de cada pista. Bloqueo de pronunciación subjetiva o escucha por público: separar de las comprobaciones automatizadas. No publicación comercial.
