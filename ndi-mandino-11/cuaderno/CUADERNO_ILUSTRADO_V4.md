# Cuaderno de Elian V4 · cinco juegos de astucia

[Cuaderno completo A5](CUADERNO_ILUSTRADO_V4.pdf) · Láminas originales de grafito y aguada sobre pergamino, no SVG. La consigna está en la misma página. No hace falta haber leído el libro, recortar, escribir o consultar otra parte. Las soluciones van separadas. Ilustraciones en borrador, pendientes de lectura externa.

- C02 · [Los tres bultos](laminas-v4/C02.jpg)
- C05 · [Lo que ve Mara](laminas-v4/C05.jpg)
- C08 · [La trampa de la balanza](laminas-v4/C08.jpg)
- C11 · [El cruce en el barro](laminas-v4/C11.jpg)
- C14 · [Cuatro encargos en la feria](laminas-v4/C14.jpg)

## De dónde salen las mecánicas

- [Sherlock Express, Blue Orange](https://blueorangegames.eu/en/games/sherlock-express/): descartar por pistas. En vez de cartas de sospechosos, dos escenas originales: seleccionar bultos por cruces, columnas y sellos; repartir jarras usando los encargos de otros compradores.
- [Eye View, NRICH / University of Cambridge](https://nrich.maths.org/problems/eye-view): cambiar de punto de vista. Aquí tres niños observan un árbol y una roca dentro del mismo círculo.
- [Number Balance, NRICH / University of Cambridge](https://nrich.maths.org/problems/number-balance?tab=help): equilibrio como pista; el reto original obliga a combinar dos pesadas antes de responder, no a mirar solo el lado que baja.
- [Oxford University Museum of Natural History, cruce de rastros](https://oxford.shorthandstories.com/behind-the-scenes-at-oxfordshires-dinosaur-highway/): reconstruir el orden de dos rastros por su intersección. Se cambia al barro del camino y se pregunta, además, qué no permite afirmar el dibujo.

No se trasladan arte, tableros ni acertijos de las fuentes. Se verificaron los indicios visibles (p. ej. pezuña, no casco de mula) y la impresión A5; se enumeraron las combinaciones de bultos y jarras con resultado único. La comparación de pesadas se probó por sustitución; el punto de vista y el cruce se resolvieron sobre el arte final. No hubo prueba con un lector de 11 años. [Datos](JUEGOS_V4.json) y [script](render_retos_v4.py): preparar una carpeta `laminas` con los originales JPG y `juegos.json` con los datos. El script produce el cuaderno y el PDF de cinco láminas para insertar en el libro.
