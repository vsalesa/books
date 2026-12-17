# 1009 · Diez planos separados

17 dic., 13:00 Madrid · Diez planos separados 1009 · 7 cotejos desde la 1002 mostrada a las 19:45 (56 desde la lámina 953).

Una sola salida, diez cambios distintos, 1453 píxeles desde 1008. Se usaron perfiles continuos por cara y una interpolación local de piel para D5, no desplazamientos ni píxeles copiados del original. Prevuelo: diez máscaras disjuntas; sin cambios en el núcleo D5, el retorno C3, el canto exterior C4 ni los controles del canto A5 y la diagonal B. Los píxeles rojos se comparan con 1008.

Mejoran las diez sondas elegidas, pero el pie entero aún no recupera los apoyos B4 y D4 ni el volumen del nudo. 1009 no se adopta; 992 retenida, máster intacto.

[A1–D5](REVISION_1008.md#revisión-de-los-18-puntos)

- (corrección) **A1** · Recupera contraste local; el arco completo aún se lee plano.
- (corrección) **A3** · Sube el flanco derecho, sin recuperar toda la separación.
- (corrección) **A4** · Reduce el ribete terminal; queda la curva oscura dominante.
- (corrección) **A5** · Separa mejor la pestaña en recorte; el apoyo sigue corto.
- (corrección) **B4** · La sonda central se acerca al original; no cierra el apoyo completo.
- (corrección) **C2** · La pendiente cambia al signo correcto sin llegar a la referencia.
- (corrección) **C3** · Vuelve un frente claro parcial; el nudo entero sigue blando.
- (corrección) **C4** · Sube el plano interior; no se ha movido la silueta.
- (corrección) **D4** · La caída hacia el canto se lee mejor en recorte, no en conjunto.
- (corrección) **D5** · Se atenúa el resalte de piel sin tocar el núcleo de la sombra.

Las sondas Y′ son comprobaciones dirigidas, no una nota ni diez repeticiones. No se cierran casillas. Prioridad: inspeccionar los empalmes completos por caras; no repetir los mismos ajustes de contraste. Archivo: 2/100 pruebas nuevas.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1009_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1009_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1009.csv) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1009.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_planos_1009.py) · [Medición / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_cotejo_1009.py)


## Continuidad de los apoyos B4 y D4

17 dic / Dec 17 · 13:30 Madrid. 34 estaciones sobre el registro vigente, Y′ suavizado con σ=1,1 px. El CSV conserva extremos pegados al límite para descartarlos, no los trata como contorno físico. P5a (apoyo, peso nominal 0,40) y L5c (arista tonal, 0,59); sin subir nota. Dos candidatas nuevas, sin repintar ni tocar el máster. 992 retenida, 1009 no adoptada, archivo 2/100.

- **B4 (corrección):** en x1206 y x1208 el máximo sigue en y352 como en el original; no debe moverse ni subir otra vez. Lo que no acompaña es la caída hacia el receptor: −20/−18 niveles en 1009 frente a −39/−44. Separar el plano receptor en esas estaciones. En x1210–1218 las ventanas de la copia tocan un límite, así que no hay ancla homologable para extender la corrección ni acortar la diagonal.
- **D4 (corrección):** en x1261–1269 los máximos están dentro de ventana y a no más de 1 px de la referencia. Aun así, la caída hasta el receptor es solo −4 a −11 niveles en 1009 frente a −30 a −58. Acotar una cara receptora en ese tramo distal sin mover el reborde; x1257–1259 sirve de control intacto. Los máximos de entrada recortados no demuestran un segundo borde.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredores_b4_d4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_corredores_b4_d4.py)


## Empalme del frente C3 y entrada a C4

17 dic / Dec 17 · 14:00 Madrid. 16 secciones por imagen, Y′ suavizado con σ=0,8 sobre el mismo registro. Son recorridos de señales, no dos bordes para medir anchura. F1b (curva, nominal 1,10), P3c (oclusiones, 0,50), L5c (arista tonal, 0,59); sin subir nota. 992 retenida, 1009 no adoptada, máster y archivo intactos (2/100).

- **C3 (corrección):** en y234–238, la separación entre los dos máximos es de 7/7/6 px en el original y 9/7/7 px en 1009. El máximo frontal va hacia dentro 1/2/1 px; el retorno llega tarde 3/2/2 px. Hacer converger ambos tramos hacia el control y240, donde el retorno coincide en x1239. No repetir el realce del frente de 1009; tampoco interpolar hasta y244 pasando por y242, donde el valle toca el límite.
- **C4 (corrección):** la vuelta cambia qué mitad concentra el ascenso. En el enlace x1258→1260, el segundo ascenso del original crece de +21 a +34 niveles, mientras la copia salta de −1 a +39. Resolver la continuidad en esa entrada, no repetir la corrección interior de x1264–1266. Mantener el tramo x1268–1272 como control excluido, y no tocar el canto exterior.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalme_c3_c4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_empalme_c3_c4.py)


## Entradas de A1 y A3

17 dic / Dec 17 · 14:30 Madrid. Y′ con suavizado σ=0,8 sobre el mismo registro. Son mínimos y subidas de tono, no bordes físicos ni anchuras. F1b (curva, nominal 1,10) y L5c (arista tonal, 0,59); sin subir nota. 992 retenida, 1009 no adoptada, máster y archivo intactos (2/100).

- **A1 (corrección):** en x952, x955 y x960, el gradiente de contacto coincide en y311/309/307, pero el fondo de la sombra es 68–71 niveles más claro y su mínimo queda 2–4 px más abajo. Preparar la masa de sombra anterior a x968 sin llevarse el contacto ni el plano de los dedos. x962 cambia de rama y x965 queda al límite; no usarlos para mover el arco.
- **A3 (corrección):** en y330/333/336, antes de la máscara de 1009, la cara derecha solo sube 1/7/12 niveles desde el valle; en la referencia sube 61/72/59. El valle se adelanta 3/2/1 px en x. Reconstruir la entrada superior como dos superficies con un enlace progresivo hacia y339; no repetir el realce inferior y no forzar la fila y327, donde la sonda de la copia toca el límite.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/entradas_a1_a3.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_entradas_a1_a3.py)


## Giro previo A4 y rampa lateral A5

17 dic / Dec 17 · 15:00 Madrid. 21 secciones por imagen, luminancia Y′ suavizada con σ=1,05 sobre el registro vigente. Las muestras cuantifican superficies y no la anchura del cuero. F1b (curva, nominal 1,10), P5a (apoyo, 0,40) y L5c (arista tonal, 0,59); sin subir nota. 992 retenida, 1009 no adoptada, máster y archivo intactos (2/100).

- **A4 (corrección):** en y356–362, antes del retoque inferior, el valle de 1009 aparece 5–6 px a la derecha y el ascenso posterior es +63 a +71 niveles frente a +14 a +17. La geometría del valle por sí sola no acredita un borde de cuero. Reconstruir la transición ancha entre caras en esa entrada, sin mover toda la correa ni tratar el valle de y354, que toca el límite. Conservar la comprobación terminal y373 por separado.
- **A5 (corrección):** en x1058–1062 coinciden las tres crestas en y400. La rampa anterior sube +0 a +12 niveles en 1009 frente a +55 a +63 en el original; la caída exterior ya tiene el signo correcto. Reconstruir el flanco lateral que entrega al canto, sin tocar su trayectoria ni repetir la sombra central de x1066–1070. x1078–1080 queda fuera: las crestas detectadas llegan al límite.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/giro_a4_rampa_a5.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_giro_a4_rampa_a5.py)


## Hombro de C2 y transición superior D5

17 dic / Dec 17 · 15:30 Madrid. Y′ con suavizado σ=0,8 sobre el mismo registro. Relación de bandas, no anchuras ni detección por umbral de material. L5c (arista tonal, nominal 0,59) y P3c (oclusiones, 0,50); sin subir nota. Reutilizar mapa numerado y verificar máscaras disjuntas, base y controles antes de ejecutar. 992 retenida, 1009 no adoptada, máster y archivo intactos (2/100).

- **C2 (corrección):** en x1202–1204 la transición a la banda y225–227 sube +8/+19 niveles en el original, pero baja −10/−12 en 1009. El centro x1212 ya acierta las dos subidas. Reconstruir la entrada izquierda como cara enlazada, no repetir el ajuste central ni tocar la anchura.
- **D5 (corrección):** en y269–271 el hombro de piel entre bandas x1255–1257 y x1259–1261 sube +8 a +14 niveles en el original y baja −4 a −12 en 1009. Recuperar la transición superior de la piel como plano continuo, no aclarar un punto en y274 (donde la prueba corrigió el resalte). Mantener y276–280 como control y respetar x≥1267 y la sombra pegada al cuero.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/hombros_c2_d5.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_hombros_c2_d5.py)

### Revisión de los 18 puntos

- **A1** · Entra · entrada x952–960, contacto fijo.
- **A2** · Fuera · piel y cresta no tienen anclas concordantes.
- **A3** · Entra · entrada y330–339, no el realce inferior.
- **A4** · Entra · transición ancha y356–362, no el remate inferior.
- **A5** · Entra · rampa lateral x1058–1062, no la sombra central.
- **B1** · Fuera · el claro en la entrada ya excede la referencia.
- **B2** · Fuera · conservar anchura central proporcional.
- **B3** · Fuera · sin confirmación nueva de ambas tangentes de empalme.
- **B4** · Entra · plano receptor x1206–1208, cresta y largo fijos.
- **C1** · Fuera · no hay par repetible para el giro al tobillo.
- **C2** · Entra · hombro de entrada x1202–1204.
- **C3** · Entra · convergencia y234–238, control y240.
- **C4** · Entra · entrada interior x1258–1260, canto protegido.
- **D1** · Fuera · cuero y cabo del nudo siguen confundidos.
- **D2** · Fuera · arco inferior válido; no hay ancla superior nueva.
- **D3** · Fuera · no hay nuevo control que separe piel y cuero.
- **D4** · Entra · receptor distal x1261–1269 sin mover el reborde.
- **D5** · Entra · hombro superior y269–271, contacto y resalte corregido protegidos.
