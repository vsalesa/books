# Perfiles de las correas · 18 correcciones pendientes

**Seguimiento 987:** B2 y D5 probadas y parciales; las 18 casillas siguen pendientes hasta validar el contorno completo, 16 todavía no ensayadas en esta tanda. Los números del mapa de 986 se mantienen.

[Pie entero/rojo](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_PIE.jpg) · [B2](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_B2.jpg) · [D5](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_D5.jpg) · [Lecturas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/datos/medida_987.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/scripts/lote_curvas_987.py)

Superpuse el original registrado encima de la 986 al 50 %. Las columnas limpias ayudan a distinguir el contorno verdadero del doble borde de la superposición. La base para pintar sigue siendo la 982; en A hay un estudio local en 986. No hay un dibujo nuevo.

[Pie entero y recortes A, B, C y D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/COTEJO_CURVATURA_986.jpg) · [Mapa de las correas](../../../../../COMPARATIVA_ACTUAL.md)

[Mapa numerado A1–D5](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · Las etiquetas marcan dónde intervenir; D5 va en rosa.

**Orden:** primero silueta, continuidad del borde y apoyo; después trama del cuero, puntadas cruzadas e hilos visibles. No acortar la diagonal ni cambiar el ancho por defecto. Confirmar las curvas desde anclas visibles en ambos dibujos; las zonas tapadas no se miden.

## A

- [ ] (corrección) **A1** Curvar el arco sobre los dedos para que no se lea como una cuña plana.
- [ ] (corrección) **A2** Suavizar el quiebro entre la cresta del cruce y la bajada de A.
- [ ] (corrección) **A3** Dar continuidad al borde que baja junto al dedo gordo.
- [ ] (corrección) **A4** Redibujar el giro del borde opuesto antes de llegar a la suela.
- [ ] (corrección) **A5** Separar el remate inferior de A del hueco triangular de la plantilla.

## B

- [ ] (corrección) **B1** Hacer que B salga de debajo de A sin el escalón de entrada.
- [ ] (corrección) **B2** Unir los dos quiebros del borde superior en una curva continua.
- [ ] (corrección) **B3** Suavizar el cambio de pendiente del borde inferior a mitad del tramo.
- [ ] (corrección) **B4** Perfilar el remate para que apoye en la plantilla, sin acortar la diagonal.

## C

- [ ] (corrección) **C1** Regularizar el giro del borde superior al rodear el tobillo.
- [ ] (corrección) **C2** Quitar la ondulación del borde inferior en el tramo central, sin ensancharlo.
- [ ] (corrección) **C3** Hacer que ambos bordes entren en el nudo sin un quiebro.
- [ ] (corrección) **C4** Perfilar la vuelta visible detrás del nudo; no inventar la parte tapada.

## D

- [ ] (corrección) **D1** Separar el arranque visible de D del cabo que baja del nudo.
- [ ] (corrección) **D2** Reconstruir el arco exterior del talón como una curva continua, sin el escalón de la 985.
- [ ] (corrección) **D3** Quitar el quiebro interior de D separándolo del pliegue de la piel.
- [ ] (corrección) **D4** Definir dónde acaba D y dónde comienza el canto de la suela.
- [ ] (corrección) **D5** Limpiar el borrón gris junto al Aquiles, entre el cordón que cuelga y el borde interior alto de D. Conservar la sombra corta del cuero y no mover el borde.

En A/F1, el contacto no da dos bordes homólogos. En B, la lectura del borde inferior cercano puede incluir sombra de contacto. En D, el contorno central no basta para decidir dónde enlaza arriba. Comprobar estas tres zonas antes de pintar; agrupar las correcciones compatibles en una sola salida y revisar el mismo resultado por zonas y a tamaño de pie entero.

## Lecturas de uniones · 22:00 Madrid

[Lámina de sondas](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/SONDAS_UNIONES_987.jpg) · [CSV](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/datos/sondas_uniones_987.csv) · [Script reproducible](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/scripts/sondas_uniones_987.py). 25 cortes, perfil medio de tres líneas a dos escalas (σ 1 y 1,5 px), sobre original registrado y 987 limpios; la superposición se usa solo para comprobar la localización. El CSV conserva hasta tres picos por perfil y signo. Son transiciones de tono, no medidas de ancho, ni anclas automáticamente aprobadas.

- **B1 (P3c · 0,50):** dos subidas de luz compiten al salir de A; no se puede seguir el mismo canto en ambas imágenes. Buscar la unión en T de A, B y piel.
- **B3 (F1b · 1,10):** el aumento de luz en 987 es continuo; en el original se mezcla con sombra y relieve del canto. No trasladar la curva usando ese máximo.
- **B4 (P5a · 0,40):** entre x=1183 y 1189 el pico claro exterior casi coincide; otro pico más arriba sigue dentro del apoyo. No usar la franja clara de la suela como extremo de B.
- **D1 (P3c · 0,50):** el pico junto al fondo no identifica por sí solo dónde se separa el cabo. No hay un punto de unión homologado.
- **D3 (F1b · 1,10):** la transición oscura interior está a ±1 px en y=295/298 y unos 5 px hacia dentro en y=304 de 987, a las dos escalas. Conservar el tramo central como control y confirmar visualmente qué parte del desplazamiento es del cuero y qué parte es sombra antes de corregir el giro.

Pesos nominales de la [rúbrica](../../../../../../../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md); diagnóstico asistido, sin puntuación efectiva asignada ni cambios en el dibujo. Las 18 casillas siguen abiertas.
