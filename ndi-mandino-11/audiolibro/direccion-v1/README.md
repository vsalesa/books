# Prueba A/B/C de dirección · apertura de El pequeño gran vendedor

Se conserva la voz C · Santa, el motivo original y el mismo fragmento de C01 (191 palabras) de la edición sonora V5.12. La edición completa previa permanece disponible y no se reemplaza hasta decidir el tratamiento. [Pasaje de la prueba](PASAJE.txt).

| Toma | Después del título del libro | Después del título del capítulo | Empieza el texto | Lectura |
|---|---:|---:|---:|---|
| [A · Pausa actual](A_Pausa_actual.mp3) | 2,05 s | 1 s | 10,47 s | Misma locución de la edición ya entregada; corte de prueba. |
| [B · Pausa más amplia](B_Pausa_mas_amplia.mp3) | 4 s | 3 s | 14,42 s | Conserva las mismas locuciones de A: solo cambia el espacio antes de la primera frase. |
| [C · Pausa y entonación](C_Pausa_y_entonacion.mp3) | 4 s | 3 s | 14,42 s | Conserva la apertura de B y trabaja la puntuación del texto, con velocidad por frase e inflexión de la pregunta de Mara. |

La prueba C no aplica el mismo silencio a todas las comas: usa pausas breves en la enumeración, una separación más clara en el inciso «probablemente» y una caída suave en «también». En la pregunta final se ensaya una subida moderada, sin convertir a Mara en otra voz. No se modifican palabras. A y B reutilizan los mismos fragmentos de voz. C conserva el mismo título, voz y transiciones, pero el pasaje dura 7,63 segundos más que en B. Sonoridad semejante (−21,2 a −21,4 LUFS), los tres MP3 decodificados y sin clipping; la naturalidad debe juzgarse al escuchar. [Control con tiempos y huellas](CONTROL.json).

Reproducción: correr [probar_apertura.py](probar_apertura.py) desde el directorio de producción de [V5.12](../produccion-v1/README.md), con sus fuentes, modelo y partitura. Para C, FFmpeg necesita el filtro `rubberband`. No se ha remitido manuscrito a otro servicio. No se modificó el audiolibro completo ni la novela.
