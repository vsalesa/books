# Orden de las caras A5 y C3 · 11:30 Madrid

Sin repintar. En A5, la 1001 recupera el orden claro/oscuro de la pestaña en tres carriles, pero sólo el central queda bien separado. En C3, el frente superior sigue más oscuro que el retorno; el trasplante no resuelve la vuelta. Se prepara A5 como cara continua; C3 queda condicionado a dos límites visibles. 1001 descartada, 999 candidata previa, 992 retenida, 982 base, máster 452 intacto; 48 cotejos.

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_POR_ORDEN_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_por_orden_999.csv) · [Diferencias](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/relaciones_caras_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_por_orden_999.py)

Doce cajas de muestreo disjuntas, ubicadas sobre recortes registrados, no máscaras de pintura. Se comparan mediana y cuartiles; un orden se considera bien separado sólo si los intervalos intercuartílicos no se tocan. A5, plantilla menos pestaña (izquierda/centro/derecha): original +49/+93,5/+89,5; 999 −30/−18,5/−17,5; 1001 +19/+23/+5,5. Medianas de pie/plantilla intactas, no identidad píxel a píxel. C3, frente alto menos retorno alto +20 en original (cuartiles solapados), −37,5 en 999, −32,5 en 1001; no usar +20 como diana tonal ni inferir ancho. F1b (1,10 nominal), P3c (0,50 nominal), P5a (0,40 nominal); sin nota ni casillas cerradas.

- [ ] (corrección) **A1** · el desplazamiento fijado de extremos aumenta el quiebro interior.
- [ ] (corrección) **A2** · sigue sin una rama homóloga en la cresta del cruce.
- [ ] (corrección) **A3** · conservar la evidencia parcial; no rellenar huecos del detector.
- [ ] (corrección) **A4** · no retocar la panza hasta encontrar apoyo y salida separados.
- [ ] (corrección) **A5** · preparar pestaña, giro y plantilla como caras separadas; exigir retorno del orden de valores en los tres carriles y conservar los controles pie/plantilla.
- [ ] (corrección) **B1** · se protege la parte alineada bajo A.
- [ ] (corrección) **B2** · se conserva el centro; sin ensanche.
- [ ] (corrección) **B3** · no unir por interpolación los cortes que faltan.
- [ ] (corrección) **B4** · no volver a desplazar un pico sin controlar la curva de apoyo.
- [ ] (corrección) **C1** · proteger el tramo central, sin extrapolar extremos.
- [ ] (corrección) **C2** · conservar los centros dentro de un píxel.
- [ ] (corrección) **C3** · el donante inferior no gana suficiente contraste en la cara delantera; reconstruir su cara visible antes de pintar, sin cambiar el retorno posterior.
- [ ] (corrección) **C4** · no empujar el giro: los extremos fijos no frenan el quiebro.
- [ ] (corrección) **D1** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D2** · se protege el arco exterior inferior.
- [ ] (corrección) **D3** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D4** · rama alta casi alineada en dos pares; no mover el canto inferior.
- [ ] (corrección) **D5** · sigue pendiente distinguir el borrón de la sombra de contacto.

Siguiente: A5 es una propuesta para la próxima tanda, no un render. Usar la pauta de tres carriles para evaluar la cara reconstruida sin copiar píxeles del original. C3 requiere dos bordes claramente visibles del tramo frontal sin interpolar debajo del nudo. Mantener el requisito de al menos diez cambios distintos juntos.

`python caras_por_orden_999.py original.png SELECCION_999_ESTUDIO.png PERFILES_1001_ESTUDIO.png output` (Python 3, Pillow, NumPy; `lote_perfiles_1001.py`).
