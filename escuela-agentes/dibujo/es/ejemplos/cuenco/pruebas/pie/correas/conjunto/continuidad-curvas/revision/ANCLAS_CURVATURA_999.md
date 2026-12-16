# Barrido de perfiles A1–D5 · 07:30 Madrid

252 cortes, 123 parejas de picos del mismo signo. A3 concentra un desplazamiento local cerca del dedo; C4 cambia de signo siguiendo la vuelta. Los tramos centrales B2/C2 se protegen. Sin dibujo nuevo: sigue visible la 1000 descartada; 999 candidata, 992 retenida, 982 base, máster 452 intacto. 47 cotejos.

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_CURVATURA_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_curvatura_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_curvatura_999.py)

Tres escalas (0,8/1,15/1,55 px), mediana de tres cortes vecinos; gana un pico de ≥4,5 niveles por píxel con rival inferior al 77 %, misma polaridad y posición estable a ≤2 px entre escalas. Las ventanas son hipótesis, no mediciones. Picos amarillo/cian sobre imágenes registradas; superposición al 50 % para situarlos. Un par no demuestra homología física ni mide anchura. Los desplazamientos son estudio menos original, en el eje del corte. F1b (1,10 nominal), sin nota ni casillas cerradas.

- [ ] (corrección) **A1** · 0/19. No mover: el pliegue compite con el arco.
- [ ] (corrección) **A2** · 6/20. No mover: saltos de −13 a +21 px, sin rama común.
- [ ] (corrección) **A3** · 7/17. Prioridad: cuatro estaciones entre y330–351 a −3…−6 px; y354 salta a −9. Delimitar piel y cuero por separado; proteger el remate inferior.
- [ ] (corrección) **A4** · 8/15. Queda entrante en varios cortes; no mover el canto sin separar el apoyo.
- [ ] (corrección) **A5** · 2/11. Dos picos a −6 px, sin encuentro fiable de tres planos.
- [ ] (corrección) **B1** · 6/9. Proteger: candidatos dentro de ±1 px; no es prueba de oclusión.
- [ ] (corrección) **B2** · 12/15. Proteger el arco medio: once de doce dentro de ±1 px; sin cambio de anchura.
- [ ] (corrección) **B3** · 8/17. Controlar el giro distal: −2/−4 px en los dos últimos pares, discontinuos respecto al tramo siguiente al cruce.
- [ ] (corrección) **B4** · 7/14. Se detecta un solo pico; no reconstruir el plano receptor con él.
- [ ] (corrección) **C1** · 10/15. Proteger el centro; los extremos cambian de signo.
- [ ] (corrección) **C2** · 16/22. Proteger: los 16 pares caen entre −1 y 0 px.
- [ ] (corrección) **C3** · 2/11. No interpolar: y222 coincide, y228 salta +10 px y puede ser otra rama del nudo.
- [ ] (corrección) **C4** · 6/9. Prioridad: +1 cerca de y201/204, −3/−6/−7 en y210/213/216. Diferenciar el giro central del remate inferior antes de modificar la cobertura.
- [ ] (corrección) **D1** · 9/15. Verificar bifurcación cabo/cuero; el contorno externo no identifica cuál pieza termina.
- [ ] (corrección) **D2** · 12/12. Proteger el arco inferior: 10/12 dentro de ±1 px.
- [ ] (corrección) **D3** · 9/10. Desviación de 0 a −2 px; separar antes borde interior y pliegue.
- [ ] (corrección) **D4** · 2/13. Picos aislados a +13/+9 px; no son un par de fronteras de contacto.
- [ ] (corrección) **D5** · 1/8. Un pico no identifica el borrón. No repetir aclarado ni afectar la sombra corta.

Siguiente: separar y reconstruir el borde común A3 con piel donante y el giro de C4 como piezas completas, en la misma salida que otros cambios respaldados. En B3 preservar el segmento ya alineado y comprobar continuidad distal. No repetir B4/D4; C3 queda abierto hasta identificar una rama visible.

`python anclas_curvatura_999.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).
