# Manta: valores generales y trama del pliegue bajo la cuerda

**Antes de pintar.** Separar la corrección del valor general de la del contraste: la referencia se lee más oscura y sus luces de tela no parecen blancos aislados. Oscurecer solo el fondo del pliegue repetiría el error: las luces artificiales destacarían más. Observar manchas de tela sin objetos en el recorte de la lazada, y comprobar en escena completa. No se repinta la cuerda, las piedras, el cuenco ni el suelo.

1. De [plan de técnicas](../../skills/copiar-por-observacion/PLAN_TECNICAS.md) y [veladura](../../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md), traer el trabajo por masas: bajar claros y medias tintas antes de tocar el dibujo de la fibra; conservar una caída legible y la opacidad. Comprobar la luminosidad y el contraste de valores amplios en las mismas muestras de la versión de trabajo.
2. De [trama bajo la suela](PLAN_TRAMA_SUELA.md) y [pliegue bajo la cuerda](PLAN_PLIEGUE_BAJO_CUERDA.md), traer dos familias de hilos con cambios de dirección y separación según el relieve. Hacer que en la luz de cada cruce apenas sobresalga la hebra. Ensayar solo el paño en la lazada, sin variar otra vez el tono general. Ningún píxel de la referencia entra en la pintura.

**Resultado:** se descartó la primera bajada de valores porque dejaba la manta demasiado oscura y plana frente al original. En la segunda, tres muestras aproximadas de tela en torno a la lazada se leen en medianas de gris 207/208/204 antes, 184/185/183 en A; en el original, 189/181/185. No representa una igualdad fotométrica ni de contraste local: el original conserva cambios de relieve y textura más variados. La trama de B se distingue y mantiene las medianas de A a menos de 0,2/255 de diferencia, pero no resuelve los giros del tejido ni la transición al borde. A y B no se integran al montaje. Alfa idéntico; cambia solo la capa Manta. A afecta a 200.060 píxeles visibles y B a 34.451 frente a A.

**Regla de trabajo:** si la referencia es más oscura y menos brillante, corregir la escala de valores antes de acentuar sombras. Recuperar definición con cruces cortos y localizados, no con blancos. No forzar que todas las zonas tengan el mismo contraste.

Regenerar desde el montaje fijado en `30e1717b7d28f7c264270852b6bb8d246e3332ad` y la capa `MANTA_PLIEGUE_BAJO_CUERDA_CAPA.png` de `a8135e396619a3e52c8dd9e53e98e897715e1d73`: `python pruebas/manta/trama-y-grano/scripts/estudio_manta_valores_y_trama.py base.ora --prior manta-previa.png --reference original.png --out prueba`.

[Continuación: puntas más suaves y grano de lana](PLAN_MANTA_PUNTAS_Y_GRANO.md). No asumir que una trama matemática coincide con el tejido: comparar cuerpo, escala, orientación y acabado de los hilos en el recorte.
