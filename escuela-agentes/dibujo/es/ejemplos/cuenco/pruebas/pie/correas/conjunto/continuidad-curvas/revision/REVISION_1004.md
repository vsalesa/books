# Diez empalmes juntos 1004

**16 dic., 23:00 Madrid.** Diez correcciones en una salida: 1.239 píxeles desde el control 1003, sin solapes. Se reduce el claro de A2 y el borrón D5. Siguen el doble borde A3 y el quiebro C4. 1004 descartada, 992 retenida, máster intacto. 2 cotejos desde la 1002 mostrada a las 19:45 (51 desde la lámina 953).

[![1004](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_PIE.jpg)

[Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_RECORTES.jpg) · [Mapa de decisiones previo / Prior decision map](REVISION_1003.md#salidas-a3-c2-c4)

Se usó 1003 sólo como control técnico, no como estudio retenido. Nueve empalmes se construyeron por campos suaves de pigmento que caen a cero antes de los controles; C4 se reconstruyó usando material de la copia 999 en la misma altura, no el original. La comprobación previa de C4 sigue el borde exterior en y222–228 y confirma que se acerca a la rama existente en y234–235; no usa la rama que cambia más abajo. El rojo muestra sólo cambios frente a 1003.

- [ ] **A1** · Excluida: no hay nueva separación entre el arco inferior y el pliegue de piel.
- [ ] (corrección) **A2** · Claro entre ramas +21,68→+5,18 (referencia +6,00); el arco superior aún parece añadido. Parcial.
- [ ] (corrección) **A3** · El reborde secundario sube de +7,50 a +8,08 (referencia +2,60). Fallida.
- [ ] **A4** · Excluida: el giro y el apoyo siguen sin ancla común.
- [ ] (corrección) **A5** · Caída izquierda −27,15→−24,30 (referencia −12,44); el encaje de la pestaña sigue rígido. Parcial.
- [ ] (corrección) **B1** · Flanco de cuero −9,69→−15,14 (referencia −18,00); se distingue mejor, pero no se une toda la salida. Parcial.
- [ ] **B2** · Excluida: preservar la curva y el ancho medidos.
- [ ] **B3** · Excluida: no se separa el canto de la sombra en un tramo suficiente.
- [ ] (corrección) **B4** · Gradiente transversal +14,36→+13,22 (referencia +4,20); el corte lateral sigue visible. Parcial.
- [ ] **C1** · Excluida: preservar el borde alto que ya coincide.
- [ ] (corrección) **C2** · Caída del labio −4,29→−12,67 (referencia −16,50); la forma aún no tiene continuidad. Parcial.
- [ ] (corrección) **C3** · El empalme suaviza el corte inferior en el recorte, sin validar todo el nudo. Parcial.
- [ ] (corrección) **C4** · Borde exterior x1267→1274 en y224 (referencia x1273); se introduce un corte en el interior. Fallida.
- [ ] **D1** · Excluida: la transición del cabo sigue cambiando de rama.
- [ ] **D2** · Excluida: se conserva el arco inferior; no inferir el superior.
- [ ] **D3** · Excluida: el parcial de volumen no justifica volver a retocar la misma zona.
- [ ] (corrección) **D4** · Entrada −10,32→−8,30 (referencia +19,80), sigue invertida. Fallida.
- [ ] (corrección) **D5** · Caída anticipada en la piel +17,82→+4,47 (referencia −2,29); conservados núcleo y contacto, queda un resto. Parcial.

Rúbrica nominal: F1b (1,10) A2/A3/C4; L5c (0,59) C2/D5; P3c (0,50) B1/C3; P5a (0,40) A5/B4/D4. No se modifican notas ni pesos.

**Decisión: no adoptar 1004.** Los empalmes medidos mejoran por zonas, pero el pie entero aún muestra líneas añadidas en A y una vuelta rígida en C. Conservar evidencia parcial; no iterar con los mismos campos ni repetir warp, recorte rectangular o aclarado de D5. Siguiente hipótesis: trazar primero la cara visible completa y sus uniones como una sola forma conectada, comprobando que no conserve un borde antiguo debajo. 999 candidata anterior, 992 estudio retenido, 982 base de pintura y 452 máster intacto.

[Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1004.csv) · [Control C4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preflight_c4_1004.csv) · [Cotejo / Comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1004.csv) · [Python estudio / Study](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1004.py) · [Python cotejo / Metrics](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_empalmes_1004.py)

<a id="caras-conectadas-a3-c4"></a>

## Separar las uniones falsas de A3 y C4 · 23:30 Madrid

Recortes limpios y original superpuesto al 50 %. En A3, suma de subidas por píxel dentro de la transición que debería bajar de piel a cuero; en C4, subida dominante en vertical a cada x del interior de la vuelta y control en el borde exterior. Tres desplazamientos de ±1 px y escalas σ 0,7/1,0/1,4. Las medidas no identifican anchuras.

- **A3:** en y346 y y350, la suma de subidas entre x1055 y x1061 en 1004 es +9,55 a +29,33; en el original, 0 a +6,46. La subida adicional cae en x1058 en 18/18 cortes de 1004. En 999 ese tramo apenas sube (0 a +0,22); la versión reconstruida introdujo el perfil doble, no lo heredó del dedo.
- (corrección) **A3:** partir de la piel intacta de 999 en ese flanco. Diseñar una transición de piel a cuero con una única caída hasta el surco, uniendo las dos superficies antes de colorearlas, en x1055–1071/y342–354. No retocar el reborde sobre 1004 ni pintar una tercera banda. Conservar el dedo y el retorno A4. Validar que la suma de subidas del flanco de piel no supere la banda original, además de conservar un único surco. F1b (1,10 nominal).
- **C4:** en el interior x1265/1268/1271, ninguna de las tres columnas del original tiene una subida dominante fuerte en la misma altura en los 27 cortes. 1003 y 1004 dan 27/27 subidas de ≥7 en la franja y217–220, acotadas a y218–219 en 1004. En x1274, en cambio, el original sí aclara ahí en las nueve sondas: es control del borde exterior y no se debe borrar. El escalón persistente ya no es sólo la posición del borde exterior.
- (corrección) **C4:** reconstruir una sola cara interior de la vuelta entre x1264–1272/y216–225, continua a ambos lados de y219. Proteger x≤1261 (cordón/nudo) y x≥1274 (salida exterior), y no volver a desplazar el contorno completo. Comparar por separado la pérdida de la junta interna y la continuidad del perfil externo. F1b (1,10 nominal).

Dos hipótesis nuevas para agrupar; no sumar como correcciones los ajustes de 1004. Sin repintar ni cambiar notas o pesos efectivos.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_conectadas_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_conectadas_1004.py)
