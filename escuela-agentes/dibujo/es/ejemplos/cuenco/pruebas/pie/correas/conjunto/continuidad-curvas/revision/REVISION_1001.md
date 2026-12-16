# Diez correcciones juntas 1001

Diez cambios distintos en una sola salida, 2.387 píxeles desde 999, sin solapes. De 26 lecturas comparables, 25 se acercan y una queda igual; en el pie entero vuelven quiebros en A1/A4, B4 y C4. No adoptar 1001. 999 candidata anterior, 992 retenida, 982 base, máster 452 intacto. 48 cotejos.

[Pie y superposición](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_PIE.jpg) · [Recortes rojos](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_ESTUDIO.png) · [Plan](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/plan_1001.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1001.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_perfiles_1001.py)

## Repaso antes de dibujar
- [ ] (corrección) **A1** · entra. Labio inferior x925–940, cuatro lecturas desplazadas 4–6 px; proteger x945+.
- [ ] (corrección) **A2** · no entra. Dos trayectorias candidatas en el cruce alto no homólogas.
- [ ] (corrección) **A3** · entra. Borde común piel/cuero y330–351; cuatro anclas, excluir salto y354 y punta.
- [ ] (corrección) **A4** · entra. Recuperar plano receptor del codo bajo y356–364 sin estirar la cresta ya ensayada; normales en y356/358 a −4/−3,75 y y362 a −2,5 px.
- [ ] (corrección) **A5** · entra. Cerrar pestaña visible: original oscuro en x1062–1070 a y391–394, plantilla clara a y398; la cara falta en el estudio. Donante sólo de A.
- [ ] (corrección) **B1** · no entra. Proteger entrada ya alineada; no duplicar ajuste anterior.
- [ ] (corrección) **B2** · no entra. Proteger arco central; sin ensanche.
- [ ] (corrección) **B3** · entra. Encaje inferior sólo x1141–1145, sin unir las islas.
- [ ] (corrección) **B4** · entra. Recolocar transición superior de apoyo x1193–1198, no volver a iluminar la cara.
- [ ] (corrección) **C1** · no entra. Centro estable, extremos sin anclas inequívocas.
- [ ] (corrección) **C2** · no entra. Conservar tramo con dieciséis secciones dentro de un píxel.
- [ ] (corrección) **C3** · entra. Reponer vuelta frontal visible y228–236 y conservar el retorno que queda detrás. Sólo donante del propio cordón.
- [ ] (corrección) **C4** · entra. Corregir la vuelta exterior con signo distinto arriba y abajo; proteger el nudo.
- [ ] (corrección) **D1** · entra. Mover sólo el borde contra fondo y260–269; no prolongar bajo el cabo.
- [ ] (corrección) **D2** · no entra. Conservar arco inferior dentro de un píxel en diez de doce cortes.
- [ ] (corrección) **D3** · entra. Mover cara interior y306–318 manteniendo piel, borde exterior y apoyo fuera del parche.
- [ ] (corrección) **D4** · no entra. Dos pares de la rama alta dan +1 px; no mover el canto inferior.
- [ ] (corrección) **D5** · no entra. El pico inferior corresponde a la sombra pegada; falta máscara fiable para el borrón.

## Cotejo de la misma salida
- [ ] (corrección) **A1** · 1–3 px de error frente a 4–6; aparece hombro al final del ajuste.
- [ ] (corrección) **A3** · Las cuatro lecturas se acercan; todavía se ve una transición ancha.
- [ ] (corrección) **A4** · Se acerca en y356/362; sale una panza local antes del apoyo.
- [ ] (corrección) **A5** · Mediana 185→137 frente a 89. Plataforma de control intacta; la pestaña queda blanda.
- [ ] (corrección) **B3** · Dos lecturas válidas se acercan y x1145 queda sin homóloga. Persiste entrada plana.
- [ ] (corrección) **B4** · Errores de 4/5→1/2 px; aparece un escalón en la sombra de apoyo.
- [ ] (corrección) **C3** · La cara frontal cambia 104→108 frente a 158, control intacto; no se recupera bien la vuelta.
- [ ] (corrección) **C4** · y210 coincide, y216 queda a 3 px; aparece un quiebro del borde exterior.
- [ ] (corrección) **D1** · Cuatro cortes quedan a 1 px, sin extender el borde al cabo.
- [ ] (corrección) **D3** · Tres cortes coinciden y otro queda a 1 px; no demuestra que resuelva la curva completa.

El rojo es diferencia con 999, no prueba de calidad. La referencia se usa para medir y comparar, no como donante. F1b (1,10 nominal), P3c (0,50 nominal), P5a (0,40 nominal); sin nota nueva. 0 casillas cerradas.

Siguiente: conservar como evidencia D1/D3 y revisar A3; no repetir los cuatro empujes que producen quiebros. En A5 separar pestaña y plantilla con cobertura continua; en C3 construir una cara frontal completa, no intensificar el mismo remuestreo. D4, D5, largos y trama intactos.

`python lote_perfiles_1001.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).
