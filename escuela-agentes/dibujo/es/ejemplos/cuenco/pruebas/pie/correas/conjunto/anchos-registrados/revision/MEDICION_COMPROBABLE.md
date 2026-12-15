# Medición comprobable, sin usar el rojo como borde

Inspiración técnica: [Grompone von Gioi y Randall, detector subpíxel Canny/Devernay](https://www.ipol.im/pub/art/2017/216/). Se reutiliza la idea de localizar el máximo del gradiente con interpolación, no su implementación completa.

- Se conserva el registro de la referencia y las normales conocidas de la 981. El intervalo ancho de búsqueda identifica dónde buscar; nunca se usa como resultado. Para una zona nueva, verificar anclas homólogas independientes antes de medir. La alineación local de este caso no se recalibró.
- Mide sobre las imágenes limpias, con cinco líneas vecinas y dos escalas de suavizado. Rechaza bordes que no concuerdan, sean poco contrastados, tengan un rival comparable o estén ocultos. El rojo indica dónde inspeccionar, no identifica el material.
- Informar por separado el ancho (borde derecho menos izquierdo), la posición (punto medio) y la separación respecto a otro elemento identificado. Comparar proporciones sobre la longitud entre anclas homólogas; no igualar coordenadas absolutas. El cociente «sobre el recorte» en el CSV usa una escala fija del caso y no mide longitud anatómica.
- En la normal B2, referencia ≈42 px, 980 ≈37 y 981 ≈36. La nueva lectura no sostiene que ya tuvieran la misma anchura. En D4, ≈19, 15 y 18 px: el ancho se acerca, pero el centro de 981 sigue desplazado ≈3 px en esa normal. La razón ancho D4/distancia entre centros B2 y D4 pasa de 10,1 % a 12,5 %, frente al 12,6 % de referencia. La distancia real entre contornos de cordón y D no se acepta: su borde no se separó con claridad. La referencia de C3 también queda sin justo valor por transiciones ambiguas.
- La prueba sintética usa 18 bordes de posición conocida, con error máximo de 0,031 px; los controles plano y oculto se abstienen. Esto valida el estimador en ese escenario, **no** garantiza esa precisión en la pintura. Los decimales del CSV son diagnóstico, no precisión garantizada. El resultado mide, no calca ni corrige la imagen. Se conserva la 981 sin aprobar, con el máster intacto.

[Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/medir_bordes.py) · [Lecturas por tramo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_981.csv) · [Proporciones entre anclas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_981_proporciones.csv) · [Distancia cuerda/D](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_981_relaciones.csv)

## Bordes visibles por separado

El filtro se aplica por lado a las imágenes limpias con las mismas normales, sin añadir nuevas coordenadas a ojo. Se exige detección en tres secciones consecutivas (a 2 px) en original y 982, y variación lateral máxima de 3 px en cada imagen. La lámina muestra las detecciones en cian (lado negativo de la normal) y amarillo (positivo); los puntos no son por sí solos bordes homólogos. El margen local de la tabla es la suma de los márgenes de los dos detectores, no una cota del error de registro.

- **A:** una detección estable por lado, en estaciones distintas (32 y 34 px). La marca izquierda de 982 cae en una transición de la piel; no sirve para calcular la anchura.
- **B:** en cinco pares del tramo próximo (12–20 px), el déficit medido cae de 4,22 a 0,62 px. Se concentra en el borde positivo y la lectura puede incluir la sombra de contacto; no justifica volver a ensanchar todo el tramo.
- **D:** el contorno exterior se puede seguir de 24 a 36 px del eje; en 982 queda entre 4,12 y 6,17 px hacia dentro frente al original registrado. Falta un borde interior fiable en ese tramo: es una diferencia de perfil, no una medida de anchura.
- **C y diagonal:** no intervenidas. No hay render nuevo, número de estudio ni cambios en el máster o en las notas.

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/BORDES_UNILATERALES_982.jpg) · [Datos](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/bordes_982.csv)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/revisar_bordes_unilaterales.py /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png bordes_982.csv
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/map_bordes.py /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png bordes_982.csv BORDES_UNILATERALES_982.jpg
```
