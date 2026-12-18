# Tanda tras 1018 · diez cambios medidos, sin render

18 dic. 2026, 13:00 Madrid. Base limpia 992, máster intacto, archivado 11/100. Diagnósticos: [contorno y apoyos](PROPIEDAD_CONTORNO_TRAS_1018.md) y [contactos interiores](CONTACTOS_TRAS_1018.md). Mismo mapa A1–D5 (B amarillo). Un solo render integrado cuando esté lista la reconstrucción; nada de variantes aisladas.

| ID | Decisión |
|---|---|
| A1 | Dentro · (corrección) reconstruir contacto del dedo sin alargar la sombra. |
| A2 | Fuera · controles externos no sostienen trasladar A. |
| A3 | Dentro · (corrección) unir piel y cuero con una arista. |
| A4 | Fuera · no hay ancla que distinga nervio y sombra propia. |
| A5 | Dentro · (corrección) separar remate oscuro de la cara de apoyo clara, sin cambiar longitud. |
| B1 | Dentro · (corrección) extender la cara iluminada solo hasta su límite medido. |
| B2 | Fuera · no repetir corrección local sin evidencia nueva de continuidad. |
| B3 | Fuera · la mejora local previa no justifica mover toda la curva. |
| B4 | Dentro · (corrección) separar contacto y plano receptor de la suela. |
| C1 | Fuera · conservar nudo y empalme estable como controles. |
| C2 | Dentro · (corrección) rehacer la cuña tras el valle sin tocar el valle. |
| C3 | Dentro · (corrección) rehacer cresta y flanco como una sección. |
| C4 | Dentro · (corrección) reemplazar la silueta, incluido el borde viejo. |
| D1 | Dentro · (corrección) rehacer contorno exterior preservando la diagonal interior. |
| D2 | Fuera · no unir a D1 hasta resolver luz frente a borde. |
| D3 | Fuera · el quiebro interior no es D5; preservar como control. |
| D4 | Dentro · (corrección) conectar el apoyo con la cara continua de la suela. |
| D5 | Fuera · el borrón sigue pendiente; no repetir aclarado amplio. |

**Décima corrección, A5.** Medianas verticales de 3 px en x1068, 1072, 1076 y 1080: en y389–391 el original da 85,6 / 90,4 / 155,5 / 76,1 y 992 da 170,8 / 195,9 / 177,6 / 162,4. En y397–399 el original da 165,7 / 166,3 / 186,7 / 173,3 y 992 da 155,3 / 152,3 / 146,1 / 130,3. La cara inferior es más clara en los cuatro cortes, mientras que en x1076 el remate de arriba se interrumpe: no pintar una línea oscura horizontal. Dejar x1076 como control y no alterar el extremo.

**Política de reconstrucción.** En C4/D1 desplazar la transición existente, no sumar luminancia sobre una segunda silueta. Remuestrear cada sección entre un control interior y uno exterior fijos con un único borde nuevo: coordenada donante monótona, cada extremo idéntico a 992, sin copiar píxeles de la referencia. En A1/A3/A5/B1/B4/C2/C3/D4 reconstruir cada perfil por caras, no por el píxel más oscuro. Primero reservar las zonas fijas por material (cordón, fondo, nudo y puntos de apoyo); después ensamblar con una sola salida.

**Control independiente del trazado exterior.** PCHIP entre y201/207/212/217/225/230 (C4) y y234/239/244/249/254 (D1), usando primer tramo de fondo >215 de 3 px. Cortes omitidos de ajuste y204/210/215/220/227 y y236/242/247/252/256: error frente al original ≤0,8 px; en 992, la estimación del borde viejo falla por 2 px en y220 y 1,24 px en y256. En esas dos filas no usar solo interpolación del borde viejo: contrastar el gradiente de entrada y respetar los controles del material. No confundir el umbral de fondo con la anchura del cuero.

**Aceptación.** Fuera de las diez huellas, ningún píxel cambia. Cortes no usados para trazar: una sola transición por silueta; no residuo cerca del borde viejo. Pie completo: el nudo y el cordón no se mueven, B4/D4 apoyan, no se alarga o acorta ninguna correa. Comparativa mismo tamaño original/992/estudio/rojo/superposición 50 %. Si falla a escala del pie, no sustituye a 992 aunque mejoren puntos medidos.
