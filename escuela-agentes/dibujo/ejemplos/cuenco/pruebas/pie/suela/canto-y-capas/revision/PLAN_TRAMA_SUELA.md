# Microestudio de trama bajo la suela

**Antes de pintar.** Se usa el punto 7 de [análisis previo](../../../../../documentacion/ANALISIS_PREVIO_CUENCO.md) y el filtro de [plan de técnicas](../../../../../../../es/skills/copiar-por-observacion/PLAN_TECNICAS.md). El objetivo no es rehacer pliegues, sino sustituir el patrón demasiado regular en un pequeño parche de manta. El original bajo la suela alterna tramos compactos y hilos que apenas se ven; las marcas de la cara que se levanta se curvan y se abren. En la base, el patrón repetido se parece a una cremallera aun donde la luz o el giro deberían romperlo. En la [pieza de lana del Met 90.5.159](https://www.metmuseum.org/art/collection/search/443645) se observan dos direcciones y variación local de la visibilidad de los hilos. Es una pieza plana: no aporta información sobre nuestro relieve, época, iluminación ni motivos. No se calcan píxeles de ninguna fuente.

**Técnica que se trae:** dos familias de trazos breves siguiendo el giro, con espacios que no se repiten; aplastar la separación y bajar el contraste donde el tejido se hunde. Atenuar primero solo la frecuencia del rayado heredado. Comparar a igual ancho, mirar también en miniatura. Quedan fijos la luz amplia, el perfil, la transparencia, la suela, las piedras, el cordel, los flecos y todo el suelo. La gravilla se revisa aparte: escala y agrupaciones primero, después sombras de contacto, sin copiar el patrón de la manta.

## Resultado

La primera pasada se llevó la repetición, pero dejó una mancha blanda. Se recuperó definición con menos trazos, algunos más largos y oscuros, sin reforzar el valle ni apagar el claro. La segunda deja ver fibras discontinuas y menos efecto de cremallera en el recorte; todavía se leen como fibras sueltas más que como hilos entrelazados. La trama del original forma grupos que doblan juntos en la cresta: próximo problema a resolver, no resuelto aquí. No se integra al máster.

Verificación: 20.285 píxeles visibles cambiados entre x942–1215 y y378–527; percentil 95 de diferencia 19/255; a escala de valores amplios (suavizado sigma 6 px), desviación máxima 0,71/255. Alfa idéntico. Rehacer con Python, Pillow, NumPy y SciPy: `python pruebas/pie/suela/canto-y-capas/scripts/estudio_trama_bajo_suela.py base.ora --reference original.png --out trama`, a partir del montaje fijado en `30e1717b7d28f7c264270852b6bb8d246e3332ad`. En el original y la prueba se recorta la zona equivalente y se escala sin estirar. La referencia secundaria solo se observó; ninguna fuente entra en el render.

## Estado de las demás pasadas

Los pliegues se conservan como prueba artística, no como copia fiel ni como edición del libro. La gravilla está en los puntos 8–10 del análisis previo: el montaje ya tiene un primer ensayo; falta agrupar tamaños y densidades alrededor del borde y dar contacto a las piedras antes de añadir más grano. Se revisará en otra pasada, con la manta congelada.
