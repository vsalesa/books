# Revisión del bodegón: primera vuelta tras la auditoría

[Antes y después, con recortes y prueba con/sin pluma](BODEGON_ESCRITORIO_REVISION.jpg) · [Dibujo en tamaño completo](BODEGON_ESCRITORIO.jpg).
[Auditoría de partida y definición de la muestra](https://github.com/vsalesa/books/blob/2570812174b193323d285f6416c386a62d20871e/escuela-agentes/dibujo/ejemplos/bodegon-escritorio/AUDITORIA_RUBRICA.md).

El orden de corrección sale de la rúbrica: paño, respuesta del latón, aristas de loza y acabado del resto. Se conservaron encuadre, iluminación general, forma en planta del tintero y papel dominante de la vela. No se usó generador de imágenes ni píxeles de la referencia. Para el tintero se ensayó la lectura con y sin pluma. En la versión con pluma el uso se lee de lejos; sin pluma se ve mejor la propia tinta. Se conserva la primera por la lectura en la composición, con la segunda opción reproducible desde el mismo script.

## Cotejo de las mismas hojas

**35,1 → 58,2 % (+23,0 puntos porcentuales)** en las 13 comprobaciones elegidas para las correcciones y controles, con el mismo peso. No es una nueva nota global de las 72 hojas ni un pase de realismo. Es autoevaluación visual por tramos, no una prueba ciega; la muestra está sesgada deliberadamente hacia las partes que se retocaron. Los pesos efectivos reproducen la auditoría anterior: paño 40 % y resto 60 % del grupo Material. El criterio cerámico nuevo no se usa para la comparación retroactiva.

| ID dueño | Peso efectivo | Antes → ahora | Evidencia y límite |
| --- | ---: | --- | --- |
| T-M2b | 0,600 | 0 → 50 % | Aparece tejido en recorte y gira con la cresta principal; no hay un hilo identificable durante todo el descenso. |
| T-M1a | 0,536 | 25 → 50 % | Un pliegue dominante se pierde cerca del canto; un pliegue secundario aún no se explica bien por apoyo. |
| N2d | 0,500 | 25 → 50 % | Se rompe la repetición de la onda común, aunque todavía se leen dos direcciones similares. |
| L4h | 0,420 | 25 → 50 % | El valle y su caída cambian entre el centro y el borde; aún se simplifica la vuelta baja. |
| M3a | 0,480 | 25 → 50 % | El pie del latón ya no es uniformemente mate; fuste y bandeja todavía podrían responder mejor al giro. |
| M3b | 0,480 | 25 → 50 % | Un reflejo corto en el pie sustituye parte de la mancha difusa; la mayoría del acabado sigue suave. |
| L5d | 0,490 | 25 → 50 % | El punto claro del pie se localiza a la derecha y tiene caída desigual; conserva parte de la franja larga anterior. |
| C4a | 0,500 | 25 → 50 % | El reflejo rojizo viene del libro; la contribución azul de la loza es muy tenue a escala final. |
| N1e | 0,600 | 25 → 50 % | Las esquinas y el borde de arriba no forman un polígono tan regular; el frente sigue siendo bastante uniforme. |
| N3b | 0,400 | 50 → 75 % | Se suavizaron dos encuentros entre caras sin borrar el labio ni el cambio de plano. |
| M4d | 0,300 | 25 → 50 % | Unas pérdidas cálidas localizadas separan esmalte de cuerpo; a tamaño final siguen discretas. |
| C1b | 0,500 | 75 → 75 % | Motivos menos uniformes y rojos más localizados, pero el alcance original combinaba dos materiales; sin salto de tramo. |
| F4a | 0,600 | 100 → 100 % | Vela, fuste y base mantienen el eje entre las dos imágenes. |

### Cambios específicos que no inflan esa cifra

- **Tintero:** por P3a/P3c (0,50 nominal por hoja), la punta se mete en el charco y el labio de delante conserva su lugar. Tinta y esmalte tienen brillos separados. En C1b/C3a el color del dibujo bajo el vidrio se rompe por acumulación irregular, no por desenfocar toda la pieza. En N3b se suavizan solo predeterminados cambios de cara. El acabado cerámico tiene ahora su propio perfil CE-M1–M5, y el color del esmalte sus comprobaciones C1–C5 en la rúbrica. No se duplica nota por el mismo brillo.
- **Libro:** N1e 0,60 y N3b 0,40 nominales, evaluación local fuera de la cifra anterior: se redondean algunas puntas de las tapas, se pierde el borde en puntos y se interrumpe el rayado de las hojas. El efecto se ve en recorte; todavía parece un bloque ordenado en el plano general. Se conserva la perspectiva y el apoyo.
- **Entorno:** M2b 0,80 nominal en el perfil general e I2d 0,40 nominal: pasan a verse pequeñas variaciones de madera y cambia el contacto del paño con la mesa; el control sin protagonistas sigue pendiente, no se puntúa.
- **Reflejo del metal:** C4d 0,50 nominal, no evaluado en la primera auditoría, ahora con un control de contribuciones. Con `ESTUDIO_SIN_LIBRO=1` cambia solo el reflejo afectado en la base (5.007 píxeles entre x529–692, y588–653); con `ESTUDIO_SIN_TINTERO=1`, 2.385 píxeles entre x642–737, y599–653. Son diffs de renders PNG sin pérdida, con mismos objetos, luz y pátina; los interruptores desactivan la contribución, no retiran físicamente el objeto. Son evidencia del montaje pintado, no de un cálculo óptico validado. La prueba no se introduce como un aumento de nota antes→después porque no existía evidencia comparable de partida.

**Siguiente prioridad:** más que volver a añadir grano, dar una causa visible al segundo pliegue y hacer que el tejido gire al pasar el canto. En paralelo de diagnóstico, el campo de brillo del fuste necesita más separación de caras. En el libro queda por alterar localmente la sección de sus páginas, no redondear toda la geometría. No doy ninguna de estas zonas por final.

## Reproducción

`python pintar_escritorio.py BODEGON_ESCRITORIO.jpg --pluma`. Sin el flag se reproduce la alternativa sin pluma. Para repetir el control de metal, exportar PNG con los dos interruptores anteriores por separado y comparar contra una salida normal. El archivo publicado se reprodujo byte a byte; los JPG se decodificaron completamente. El comparativo se construye con `python comparar_revision.py anterior.jpg actual.jpg sin_pluma.jpg BODEGON_ESCRITORIO_REVISION.jpg` usando el [archivo de partida](https://raw.githubusercontent.com/vsalesa/books/425d48d976fac45c7d46bc04502f36c422804783/escuela-agentes/dibujo/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg).
