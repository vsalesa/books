# 20 dic., 09:00 Madrid · Diez planos de volumen 1036 · 34 cotejos desde la 1002 mostrada a las 19:45 (83 desde la lámina 953).

B2 y C2 recuperan volumen local sin mover sus bordes. A1 y D5 dejan manchas claras que no pertenecen a la forma. No se adopta: 992 retenida, máster intacto.

[A1–D5](PLAN_1036.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/volumen_1036.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1036.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_volumen_1036.py)

Una ejecución, 1900 píxeles, diez huellas disjuntas, 0/42 cierres; archivado 29/100. Verificador estricto 0, ocho controles sin alertas. B2/x1186: −3,29→−21,14 (referencia −27,46); C2/y237: +1,23→−14,78 (referencia −21,93). D5/y259: +1,20→+19,35, pero la lectura global no mejora.

- (corrección) A1: aparece el lomo, pero aislado como mancha.
- (corrección) A3: cuero algo más convexo; piel no retocada.
- (corrección) A5: baja el rebote, aún no forma la concavidad.
- (corrección) B2: valle más legible sin trasladar la rampa.
- (corrección) B4: aparece un hombro, pero el contacto se separa.
- (corrección) C1: el plano superior gana luz; aún demasiado uniforme.
- (corrección) C2: vuelve el valle anterior sin desplazar el cordón.
- (corrección) C3: sube el relieve local; protección C4 intacta.
- (corrección) C4: pliegue interior más oscuro sin mover el contorno, aún lejos en y187.
- (corrección) D5: aumenta la convexidad medida, aparece una mancha clara.

Siguiente: conservar B2/C2 como evidencia local. No repetir el realce centrado en D5: la piel necesita una transición conectada a sus valores vecinos, no una cresta aislada.

## 20 dic., 09:30 Madrid · Continuidad tonal (sin nuevo dibujo)

24 diferencias consecutivas por estación, medianas de tres líneas y dos suavizados (σ 0,8 y 1,4). Una inversión nueva requiere pendientes opuestas de original y candidata de magnitud ≥3 niveles/píxel, no presentes con ese umbral en 992. No son muestras independientes ni medidas de anchura.

- **A1**: 4 inversiones nuevas a σ 0,8 y 1 a σ 1,4. En x1000, y286→287, la original sube +4,55 y el retoque pasa de −2,67 a −4,20. El brillo no continúa en el sentido de la cara.
- **D5**: sin inversiones nuevas al umbral, pero el descenso se adelanta y se concentra. En y259, a σ 0,8, el mayor descenso de x1257 a x1263 está en x1259→1260 (−8,48) en 1036, frente a x1261→1262 (−18,67) en el original. En x1262→1263, 1036 ya cae solo −1,38 frente a −11,19. No acercar el pico de claridad: el problema es el enlace hacia la sombra del cuero, que sigue protegida.
- **B2/C2**: B2 no añade inversiones a ninguna escala. C2 añade una a σ 0,8 en y237, ninguna a 1,4; conservar ambas como pistas locales, no como aceptación.

Método reproducible: desde scripts/, ejecutar `python diagnostico_continuidad_pos1036.py ORIGINAL RETENIDA CANDI../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_pos1036.csv SALIDA.csv`. Control 992 contra sí misma: cero inversiones nuevas. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_continuidad_pos1036.py). No sumar esta medición como prueba; 29/100, 992 retenida, máster intacto.
