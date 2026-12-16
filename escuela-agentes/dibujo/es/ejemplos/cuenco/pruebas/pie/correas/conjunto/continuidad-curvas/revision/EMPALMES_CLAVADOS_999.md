# Empalmes con extremos fijos · 11:00 Madrid

Sin repintar. Seis tramos examinados: tres tienen huecos y los otros tres mejoran en posición simulada pero empeoran en ángulo. Igualar los extremos de la máscara no basta. Ninguno entra en la próxima tanda con esta receta. 1001 descartada, 999 candidata previa, 992 retenida, 982 base, máster 452 intacto; 48 cotejos.

[Resumen CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/resumen_empalmes_999.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_clavados_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/empalmes_clavados_999.py) · [Control anterior](TANGENTES_1001.md)

Se reutilizan los cortes de 10:30. El ajuste analítico añade un desplazamiento con valor, primera y segunda derivadas nulas en ambos extremos. Se ajustan dos términos a los picos del original, con penalización de curvatura. Se prueban las posiciones reservando uno de cada tres cortes; el ángulo máximo se comprueba sobre la curva ajustada completa con el control de 12° de 10:30. No se convierte la curva en píxeles. Si falta un extremo se recorta hasta tres estaciones, nunca se alarga el tramo; si quedan tres o más estaciones consecutivas sin par, se abstiene. F1b (1,10 nominal), sin nueva nota ni casillas cerradas.

- [ ] (corrección) **A1** · el ajuste simulado baja 3,49→1,21 px en puntos reservados, pero añade hasta 26,5° de error. No ejecutar.
- [ ] (corrección) **A2** · sigue sin una rama homóloga en la cresta del cruce.
- [ ] (corrección) **A3** · 21 pares; hay huecos de tres o más cortes. No unir por interpolación.
- [ ] (corrección) **A4** · 14 pares; no hay anclas de entrada/salida sin huecos largos.
- [ ] (corrección) **A5** · falta separar la pestaña del apoyo con una cara completa.
- [ ] (corrección) **B1** · se protege la parte alineada bajo A.
- [ ] (corrección) **B2** · se conserva el centro; sin ensanche.
- [ ] (corrección) **B3** · 12 pares con hueco entre x1145–1147. No extender el encaje.
- [ ] (corrección) **B4** · 2,92→2,18 px en puntos reservados, pero hasta 31,3° más. No empujar el centro.
- [ ] (corrección) **C1** · proteger el tramo central, sin extrapolar extremos.
- [ ] (corrección) **C2** · conservar los centros dentro de un píxel.
- [ ] (corrección) **C3** · el donante no recupera la vuelta; diseñar cara frontal antes de intentar otro cambio.
- [ ] (corrección) **C4** · 3,76→2,93 px en puntos reservados, pero hasta 35,9° más. No basta fijar los extremos.
- [ ] (corrección) **D1** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D2** · se protege el arco exterior inferior.
- [ ] (corrección) **D3** · conservar las lecturas parciales; no repetir la misma deformación.
- [ ] (corrección) **D4** · rama alta casi alineada en dos pares; no mover el canto inferior.
- [ ] (corrección) **D5** · sigue pendiente distinguir el borrón de la sombra de contacto.

Siguiente: limitar también los giros interiores al ajustar, no suavizar sólo los extremos. Cuando cambie el plano o haya un hueco, reconstruir la cara visible con sus anclas propias en lugar de empujar picos, empezando por A5/C3. Reunir diez cambios distintos antes de dibujar; no repetir este ajuste.

`python empalmes_clavados_999.py tangentes_1001.csv output` (Python 3, NumPy).
