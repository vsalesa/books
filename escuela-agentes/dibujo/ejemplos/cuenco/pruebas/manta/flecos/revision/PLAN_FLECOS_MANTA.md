# Flecos · de líneas finas a mechones

**Antes de dibujar.** Recorte anterior izquierdo. El original muestra grupos torcidos y ladeados, raíces que salen de la trama, puntas dobles, fibras claras por encima de otras oscuras y sombra corta en la tierra. No son líneas del mismo largo ni un cepillo con dientes. En la base las puntas se leen demasiado finas y separadas. Del [plan previo](../../../../../../es/skills/copiar-por-observacion/PLAN_TECNICAS.md) traer la secuencia silueta→valores→textura, y del [análisis](../../../../documentacion/ANALISIS_PREVIO_CUENCO.md) el punto de agrupación de flecos: construir primero un mechón que se lea a tamaño de salida, dar continuidad a su raíz y separar el contacto y las fibras. Mantener el cuerpo de la manta, suelo, sombras de la manta, gravilla y todos los objetos sin repintar. Probar solo un tramo corto; ninguna referencia entra en el render.

**Resultado:** se descartó la primera vuelta, demasiado vertical como un cepillo. La segunda ladea y curva los mechones hacia afuera, solapa algunos y reserva luz en hebras individuales. Las raíces aún necesitan entrelazarse con la trama y el aspecto sigue más uniforme que el original. Cambiaron 11.017 píxeles visibles dentro de x100–424, y434–559. El montaje y el libro permanecen intactos. Regenerar las tres capas (manta local, flecos y contacto) con `python estudio_flecos_detalle.py base.ora --reference original.png --out prueba`. Base fijada en `30e1717b7d28f7c264270852b6bb8d246e3332ad`; dependencias Pillow, NumPy y SciPy.

## Segunda pasada · longitud y entramado de los flecos

En el recorte original, la parte que sale del borde es más larga que en la primera prueba: las hebras tienen tiempo de cruzarse dentro de cada mechón, algunas giran como un hilo retorcido y las puntas se abren. No alargar el patrón de líneas paralelas. **Orden:** fijar raíces en el tejido, agrupar hebras largas con giros de fases y separaciones diferentes, reservar claros solo donde cada hebra pasa por encima y separar sus sombras. No se repinta la trama del paño, la gravilla ni la composición.

**Resultado:** se probó una trama más densa, pero oscurecía el mechón entero. La versión conservada usa largos base de 21–37 px en vez de 11–24, giros con distintas fases, claros reservados para las hebras de delante y puntas separadas. Aún hay demasiado contraste entre unos grupos y otros, y falta una transición más natural de las raíces hacia la trama. No se integra. En el ensayo final cambiaron 12.969 píxeles respecto al montaje de partida, dentro de x92–424 / y433–564.

Para regenerar la comparativa exacta, usar la versión anterior del mismo script como entrada del panel central:
```sh
git show abb0b894e15351c240c182c1cb263d3fc0ede783:escuela-agentes/dibujo/estudio_flecos_detalle.py > flecos_previo.py
python estudio_flecos_detalle.py base.ora --reference original.png --before-script flecos_previo.py --out prueba
```

## Tercera pasada · anclaje y tejido en el borde

**Plan antes de pintar:** en el original hay oscuridades concentradas junto al nacimiento y debajo de los grupos que se juntan. El suelo no recibe una aureola uniforme. Encima del borde, bultos pequeños y desplazados marcan cruces del tejido: los claros están interrumpidos y los huecos cambian de dirección con la caída. En nuestro estudio la raíz se pierde en un gris uniforme aunque la hebra esté dibujada.

1. De [plan de técnicas](../../../../../../es/skills/copiar-por-observacion/PLAN_TECNICAS.md), traer la separación entre la sombra corta de contacto y la caída más suave. Usar los mechones existentes como máscara, abrir huecos y mantener las hebras idénticas. 
2. Del [microestudio bajo la suela](../../../pie/suela/canto-y-capas/revision/PLAN_TRAMA_SUELA.md), traer dos direcciones y el control contra el rayado periódico. Esta vez no son fibras sueltas: probar cruces alternos de hilos en el borde, compresión y desplazamientos con la forma. Sombra y flecos ya quedan fijos.
3. Inspeccionar a igual tamaño, original al lado: si se dibuja un contorno negro o una cuadricula uniforme, bajar selectivamente esas zonas. El resto del paño y el suelo quedan fuera.

**Resultado:** el primer refuerzo oscurecía también las puntas y juntaba los grupos en manchas. Se conservó la pasada con sombra más concentrada en la raíz y una caída suave. Con los cruces alternos en B, la zona sale del gris plano; a esta escala todavía se ve un patrón demasiado regular y los giros del original son más complejos. No se integra. Entre el antes y A cambian 10.726 píxeles visibles (P95 de diferencia 44,3/255); entre A y B cambian otros 13.977 (P95 19/255). Las hebras son idénticas entre etapas; la segunda prueba conserva la opacidad de la manta y la sombra de A.

Regenerar desde la misma base fijada, con los scripts de flecos y cuenco de este directorio disponibles: `python estudio_flecos_contacto_trama.py base.ora --reference original.png --out prueba`. La referencia solo aparece a la izquierda; no se mezcla con la pintura.
