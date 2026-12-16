# Control de continuidad del perfil · 10:30 Madrid

Sin repintar. En 185 cortes se obtienen 156 tríos de picos y 68 giros comparables. C4 añade hasta 31,4° de error de giro y B4 hasta 15,2° pese a mejorar posiciones. 1001 sigue descartada; 999 candidata previa, 992 retenida, 982 base, máster 452 intacto; 48 cotejos.

[Lámina de cotejo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TANGENTES_1001.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/tangentes_1001.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/tangentes_1001.py) · [Lote original](REVISION_1001.md)

Se busca el mismo pico tonal en original, 999 y 1001, con dos escalas y sin competidor cercano. El giro es el ángulo firmado entre dos secantes de cuatro píxeles, sólo con las nueve estaciones aceptadas; no se rellena un hueco. El exceso es el incremento del error absoluto angular frente al original entre 999 y 1001. La alerta de 12° sólo localiza regresiones, no certifica homologías ni acepta una zona por debajo de ese valor. Ver recorte limpio, superposición al 50 % y conjunto. F1b (1,10 nominal), sin nueva nota ni casillas cerradas.

- [ ] (corrección) **A1** · 19 giros comunes. Anclar la salida x942: añade hasta 11,6° de error pese a acercar el labio.
- [ ] (corrección) **A2** · sigue sin una rama homóloga en la cresta del cruce.
- [ ] (corrección) **A3** · un solo giro común. Mantener el avance como evidencia, no dar por buena la curvatura.
- [ ] (corrección) **A4** · 14 cortes comunes sin una secuencia válida de nueve; el abultamiento visible prevalece.
- [ ] (corrección) **A5** · pestaña con contraste parcial; no medir un giro a partir de una banda sin base resuelta.
- [ ] (corrección) **B1** · se protege la parte alineada bajo A.
- [ ] (corrección) **B2** · se conserva el centro; sin ensanche.
- [ ] (corrección) **B3** · 12 cortes comunes sin giro verificable. No empalmar por interpolación sobre cortes ambiguos.
- [ ] (corrección) **B4** · x1191 añade 15,2° de error; ajustar apoyo y extremo como curva compartida, no retocar la sombra.
- [ ] (corrección) **C1** · proteger el tramo central, sin extrapolar extremos.
- [ ] (corrección) **C2** · conservar los centros dentro de un píxel.
- [ ] (corrección) **C3** · el donante no recupera la vuelta; construir la cara del lazo frontal como una pieza.
- [ ] (corrección) **C4** · y210 gana posición, pero añade 31,4° de error; tres puntos rebasan 12°. Rechazar el giro de la 1001.
- [ ] (corrección) **D1** · 11 giros comunes, máximo aumento 9,4°; avance local parcial, no adoptar el parche como plano terminado.
- [ ] (corrección) **D2** · se protege el arco exterior inferior.
- [ ] (corrección) **D3** · 14 giros comunes, máximo aumento 7,4°; dejar como evidencia parcial antes del apoyo.
- [ ] (corrección) **D4** · rama alta casi alineada en dos pares; no mover el canto inferior.
- [ ] (corrección) **D5** · sigue pendiente distinguir el borrón de la sombra de contacto.

Siguiente: preparar transiciones que empaten posición y tangente con el tramo intacto a ambos lados de C4 y B4. Evitar empujar el centro y dejar que la máscara rectangular resuelva el final. No suavizar el original ni cerrar huecos con el detector; D1/D3 son controles parciales. Mantener el mínimo de diez cambios distintos antes del próximo render.

`python tangentes_1001.py original.png SELECCION_999_ESTUDIO.png PERFILES_1001_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy; `lote_perfiles_1001.py`).
