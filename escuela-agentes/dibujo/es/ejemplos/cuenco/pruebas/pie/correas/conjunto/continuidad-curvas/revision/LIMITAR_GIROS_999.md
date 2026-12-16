# Control con giros reservados · 12:00 Madrid

Sin repintar. A1, B4 y C4 cumplen el límite angular al ajustar con todos los cortes, pero fallan en los giros donde se reservaron cortes. No basta mejorar el error de posición. No se añade ninguna corrección al lote por esta vía; A5 sigue preparada. 1001 descartada, 999 candidata previa, 992 retenida, 982 base, máster 452 intacto; 48 cotejos.

[Resumen CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/resumen_giros_999.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/limitar_giros_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/limitar_giros_999.py)

Se reutilizan los cortes ya medidos. El modelo fija valor, tangente y curvatura en los extremos; limita el desplazamiento analítico a 6 px y el aumento del error angular a 8° en los giros que conoce. En cinco particiones se reserva uno de cada cinco cortes. Si un extremo de una secante o su centro es reservado, ese giro se excluye de las restricciones del ajuste y se evalúa por separado. Los tres rebasan 12° de alerta en algún giro reservado; son cálculos sin aplicar píxeles, no un grado de calidad. F1b (1,10 nominal), sin nota ni casillas cerradas.

- [ ] (corrección) **A1** · 3,49→0,75 px en los cortes reservados, pero hasta 22,1° más; no ejecutar.
- [ ] (corrección) **A2** · sigue sin una rama homóloga en la cresta del cruce.
- [ ] (corrección) **A3** · conservar la evidencia parcial sin tender un puente sobre los huecos.
- [ ] (corrección) **A4** · no retocar la panza hasta encontrar apoyo y salida separados.
- [ ] (corrección) **A5** · se conserva la propuesta de pestaña continua con tres carriles de contraste.
- [ ] (corrección) **B1** · se protege la parte alineada bajo A.
- [ ] (corrección) **B2** · se conserva el centro; sin ensanche.
- [ ] (corrección) **B3** · no unir por interpolación los cortes que faltan.
- [ ] (corrección) **B4** · 2,92→1,15 px, pero hasta 43,5° más en giros reservados; abandonar el desplazamiento del pico.
- [ ] (corrección) **C1** · proteger el tramo central, sin extrapolar extremos.
- [ ] (corrección) **C2** · conservar los centros dentro de un píxel.
- [ ] (corrección) **C3** · separar límites frontal/posterior antes de pintar; no repetir el trasplante.
- [ ] (corrección) **C4** · 3,75→2,28 px, pero hasta 33,9° más en giros reservados; no ejecutar.
- [ ] (corrección) **D1** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D2** · se protege el arco exterior inferior.
- [ ] (corrección) **D3** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D4** · rama alta casi alineada en dos pares; no mover el canto inferior.
- [ ] (corrección) **D5** · sigue pendiente distinguir el borrón de la sombra de contacto.

Siguiente: cerrar esta familia de desplazamientos sobre picos. Construir perfiles de las caras visibles con apoyos y tangentes propios; conservar A5 y buscar propuestas independientes en cruce A2/B1 y nudo C3, sin completar tramos ocultos. Sólo dibujar al reunir diez cambios justificados y distintos.

`python limitar_giros_999.py tangentes_1001.csv output` (Python 3, NumPy, SciPy).
