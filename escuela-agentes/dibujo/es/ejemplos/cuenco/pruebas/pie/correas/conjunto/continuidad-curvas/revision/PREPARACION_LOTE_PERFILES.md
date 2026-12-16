# Preparación de una sola tanda · 08:30 Madrid

Revisados los 18 puntos. A3, C4, D1 y D3 tienen ventanas separadas y apoyos tonales a ambos lados. Son cuatro propuestas delimitadas, no cuatro correcciones ejecutadas. El mínimo obligatorio son diez cambios distintos en una sola salida; no se genera otro dibujo. 1000 sigue descartada, 999 candidata, 992 retenida, 982 base, máster 452 intacto; 47 cotejos.

[Mapa numerado](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preflight_perfiles_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparar_lote_perfiles.py)

Se reutilizan los cortes de 999; no se repite el barrido. A ambos lados de cada pico registrado se comprueba la mediana de 3 × 5 px, a 5–9 px del pico. Se exige el mismo signo y un contraste de al menos 10 niveles; mínimos original/999: A3 15/29, C4 88/106, D1 68/79, D3 23/45. Ni contraste ni caja identifican por sí solos el material. La caja de preparación no es la máscara de pintura. Se comprueba que las cuatro cajas no se pisan ni cruzan ocho ventanas protegidas. F1b (1,10 nominal), sin nueva nota ni casillas cerradas.

- [ ] (corrección) **A1** · el pliegue sigue compitiendo con el arco del cuero.
- [ ] (corrección) **A2** · identificar una sola rama visible antes de mover el cruce.
- [ ] (corrección) **A3** · reservar el borde común piel/cuero y reconstruir la piel donante por separado; excluir y354 y proteger todo el remate inferior.
- [ ] (corrección) **A4** · separar el canto del apoyo en y350; no repetir la extensión que deja ribete doble.
- [ ] (corrección) **A5** · falta fijar el encuentro de cuero, piel y plantilla.
- [ ] (corrección) **B1** · proteger el tramo a ±1 px; la oclusión bajo A sigue abierta.
- [ ] (corrección) **B2** · proteger el arco medio; no medir anchura con un solo borde.
- [ ] (corrección) **B3** · reservar giro distal sólo cuando se vea la continuidad entre x1140 y 1158.
- [ ] (corrección) **B4** · falta un contorno de plantilla que llegue al remate; no repetir cambios de valor.
- [ ] (corrección) **C1** · proteger el centro y no trasladar todo el tramo por los extremos.
- [ ] (corrección) **C2** · conservar los 16 cortes entre −1 y 0 px.
- [ ] (corrección) **C3** · separar vuelta y lazo frontal; no prolongar un canto bajo el nudo.
- [ ] (corrección) **C4** · reconstruir la cobertura del giro completo, con desplazamiento de signo opuesto arriba y abajo; proteger el nudo.
- [ ] (corrección) **D1** · reservar únicamente el borde de cuero contra fondo en y260–269, sin cruzar al cabo ni interpolar encima.
- [ ] (corrección) **D2** · mantener el arco inferior; no extender D1 a todo el talón.
- [ ] (corrección) **D3** · reservar un desplazamiento progresivo sólo en la cara interior y306–318, sin arrastrar piel ni extenderlo a D4.
- [ ] (corrección) **D4** · falta separar contorno de plantilla y canto; no repetir aclarado.
- [ ] (corrección) **D5** · no hay máscara que separe de forma fiable borrón y sombra pegada al cuero.

Siguiente: conservar estas cuatro ventanas, comprobar sus máscaras y ampliar la tanda con límites visibles independientes. Prioridad: bifurcación de C3, puente de B3 (x1140–1158), y cruce de A5; no volver a tomar picos de B4/D4 como fronteras del cuero. Aplicar juntos sólo cuando haya al menos diez cambios no repetidos y compatibles.

`python preparar_lote_perfiles.py anclas_curvatura_999.csv original.png SELECCION_999_ESTUDIO.png SALIDA.csv` (Python 3, Pillow, NumPy, SciPy).
