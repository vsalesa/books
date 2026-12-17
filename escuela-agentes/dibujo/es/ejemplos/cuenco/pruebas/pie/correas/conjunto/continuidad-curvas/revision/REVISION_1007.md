# Diez correcciones con muestras separadas 1007

**17 dic., 05:30 Madrid · Diez correcciones con muestras separadas 1007 · 5 cotejos desde la 1002 mostrada a las 19:45 (54 desde la lámina 953).** 3725 px vs 999. B1, B4 y C3 recuperan contraste en recorte; C4 conserva la curva. A2 aún se ve como una pieza pegada, así que no se adopta. 992 retenida, máster intacto.

[![1007](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_RECORTES.jpg) · [Mapa previo / Prior map](REVISION_1006.md#seis-transiciones-de-material) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1007.csv) · [Paleta / Palette](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/paleta_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_donantes_1007.py) · [Gradientes / Gradients](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/gradientes_material_1007.csv) · [Sondas / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_fijo_1007.csv)

**Método.** Una sola salida tras revisar los 18 puntos. Se usaron muestras explícitas de cada material, separadas por curvas de contacto. Se arrastraron sólo fragmentos geométricos parciales de 1006 en A3/A5/B4/C4; no se contó ese arrastre. 999 es el control para el rojo; 1006 aporta comparación y no se adopta. Se conservaron D5, el canto de la suela fuera de las caras receptoras, los largos y la trama. Sin píxeles de pigmento copiados del original.

- (corrección) **A2:** se recupera parte de la caída en x1045/y243 (−2,53→−7,34; referencia −15,68), pero el arco se ve como un añadido de cuero sobre el paño en el pie entero. No válido.
- (corrección) **A3:** el canto piel–cuero cae −10,56 frente a −5,59 anterior (referencia −24,55) en x1064/y347. El relieve baja mejor, pero al final del tramo queda una unión rígida.
- (corrección) **A4:** y367 baja de un salto superior a +77 en 1006 a +39,88 (referencia +8,81, σ1). El ribete aún destaca. Parcial.
- (corrección) **A5:** en x1069 la salida de la pestaña queda en +43,64 (referencia +77,51) sin tocar y≥398. Parcial.
- (corrección) **B1:** cara a sombra en x1123 +14,04→+29,73 (referencia +40,53). Mejor en recorte, aún no equivale al cruce entero.
- (corrección) **B4:** en x1213 la subida pasa de aproximadamente 0 a +47,76 (referencia +75,20), sin deshacer el control x1206. Falta integrar la salida con el plano de plantilla.
- (corrección) **C2:** en x1210 el labio recupera el signo (cae −8,99, referencia −37,25), pero se pierde fuerza a la salida. Parcial.
- (corrección) **C3:** en y247 el frente a sombra recupera +48,89 (1006 +5,83; referencia +47,64); vuelve a leerse el relieve, pero sigue pendiente el giro completo.
- (corrección) **C4:** en y215 la diferencia cae de más de +127 en las sondas 1006 a +76,02 (referencia +76,50, σ1). La curva apenas cambia: cuatro de seis posiciones de pico se conservan; las otras dos se desplazan 1 px. Evidencia parcial, no integrado.
- (corrección) **D4:** en x1264 el paso hacia la plataforma sube a +29,26 (referencia +62,79); el apoyo aún se ve demasiado liso. Parcial.

**No adoptar la lámina.** El problema dominante sigue siendo A2: su borde no puede leerse como un recorte independiente del arco que baja sobre el empeine. El siguiente paso es comprobar el registro y las anclas de toda A por separado de sus sombras antes de repintar. No repetir el relleno de la misma loma. Conservar evidencia parcial de B1/B4/C3/C4. Las notas y el máster no cambian.

## Registro de A completa

**17 dic. / Dec 17 · 06:00 Madrid.**

El arco pegado de A2 podría ser un problema de registro global o de pertenencia de las formas. Para distinguirlos, cotejé la 999 y la 1007 con el original registrado sin mover ninguna imagen. Diez ventanas de 21×21 px: cuatro controles fuera de A, la yema del dedo reservada sin ajustar, y cinco zonas de A que abarcan el recorrido desde los dedos hasta el asiento. Comparé el patrón tonal tras quitar la iluminación lenta, con correlación normalizada y traslaciones enteras de ±10 px. Sonda aceptada solo con correlación ≥0,55, margen ≥0,10 frente al mejor pico separado al menos 4 px, y sin tocar el borde de búsqueda.

- **Registro:** 0/4 controles externos aceptados en ambos estudios. La yema reservada llega a 0,813, pero su margen es solo 0,017. No hay evidencia para trasladar A (ni prueba de que el registro existente sea exacto).
- **A2:** el mejor cotejo de la cresta es 0,361 en 999 y 0,367 en 1007, ambos en el límite de búsqueda. El nuevo lóbulo no identifica el borde; no usarlo como ancla.
- **A3 y asiento:** el cotejo local fijo de A3 sube de 0,092 a 0,663, pero el máximo libre es ambiguo. Solo el asiento supera el filtro en ambos estudios, con soluciones distintas (−7, −6 y +3, −2 px). La ventana incluye la suela: no equivale a un desplazamiento del cuero.

Siguiente: trazar como guías distintas los contactos visibles piel–cuero y paño–fondo. Confirmar los bordes por su continuidad con la sección vecina, no por el pico tonal aislado. A2, A3 y A5 quedan abiertos, 0 cambios autorizados por esta medición y sin nuevo dibujo. 1007 descartada, 992 retenida, máster intacto. La prueba no altera pesos ni notas.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/registro_a_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/registrar_a_1007.py)

Reproducción desde cualquier directorio, con Python, Pillow, NumPy y SciPy:

```sh
python registrar_a_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > registro_a_1007.csv
```

## Contacto visible de A1

**06:30 Madrid.**

La salida de A sobre los dedos deja ver un contacto oscuro de cuero y piel, distinto del giro superior de A2 contra el paño. Sin forzar un traslado de A, muestreé ese contacto en ocho estaciones, tres columnas por estación (−2/0/+2 px) y dos escalas (σ1 y 1,8). Se descarta el pico de subida inferior a 2,8 niveles/px, o con competidor separado ≥4 px y al menos el 80 % de su fuerza. Una estación exige 5 de 6 sondas y dispersión ≤4 px. La medida vertical describe la posición de una transición tonal visible, no anchura ni desplazamiento perpendicular.

- x950 y x960: conservar inicio (313/307 en ambos estudios frente a 312/307).
- x970–980: la transición está más abajo (306,5/304 frente a 303/302). Es una sola candidata de continuidad, no dos cambios. Verificar la unión con la sombra bajo el cuero antes de fijar la guía.
- x990–1000: referencia ambigua (3/6 en x990; rango de 8 px en x1000). No interpolar ni ocupar esa piel con cuero.
- x1010–1020: las transiciones están en 301,5/302 frente a 300,5/298,5. El segundo tramo cambia de pendiente al entrar en la vuelta; verificar rama visible antes de agruparlo con A1. No contar otro cambio.
- A2 no hereda estos anclajes: su cresta toca paño, piel y fondo, no la yema que define esta serie. No repintar la loma ni extrapolar el contacto de A1 a esa cresta.

**Estado:** A1, candidata por perfilar y confirmar, no ejecutada. Criterios F1b (1,10 nominal) y P3c (0,50 nominal), sin doble penalización, nota intacta. 1007 sin adoptar; 992 retenida, máster intacto. Siguiente: cerrar un empalme visible entre A1 y A3, o dejarlos separados donde haya oclusión, y verificar los demás IDs antes de pintar.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/recorrido_a1_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/recorrido_a1_1007.py)

```sh
python recorrido_a1_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > recorrido_a1_1007.csv
```

## Enlace entre A1 y A3

**07:00 Madrid.**

Nueve normales fijas giran de vertical a horizontal (piel hacia cuero), con tres desplazamientos tangenciales (−2/0/+2) y dos escalas (σ1/1,8). Se buscan por separado la bajada tonal inicial y la subida 2–11 px después; mismos filtros de fuerza, unicidad y dispersión del diagnóstico previo. La distancia entre dos respuestas no es el ancho de la correa.

- **A1, inicio del giro:** en x1028/y301 la caída va de −2,5 a +3 px entre estudio y original, y el retorno queda a 4 frente a 7 px. x1036 confirma un desfase de 5 px de la primera transición. Refuerza la candidata A1; no añade otro cambio.
- **Sin puente:** x1043, x1050 y x1055 no dan un par estable en el original. La continuidad de la sombra no justifica trazar allí una línea de cuero. No unir A1 y A3 por interpolación.
- **A3, vuelta interior:** en y331/339/347 la primera transición de 1007 está a +0,5/+1/−1 px de la original (999: −5,5/−3/−4), pero no tiene retorno fiable en ninguna de las tres normales. El original sí retorna a 4,5/6/5 px. Preparar **(corrección) A3**, recuperar relieve del retorno sin mover la primera caída, sin ampliar su caja al tramo no medible y sin oscurecer toda la piel. Reusar 1007 como evidencia local, nunca como base aprobada.

A1 y A3 son dos intervenciones distintas en preparación; no hay diez validadas ni dibujo nuevo. F1b (1,10 nominal), L5c (0,59) y P3c (0,50), sin doble penalización, nota intacta. 1007 descartada, 992 retenida, máster intacto. Siguiente: llevar la misma separación de borde y sombra a una unión independiente de B o D antes de acumular más cambios en A.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bisagra_a_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/bisagra_a_1007.py)

```sh
python bisagra_a_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > bisagra_a_1007.csv
```

## Contacto de B1 y apoyo de D4

**07:30 Madrid.**

Medí por separado posición y subida tonal en cinco normales de B1 y cinco de D4. Por normal: tres desplazamientos tangenciales (−2/0/+2) y dos escalas (σ1/1,8). Suprimí picos débiles (<2,8 niveles/px) o ambiguos (competidor separado ≥4 px con ≥80 % de su fuerza). Se exige 5 de 6 sondas y dispersión ≤4 px. La subida usa muestras a ±3 px del pico; no mide anchura ni equivale al contraste de toda la cara.

- **B1:** el único punto común estable, x1116/y309, conserva el pico a +5 px de la normal en las tres imágenes. La subida sube a 94,70 en 1007 frente a 89,67 en 999 y 80,02 en el original. Proteger posición y no aumentar aquí el contraste; el pico nuevo en x1132 no tiene homólogo aceptado. No contar B1 en el próximo lote sin otra ancla.
- **(corrección) D4:** la 1007 recupera cinco posiciones estables dentro de 1 px de las del original (999 solo una de cinco). La subida en esas posiciones es 15,48–28,13 frente a 39,96–70,88 en el original. Preparar recuperar el paso de luz, sin mover el borde de la suela ni extender la rampa al flanco D5. La alta lectura distal de la meseta de 1007/999 no autoriza aclarar toda la plataforma. Solo evidencia local: la lámina entera sigue descartada.

**Preparación:** A1, A3 y D4 son tres correcciones distintas; todavía no hay diez verificadas para dibujar. Rúbrica L5c (0,59 nominal), P3c (0,50) y P5a (0,40), sin doble penalización, nota intacta. 992 retenida, máster intacto. Siguiente: cotejar el apoyo de B4 y la cara frontal C3 con controles vecinos protegidos. El archivo inicial sigue cerrado en la 1007: este diagnóstico no añade prueba.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_contactos_b1_d4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_contactos_b1_d4.py)

```sh
python separar_contactos_b1_d4.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > separar_contactos_b1_d4.csv
```

## Salida B4 y cara frontal C3

**08:00 Madrid.**

Doce normales fijas, seis por zona. Mismos desplazamientos tangenciales, escalas y filtros que en B1/D4, para separar posición, subida del contraste a ±3 px y mesetas vecinas. Una ventana sin una transición estable se deja vacía; no se ajusta la sonda para encontrar un resultado.

- **(corrección) B4:** en x1193–1213 la 1007 conserva cinco posiciones dentro de 2 px de la referencia (999: de 2,5 a 5 px de desvío en las tres comparables; otras dos no estables). A la 1007 le faltan todavía 13,7–29,4 niveles de subida en las mismas normales, según estación. Conservar su recorrido como guía geométrica y reconstruir solo el paso tonal hacia la plantilla en una nueva preparación, sin estirar la correa ni aclarar toda la cara. Proteger x1218: el original no da ancla distal.
- **C3:** el salto en y247 de la 1007 era un resultado de una sección fija, no una trayectoria. En estas normales, 1007 no tiene ninguna estación estable. En 999, y252–255 da picos de +1/+2,5 contra −3/−3 en la referencia; la primera transición está entre 4 y 5,5 px hacia el lado claro. No rellenar ni prolongar y247: en y246–249 la referencia no resuelve la misma rama. Separar el giro inferior del frente central antes de autorizar una corrección.

**Preparación:** cuatro cambios distintos en diagnóstico (A1, A3, B4 y D4). No se repinta ni se añade prueba al contador desde 1007. C3 pendiente, sin acreditar mejora conjunta; 992 retenida, máster intacto. Rúbrica F1b (1,10 nominal), L5c (0,59), P3c (0,50) y P5a (0,40) sin doble penalización, nota intacta. Siguiente: identificar qué parte de C3 no comparte rama con el nudo y contrastar C2 y el borrón D5 por separado.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_contactos_b4_c3.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_contactos_b4_c3.py)

```sh
python separar_contactos_b4_c3.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > separar_contactos_b4_c3.csv
```

## Labio C2 y flanco del borrón D5

**08:30 Madrid.**

Medí diferencias de luminancia en muestras vecinas, con mediana transversal de tres píxeles, en crudo y con σ1,15. Comparé el original registrado, 999, 1005 y 1007. No usé el rojo como borde ni interpreté la diferencia como ancho.

- **(corrección) C2:** en y229→233 hay una caída continua en x1206–1214 en el original (−20,98/−36,72/−41,81/−37,51/−16,01 en σ1,15). En 999 toda esa banda sube; en 1007 el centro x1210–1212 recupera un poco la caída, pero x1206–1208 sigue subiendo. Delimitar el labio entre x1206–1214 y mantener los extremos: x1202 aún debe subir, x1216 casi plano. El tramo vecino de control y221→225 no sigue la misma señal. No hacer otra mancha oscura ni extender a C3.
- **(corrección) D5:** separar el velo de piel del contacto pegado a D, no cambiar el contorno. En y273–275, la diferencia x1262−x1254 sube en el original (+8,09/+6,79/+3,15 suavizado) y baja en 999/1007 (−4,61/−4,12/−4,53). La 1005 recupera el signo (+1,67/+4,78/+3,63), sin alterar en crudo el control independiente x1270−x1266. Usar solo como evidencia para reconstruir el plano de piel en y273–275; proteger x≥1267, y≤272 y la salida y≥277. En y276 ya no hay subida en el original. No volver a borrar todo el halo ni tocar D3.

**Preparación:** seis correcciones distintas (A1, A3, B4, C2, D4 y D5), aún sin ejecutar. Rúbrica C2 L5c/P3c; D5 L5c/P5a (nominales 0,59/0,50/0,40; no sumar dos veces el mismo fallo), nota intacta. C3 aún pendiente de una rama comprobable. No suma al contador de archivado; 992 retenida, máster intacto. Siguiente: documentar el remate A4/A5 contra el canto y revisar C3 y el giro exterior C4 sin alterar curvas verificadas.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/labio_y_borron_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/labio_y_borron_1007.py)

```sh
python labio_y_borron_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png SUPERFICIES_1005_ESTUDIO.png DONANTES_1007_ESTUDIO.png > labio_y_borron_1007.csv
```

## Ribete A4 y asiento A5

**09:00 Madrid.**

Medí doce alturas de A4 y ocho secciones de A5, en crudo y con σ1,15, usando la mediana de bandas fijas. Cada lectura principal tiene una lectura vecina y un control protegido. En A4 son bandas x1107–1110, 1114–1117, 1120–1124 y 1126–1129. En A5 son tramos y382–384, 388–390, 391–393, 398–400 y 401–403. Son diferencias tonales, no medidas de anchura.

- **(corrección) A4:** atenuar solo el ribete inferior y366–372. En el original la lectura principal pasa de +20,98 a −19,12; 1007 queda entre +60,96 y +74,67. En cambio, en y354–362 el original necesita más contraste que 1007: no suavizar toda A4 ni desplazar el contorno. Recuperar la transición del cuero en el receptor próximo, no copiar ni pintar sobre x1126–1129.
- **(corrección) A5:** recuperar la separación entre la pestaña y la plantilla en x1068–1070. La subida entre y391–393 y y398–400 es +88,69/+90,79 en referencia, −15,12/−26,85 en 999 y +45,04/+42,18 en 1007. Preparar el lado de cuero (y<398), protegiendo la banda de suela: el control y401–403 vs y398–400 se conserva cerca del original en esas dos estaciones. No extrapolar a x1072–1076: ahí cambia el control de suela o la lectura cae.

**Preparación:** ocho correcciones distintas (A1, A3, A4, A5, B4, C2, D4 y D5). No se repinta ni cambia el contador del archivo. Rúbrica A4 L5c/P3c; A5 P5a/L5c (0,59/0,50/0,40 nominal; no sumar dos veces). 1007 descartada, 992 retenida, máster y nota intactos. Siguiente: cerrar C3 y C4 solo con anclas continuas, o buscar otros cambios independientes, y pasar por los 18 IDs antes de dibujar.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_a4_a5_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/remates_a4_a5_1007.py)

```sh
python remates_a4_a5_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > remates_a4_a5_1007.csv
```

## Cresta C3 y vuelta interior C4

**09:30 Madrid.**

Medí bandas de luminancia y contrasté la forma en el original registrado, 999 y 1007. Usé medianas de 3 px en crudo y σ1,15. La lectura de cada cara se apoya en el flanco contiguo pero no lo convierte en límite de material.

- **(corrección) C3:** el pico en y247 de la 1007 pertenece al cabo que cae, no a la cresta del nudo. La cara que falta está en x1236–1240/y229–235: frente al flanco x1243–1246, el original da +18,10 a +35,81 (suavizado), y 999 y 1007 dan signo negativo en las cuatro estaciones. En y229/231 el flanco izquierdo también sostiene la cresta, +81,00/+55,92 frente a +3,83/+7,33 en 1007. Reconstruir allí el relieve con dos flancos sin copiar píxeles de la referencia. Proteger y≥238 y la rama del cabo; no prolongar el parche del estudio anterior.
- **(corrección) C4:** la vuelta interior reparte el claro entre y214–216→220–222 y y220–222→225–227. En x1264/1266 la referencia reparte +17,79/+36,23 y +16,10/+19,97; la 1007 adelanta el claro (+45,22/+6,78 y +38,87/+13,55). Redistribuir el avance del claro en la cara interior, no repetir la corrección del borde exterior de y215. Bloquear el canto x≥1273 y contrastar el cambio posterior de y232–234. No aplicar un gradiente uniforme a través de x1268: allí deja de subir en la referencia.

**Plan conjunto:** diez cambios distintos antes de pintar. Se conserva el mapa A1–D5 vigente. Antes de ejecutar, verificar que las máscaras no invadan cara, sombra o control de otra zona; si una se cae, no dibujar por debajo de diez. No hay cambio en el contador del archivo. Rúbrica F1b (1,10 nominal), L5c (0,59) y P3c (0,50); no subir nota por sondas. 992 retenida, 1007 descartada, máster intacto.

### Revisión de los 18 puntos

- (corrección) **A1:** Sí: corregir el contacto corto x970–980; no unir las ramas ambiguas.
- **A2:** No: la loma de 1007 no tiene borde homólogo.
- (corrección) **A3:** Sí: recuperar la salida de sombra y331–347, manteniendo el borde.
- (corrección) **A4:** Sí: suavizar solo el remate inferior y366–372.
- (corrección) **A5:** Sí: separar pestaña de plantilla en x1068–1070; suela protegida.
- **B1:** No: x1116 cabe en la misma posición; no hay otro ancla.
- **B2:** No: conservar el ancho comparable y el arco.
- **B3:** No: la referencia de salida está cubierta; no extender la diagonal.
- (corrección) **B4:** Sí: recuperar contraste sobre el recorrido x1193–1213; extremo protegido.
- **C1:** No: la raíz no se distingue del plano vecino.
- (corrección) **C2:** Sí: recuperar la caída del labio en x1206–1214.
- (corrección) **C3:** Sí: rehacer el relieve superior x1236–1240/y229–235 sin tocar el cabo.
- (corrección) **C4:** Sí: desplazar el contraste a la transición interior x1264–1266 sin mover contorno.
- **D1:** No: falta ancla homóloga estable en el arranque.
- **D2:** No: no repetir el traslado que introduce escalón.
- **D3:** No: conservar el giro interior y la separación respecto a D5.
- (corrección) **D4:** Sí: reforzar el paso de luz sin mover el asiento medido.
- (corrección) **D5:** Sí: y273–275 en piel, sin invadir el contacto ni D3.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_c3_c4_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_c3_c4_1007.py)

```sh
python caras_c3_c4_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > caras_c3_c4_1007.csv
```
