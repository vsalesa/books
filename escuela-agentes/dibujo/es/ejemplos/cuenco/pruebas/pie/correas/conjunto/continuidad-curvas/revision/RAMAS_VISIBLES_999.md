# Separación de ramas visibles · 09:30 Madrid

Revisados los 18 puntos; 66 sondas en seis zonas, 29 pares. Se añaden tres propuestas acotadas (A1, B4, C3): ocho acumuladas, aún no ejecutadas. Sin nuevo dibujo por debajo de diez cambios. 1000 descartada, 999 candidata, 992 retenida, 982 base, máster 452 intacto; 47 cotejos.

[Lámina de cotejo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RAMAS_VISIBLES_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/ramas_visibles_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/ramas_visibles_999.py) · [Cotejo anterior](CONTINUIDAD_NORMALES_999.md)

Cada rama tiene su propio corredor en la rejilla registrada, igual para original y 999. Se toma la mediana de tres perfiles vecinos y se verifica el pico a tres escalas, con magnitud ≥4,25 niveles por píxel, sin competidor a ≥80 % y deriva ≤2 px. La separación de ramas y el original al 50 % evitan confundir el claro del canto con la plantilla, y evitan desplazar todo el nudo por un solo pico. Los corredores son hipótesis comprobadas sobre las imágenes, no contornos físicos ni medidas de anchura. F1b (1,10 nominal), P3c (0,50 nominal), P5a (0,40 nominal); sin nueva nota ni casillas cerradas.

- [ ] (corrección) **A1** · propuesta nueva en x925–940, por debajo del labio de cuero (4–6 px más bajo). No trasladar x945–950 ni asumir que el borde posterior mide ancho.
- [ ] (corrección) **A2** · sigue sin una rama homóloga en la cresta del cruce.
- [ ] (corrección) **A3** · se conserva la ventana propuesta y el remate inferior protegido.
- [ ] (corrección) **A4** · separar plano receptor en y350/352 antes de mover el giro.
- [ ] (corrección) **A5** · los dos perfiles cambian de signo cerca de x1058–1062; no se fija el vértice de tres planos.
- [ ] (corrección) **B1** · se protege la parte alineada bajo A.
- [ ] (corrección) **B2** · se conserva el centro; sin ensanche.
- [ ] (corrección) **B3** · se conserva la propuesta corta x1141–1145; no enlazar las otras islas.
- [ ] (corrección) **B4** · propuesta nueva: reconstruir sólo la transición geométrica superior x1193–1198 (+4/+5 px), dejando el tramo x1178–1188 casi alineado y el canto inferior sin mover. No repetir el relleno tonal.
- [ ] (corrección) **C1** · proteger el tramo central; no extender desplazamientos en extremos.
- [ ] (corrección) **C2** · conservar los centros dentro de un píxel.
- [ ] (corrección) **C3** · propuesta nueva: recuperar la cara frontal visible y228–236. El original da dos lados en y228/232/236; la 999 no da el opuesto en ningún corte y el lado de entrada reaparece en y236. Conservar el retorno de atrás, no inventar tramo oculto.
- [ ] (corrección) **C4** · se conserva propuesta de cambiar la cobertura del giro, sin mover el nudo.
- [ ] (corrección) **D1** · se conserva propuesta sólo sobre el borde contra fondo, por debajo del cabo.
- [ ] (corrección) **D2** · se protege el arco exterior inferior.
- [ ] (corrección) **D3** · se conserva propuesta sólo sobre la cara interior, antes del apoyo.
- [ ] (corrección) **D4** · rama alta sólo dos pares fiables (x1269/1274, +1 px); no trasladar el canto inferior ni reintentar el aclarado.
- [ ] (corrección) **D5** · sólo y274 da pareja en la misma x; debajo se mide la sombra de D. No pintar el borrón basándose en esa rama.

Siguiente: conservar las ocho propuestas y preparar las máscaras independientes antes del render. Priorizar el empalme A4 con el plano receptor y el extremo A5 de tres piezas para ampliar la tanda; si se pisan, conciliar geometría sin promocionarlas por separado. D4 no requiere un desplazamiento global; no repetir los ensayos de valor.

`python ramas_visibles_999.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).
