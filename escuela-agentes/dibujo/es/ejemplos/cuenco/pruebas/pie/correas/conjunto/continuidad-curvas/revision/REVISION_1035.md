# 20 dic., 06:30 Madrid · Once anclas 1035 · 33 cotejos desde la 1002 mostrada a las 19:45 (82 desde la lámina 953).

C1 enlaza mejor y D4 suaviza el apoyo sin mancha distal. C2 aún se arquea y D5 deja una franja. No se adopta: 992 retenida, máster intacto.

[A1–D5](PLAN_1035.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_1035_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_1035_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_1035.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_anclas_1035.py)

Una ejecución, 2067 píxeles, once huellas disjuntas, 0/42 cierres; archivado 28/100. D4/x1240 mantiene y348,5 y pasa de −50,94 a −43,94 (original −43,71, medido respecto a su propio borde). C2/y258 mantiene ambos ejes x1230/1238; y251 aún se curva. D5/y248 se acerca en contraste, pero el resultado no gana definición.

- (corrección) A2: reduce el salto, conserva la entrada alta.
- (corrección) B1: transición más larga; falta nitidez en la unión.
- (corrección) B2: atenúa la banda oscura sin moverla.
- (corrección) B3: aparece una cuña clara, todavía se nota el borde de la edición.
- (corrección) B4: el valle se distingue parcialmente.
- (corrección) C1: giro más continuo, sin el escalón duro de 1034.
- (corrección) C2: ancla inferior intacta; persiste arco local.
- (corrección) C3: baja el contraste excesivo sin recuperar todo el giro.
- (corrección) D1: canto menos duro; relieve aún plano.
- (corrección) D4: borde intacto y salto más suave sin oscurecer el fondo.
- (corrección) D5: gradiente más fuerte, pero deja un tramo borroso.

Siguiente: conservar D4 como hallazgo local, no retocar el fondo. En C2 y D5, verificar primero la continuidad de las dos ramas y diferenciar un gradiente real de una franja borrosa.

## Qué permite editar el montaje por capas · 20 dic., 07:00 Madrid

[Auditoría ORA](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/capas_pos1035.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/auditar_capas_ora.py). Revisados los tres montajes ORA del estudio, sin reexportarlos ni tocar el máster.

- **D4:** en el montaje sepia, x1240/y348 aún pertenece al pie (alfa 219/255); en y356 el pie tiene alfa 0 y solo quedan las capas de contacto débil (21) y sombra difusa (15) sobre el entorno. Esto explica por qué sombrear y356 pinta el fondo. El ajuste de 1035 junto al borde sí es un hallazgo aprovechable.
- **C2 y D5:** el montaje guarda el pie y la sandalia como una sola capa opaca en las dos muestras; no contiene un cordón o una correa que se puedan mover por separado sin aislarlos antes.
- **Fuente:** 992 es una composición RGB de las pruebas 990/991. El ORA sepia no la sustituye: solo coincide exactamente en el 52,13 % del recorte RGB. Usar sus capas como guía para atribuir material, sin trasplantar píxeles ni tomar su contorno como máscara exacta de 992.

Para salir del retoque por parches: separar planos visibles en el estudio 992 (cuero, piel, cordón y apoyo), conservar anclas y recomponer una sola vez cuando estén justificadas las diez correcciones. No reabrir el fondo distal de D4. Sin dibujo nuevo, máster intacto y archivado 28/100.

## Dónde llegaron las huellas, no solo dónde empezaron · 20 dic., 07:30 Madrid

[Recuento](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/propiedad_pos1035.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/mapa_propiedad_pos1035.py). Cruce contra las masas ya trazadas en 992 y, solo para D4, contra el alfa aproximado del ORA sepia. Son controles de pertenencia; las zonas sin trazar no se consideran fondo.

- **D4:** en el recorte de contraste x1235–1264/y329–362, 1033 cambió 121 píxeles fuera de la capa del pie; 1034, 72 de sus 72. En 1035, 0 de 57. No repetir el parche distal.
- **A3:** en 1034, 212/356 cambios caen en la franja donde cuero y piel no se distinguen con seguridad; solo 132 quedan en cuero. No mover el borde desde una sonda aislada: primero delimitar esa franja y conservar piel y cuero por separado.
- **C3/C4:** aunque no hubo una edición C4 propia en 1035, otra huella llegó a 10 píxeles del cuero atribuido a C4 (x1254–1255, y211–217). Las huellas de edición no se solapaban entre sí, pero eso no protegía materiales vecinos. En la siguiente prueba, bloquear esa franja antes de componer C3.

Sin dibujo nuevo. 992 retenida, máster intacto, archivado 28/100.

## Controles antes de conservar un candidato · 20 dic., 08:00 Madrid

[Verificador](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/verificar_controles_pos1035.py) · [Resultados](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_pos1035.csv). Comprobación automática en el recorte de 992: franja vecina y exterior de C4, anclas inferiores de C2, fondo distal D4 y núcleo de sombra D5. En modo estricto devuelve 2 si se cambia una zona fija; la curvatura del cordón se marca aparte para revisión a tres escalas.

Probado con 992 intacta (salida 0) y con las imágenes 1033–1035 ya publicadas, sin redibujarlas. Rechaza los cambios distales de 1033 y 1034, detecta la curvatura artificial de C2 en 1034 y encuentra 14 píxeles en la protección rectangular de C4 en 1035. Esto no contradice el recuento anterior de diez píxeles: aquel exigía que quedaran dentro del polígono de cuero, mientras este control añade margen.

El control no sustituye al cotejo visual: no detecta por sí solo la franja borrosa de D5 en 1035. Sin dibujo nuevo, 992 retenida, máster intacto, archivado 28/100.
