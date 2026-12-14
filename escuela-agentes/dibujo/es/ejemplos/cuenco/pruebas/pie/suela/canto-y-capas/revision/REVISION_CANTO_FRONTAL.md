# Revisión del canto frontal de la suela

## Espesor y fibras 491–493

**13 dic., tanda 14:00 Madrid.** [Original encima al 50 %, control y pie entero](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_ESPESOR_FIBRAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_suela_espesor_fibras.py). Ejecutar `python ruta/al/estudio_suela_espesor_fibras.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` desde el directorio preparado con `pie-correas` en `4f57b0b1adb2705c058fe21d83fca9f68dc51c63`.

El RAG recuperó dos ensayos anteriores, donde el mismo brillo recorría todo el canto. El recorte del control 452 confirma dos bandas de espesor regular y una costura blanca dominante. En el original se alternan zonas comprimidas, muescas y fibras largas; la línea clara se pierde en varios tramos. Esta tanda solo toca la cara bajo el pespunte. No incorpora píxeles de la referencia.

- [x] **Zonas no intervenidas:** cero píxeles cambiados fuera de la máscara. Costura, dedos, correas y perfil exterior conservados.
- [ ] **491, planos de distinto espesor:** separa valores localmente, pero mantiene una banda paralela al pespunte a escala del pie. L5c (0,59 nominal).
- [ ] **492, desgaste intermitente:** se insinúan variaciones en el recorte, sin cambiar la geometría aparente del canto. M4a (0,50 nominal).
- [ ] **493, fibras agrupadas:** aparecen algunos filamentos en el recorte, pero el ribete blanco se impone al reducir. M1c (0,80 nominal).
- [ ] **Siguiente:** probar primero dos interrupciones bien ancladas en el brillo de la costura, alternando raíz y punto visible. Mantener el número de puntadas y no añadir más fibras hasta que el relieve se lea a tamaño del pie.

Pesos efectivos sin determinar. Conservar 452; notas, máster y correas sin cambios.

## Brillo del pespunte 494–496

**13 dic., tanda 14:30 Madrid.** [Original encima al 50 %, control y pie entero](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_PESPUNTE_TRAMOS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_pespunte_por_tramos.py). Ejecutar `python ruta/al/estudio_pespunte_por_tramos.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` desde el directorio preparado con `pie-correas` en `984a9a9dcdd9f83bd09dfdc5eacd1120f2a1b92e`.

El RAG devolvió la prueba pendiente y la ficha vigente. El original y el control muestran que el hilo no es el único problema: hay una línea clara continua en el cuero que conecta las puntadas. En esta tanda se protegen el perfil y las coordenadas del cosido. Se atenúa solo el brillo en dos tramos sin superponer material de referencia.

- [x] **Zonas protegidas:** ninguna diferencia fuera de la máscara. Dedos, correas y perfil exterior conservados.
- [ ] **494, reducción de picos:** bajan algunos claros, pero la línea bajo las puntadas sigue uniendo todo el frente. L5c (0,59 nominal).
- [ ] **495, claros alternos y raíces:** la diferencia se pierde al reducir; el hilo no adquiere espesor convincente. L2g (0,45 nominal).
- [ ] **496, reducir hilo y línea vecina en los mismos tramos:** cambio más visible en el recorte, insuficiente en el conjunto. M2d (0,80 nominal), sin doble penalización con L5c.
- [ ] **Siguiente:** después de dos tandas sin mejora en el conjunto, dejar abierto el canto y volver al cuero de A en una sola zona. No cambiar el recorrido ni reabrir C.

Pesos efectivos sin determinar. Conservar 452; notas y máster sin cambios. El cotejo 491–493 fue compartido a las 14:06 Madrid, por petición de estado.

## Grano bajo el pespunte de la suela 512–514

**13 dic., tanda 18:30 Madrid.** [Recorte, superposición y pie entero](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_GRANO_CONTACTO_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_grano_canto_suela.py). Ejecutar desde el directorio preparado con pie-correas, con las mismas entradas que 491–493.

Los poros agrupados con un labio claro breve dan textura en el recorte, pero el relieve del original es alargado y las marcas se entrelazan. En el pie entero el grano se pierde o se lee como manchas oscuras; las bandas y el pespunte siguen dominando. Se conserva 452.

- [x] **Protegido:** sin cambios fuera de la máscara. Pespunte, perfil, dedos y correas quedan intactos.
- [ ] **512:** los poros solos se leen en el recorte. M1c (0,80 nominal).
- [ ] **513:** los grupos pequeños dan relieve, pero sus labios claros desaparecen al reducir. L2g (0,45 nominal).
- [ ] **514:** con más intensidad parecen manchas y no cuero comprimido. M4a (0,50 nominal); sin doble penalización.

Siguiente: probar unos pocos grupos oblicuos de fibras comprimidas con intervalos más lisos, en vez de subir el contraste del poro. B y el resto de correas se mantienen intactas. Sin pesos efectivos asignados. No cambian notas ni máster.

## Fibras comprimidas en el canto frontal 515–517

**13 dic., tanda 19:00 Madrid.** [Recorte, superposición y pie entero](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_FIBRAS_COMPRIMIDAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_fibras_comprimidas_suela.py). Ejecutar desde el directorio preparado con pie-correas, con las mismas entradas que 491–493.

Los grupos oblicuos de fibras evitan las manchas oscuras de 514. En el pie entero, incluso la prueba más intensa sigue leyéndose como bandas paralelas regulares, no como el canto irregular y estratificado del original. Se conserva 452.

- [x] **Protegido:** cero cambios fuera de máscara; pespunte, perfil de la suela, dedos y correas intactos.
- [ ] **515:** el relieve de fibras aislado se pierde en el pie entero. M1c (0,80 nominal).
- [ ] **516:** la compresión hace visibles pequeños cortes en el recorte, no en el pie entero. L2g (0,45 nominal).
- [ ] **517:** el relieve más ancho refuerza las bandas regulares en vez de romper su continuidad. L5c (0,59 nominal); sin doble penalización.

Tras dos enfoques sin mejora en el pie entero, dejar la suela abierta y rotar a un tramo visible del cosido de la correa A, sin modificar su silueta de cuero ni C. Sin pesos efectivos asignados. No cambian notas ni máster.

## Capas desfasadas en el canto frontal 560–562

**14 dic., tanda 03:00 Madrid.** Desfasar las capas rompe el paralelismo al ampliar, pero el pie entero conserva la banda uniforme. En 560 y 562 el remuestreo llega a arrastrar claros bajo el pespunte. Se conserva 452.

[Capas desfasadas en el canto frontal 560–562](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_CAPAS_DESFASADAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_suela_capas_desfasadas.py).

- [x] **Verificado:** cambian 1.026, 937 y 1.333 píxeles dentro de la máscara interior. La línea del pespunte y el contorno externo no se mueven.
- [ ] **560, descartado:** la capa superior arrastra claros debajo de las puntadas y se lee como un ribete ondulado.
- [ ] **561, descartado:** la variación inferior no cambia la lectura del pie entero.
- [ ] **562, descartado:** el desfase de las dos capas conserva el efecto de bandas y arrastra el ribete.
- [ ] **Pendiente:** separar las interrupciones de la capa inferior del pespunte también en el área de muestreo, no solo en la máscara de salida.

Rúbrica v2: L5c (0,59 nominal), dónde se endurece, suaviza o pierde el borde; M4a (0,50), desgaste situado por causa. Sin doble penalización, pesos efectivos, cambios de nota ni máster.

Preparar el grupo pie-correas en un directorio externo vacío, fijando `1759b928d653696117aa530c56f79a05c228507f`.

    python /path/to/estudio_suela_capas_desfasadas.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Pérdidas de borde en la capa baja 563–565

**14 dic., tanda 03:30 Madrid.** Las pérdidas de borde ya no arrastran los blancos de la costura, pero apenas rompen las bandas en el pie entero. No se incorpora ninguna variante; se conserva 452.

[Pérdidas de borde en la capa baja 563–565](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_BORDES_PERDIDOS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_suela_bordes_perdidos.py).

- [x] **Verificado:** cambian 299, 430 y 454 píxeles dentro de la capa baja. El muestreo y la salida excluyen la costura; el contorno queda intacto.
- [ ] **563, descartado:** las dos pérdidas son casi imperceptibles al reducir.
- [ ] **564, descartado:** la tercera interrupción no rompe la lectura de banda continua.
- [ ] **565, descartado:** una pérdida más intensa suaviza el canto en el recorte, sin recuperar el aspecto irregular del original.
- [ ] **Pendiente:** dejar el canto abierto; no seguir aumentando el difuminado sobre las mismas bandas.

Rúbrica v2: L5c (0,59 nominal), borde firme, suave o perdido; M4a (0,50), correspondencia del desgaste con su causa. Sin doble penalización, cálculo de pesos efectivos ni cambio de nota o máster.

Preparar el grupo pie-correas en un directorio externo vacío, fijando `d3429077f9bd7c660ab6ea4fd2443cf39ff05a66`.

    python /path/to/estudio_suela_bordes_perdidos.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
