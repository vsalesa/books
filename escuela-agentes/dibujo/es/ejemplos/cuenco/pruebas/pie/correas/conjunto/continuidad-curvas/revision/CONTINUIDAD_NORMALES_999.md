# Normales curvas en siete tramos · 09:00 Madrid

Revisados los 18 puntos, 124 cortes orientados en siete tramos. B3 añade una quinta propuesta local al plan; D4 parecía continuo pero sigue dos superficies distintas. No se repinta con cinco propuestas: mínimo diez cambios distintos juntos. 1000 descartada, 999 candidata, 992 retenida, 982 base, máster 452 intacto; 47 cotejos.

[Lámina de cotejo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_NORMALES_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_normales_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_normales_999.py) · [Preparación anterior](PREPARACION_LOTE_PERFILES.md)

Se toma la normal a una guía curva local, con tres sondas vecinas y pasos de 0,5 px. Se filtran picos oblicuos, débiles, competidores o desalineados entre dos escalas; 53 pares tonales sobreviven. Una racha exige salto ≤2,25 px en cada imagen y ninguna estación intermedia rechazada. La guía y los picos no son bordes materiales ni medidas de anchura. El original encima al 50 % y las vistas limpias permiten distinguir ramas, como en D4. F1b (1,10 nominal), P3c (0,50 nominal), sin nueva nota ni casillas cerradas.

- [ ] (corrección) **A1** · 0/28. El pliegue sigue compitiendo con el arco.
- [ ] (corrección) **A2** · sigue sin una rama homóloga en la cresta del cruce.
- [ ] (corrección) **A3** · se conserva la ventana propuesta y el remate inferior protegido.
- [ ] (corrección) **A4** · 12/17; −3 a −3,75 px en y340–346. Se interrumpe en y350/352: identificar el plano receptor antes de ampliar el giro.
- [ ] (corrección) **A5** · 4/15 en dos grupos de signo opuesto; no unir las tres piezas a partir de esos puntos.
- [ ] (corrección) **B1** · se protege la parte alineada bajo A.
- [ ] (corrección) **B2** · se conserva el centro; sin ensanche.
- [ ] (corrección) **B3** · 8/14. Propuesta adicional: encajar únicamente x1141–1145, −1 a −3 px; las otras dos islas no verifican continuidad para toda la correa.
- [ ] (corrección) **B4** · 11/16; cuatro pares cerca de +1 px y cuatro cerca de +3/+4 px. No son las dos fronteras de una misma cara.
- [ ] (corrección) **C1** · proteger el tramo central; los extremos no tienen nueva evidencia.
- [ ] (corrección) **C2** · conservar los centros dentro de un píxel.
- [ ] (corrección) **C3** · 8/15. La rama alta coincide (y220/222); la baja da +7,5…+8,5 px y cruza al otro lado visible del cordón. No desplazar todo el nudo.
- [ ] (corrección) **C4** · se conserva propuesta de cambiar la cobertura del giro, sin mover el nudo.
- [ ] (corrección) **D1** · se conserva propuesta sólo sobre el borde contra fondo, por debajo del cabo.
- [ ] (corrección) **D2** · se protege el arco exterior inferior.
- [ ] (corrección) **D3** · se conserva propuesta sólo sobre la cara interior, antes del apoyo.
- [ ] (corrección) **D4** · 10/19 enlazados, +13,5→+6,75 px. En la lámina el original sigue la plantilla superior y la 999 sigue el canto inferior: son contornos distintos, no un desplazamiento que aplicar.
- [ ] (corrección) **D5** · sigue pendiente distinguir el borrón de la sombra de contacto.

Siguiente: conservar las cuatro ventanas anteriores más el tramo corto B3; validar máscaras antes de pintar. En C3, resolver el orden de las ramas con original limpio; en D4, separar la cara de plantilla de la silueta de la suela en vez de trasladar el canto. Mantener el requisito de al menos diez cambios no repetidos y compatibles.

`python continuidad_normales_999.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).
