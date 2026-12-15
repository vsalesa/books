# Diagnóstico y método de prueba · cuero de la correa A y base de la sandalia

**15 dic., tanda 10:00 Madrid · Caras homólogas y apoyo del talón de D 897–901 · 17 cotejos desde la lámina 884.** 901 retira gran parte de la cola oscura que invadía la piel y separa tres caras del talón. La vuelta de D se lee mejor, pero aún no entra en la plantilla con naturalidad y el tramo de terreno junto al talón sigue demasiado claro. Estudio sin integrar; 889 se conserva como control tonal, 690 como control general y el máster intacto. [Ficha](../../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#caras-homólogas-y-apoyo-del-talón-de-d-897901).

**13 de diciembre de 2026 · control de estudio 452.** Se conserva la parte de A que ya cubre el empeine. Esto no aprueba la textura, el contacto con la base ni la suela. No se toca C ni el montaje maestro. La hoja siguiente es un diagnóstico, no una variante pintada.


> **Precisión posterior:** Víctor identifica la cara como cuero gastado con degradados y brillos, y el aspecto deshilachado como hilos de la unión. Señala costuras con brillos en los dos cantos. Se cotejan como tres componentes: modelado ancho del cuero, desgaste y reflejo del canto, e hilo que emerge en cada costura. Hacer seguimiento visual de ambas antes de pintar; dejar como no visible lo que tape la perspectiva. Esta corrección no cambia la silueta que ya cubre el pie.

![Original, estudio y superposición al 50 % para tres zonas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_DIAGNOSTICO_MATERIAL.jpg)

[Script de la hoja de diagnóstico](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/diagnostico_correa_a_material.py). Mismo tamaño por fila y anclaje local para el asiento; el resto usa la alineación del pie. La superposición localiza diferencias; no es una medición subpíxel ni una fuente de pintura. Los recortes ampliados se leen junto al pie entero de los cotejos previos. No se identifica el material exacto de cada capa del original a partir de una imagen.

| Zona | Original | Estudio 452 | Acción y señal de aceptación |
| --- | --- | --- | --- |
| Cara sobre el empeine | Parches de claro y oscuro de tamaño medio; trazos con dirección cambiante siguiendo el giro. | Un degradado largo, casi sin cambios internos; pequeñas rayas horizontales en el flanco no modelan volumen. | Pintar primero tres o cuatro grupos tonales de tamaños desiguales sobre la misma silueta. Se deben leer al tamaño del pie y la transición no debe parecer estampada. **L2d (0,67)**. |
| Arista y cara inferior | El canto recoge luz a trechos. Debajo hay un oscuro que gira y se pierde; las fibras o roturas visibles son puntuales. | Un arco suave sin distinción clara de canto e interior. | Separar cara, canto y vuelta en máscaras, sin añadir otra banda. Romper la luz donde cambia el plano, con microsombras solo donde hay relieve. **M2b (0,80), L2g (0,45)** en señales distintas. |
| Asiento en la plantilla | La correa interrumpe el borde; la sombra de contacto es localizada, con variación de borde y pequeños claros que reaparecen fuera del asiento. | El cuero acaba contra una línea clara casi continua y el pie parece separado del cuero y de la base. | Reconstruir primero la unión: oscurecer en el punto de contacto y recuperar el claro al salir de él. Si persiste un hueco luminoso en el contacto, no pasa aunque la textura mejore. **P5a (0,40)**. |
| Plantilla y pespunte | Franja superior perceptible, con espesor y variación; puntadas, huecos y luces cambian de dirección y visibilidad en el giro. | Línea clara de separación y puntadas muy similares, especialmente en el tramo delantero. | Separar la superficie superior del canto; dibujar grupos de puntadas parcialmente gastados y ocluidos, siguiendo la perspectiva. Deben leerse como hilo sobre una superficie, no como una cremallera. **M2d (0,80), M4a (0,50)**: continuidad en solape y desgaste, respectivamente. |
| Canto inferior de la suela | Masas oscuras longitudinales, rotas por zonas de abrasión; transición desigual a la sombra apoyada. | Bandas lisas de grosor visual muy constante, con borde uniforme. | Reconstruir dos o tres masas a lo largo de la suela con interrupciones justificadas por giro y roce. El grano va al final. No modificar la silueta. **M1d (0,80)** para distinguir relieve superficial del grano de papel. |

Pesos nominales de la [rúbrica vigente](../../../../../../../../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md), v2 (F20 L22 P13 N12 M16 C10 I7). No asigno peso efectivo ni nota de progreso: esta hoja diagnostica, todavía no hay corrección validada. No puntúo dos veces un mismo hueco, ribete o desgaste.

## Por qué iterábamos sin acercarnos

1. El método amplió la correa remuestreando una cara ya suave; las pruebas siguientes heredaron ese volumen liso. Una trama de alta frecuencia no recupera cambios de plano suprimidos.
2. En 454–456 el gradiente al asiento dejó una superficie más clara pero no un apoyo convincente. En 457–459 el rayado se acumuló en el centro y pareció cepillado. En 460–462 los poros y claros de roce se veían al ampliar, pero se perdían en el pie entero. No son tres caminos hacia el mismo arreglo: descartan respectivamente **gradiente genérico**, **rayado repetitivo** y **microdetalle sin estructura**.
3. Variar intensidad o anchura dentro de esos modelos aumentó el número de intentos sin cambiar la causa. El criterio de continuar no es acumular cotejos: es que el error objetivo disminuya sin empeorar el pie.

## Nuevo ciclo de práctica

- **Primera prueba:** recorte corto del asiento, fijar contorno de A y separar cara, canto, sombra de contacto y plantilla. Sin grano. Control 452; comparación a tamaño natural y al tamaño final del pie, con y sin superposición. Pregunta de aceptación: ¿se lee dónde entra la correa y qué plano tapa a cuál, sin borde doble ni hueco de luz?
- **Segunda prueba:** con el asiento fijado, reconstruir masas irregulares sobre la cara visible del empeine. Trabajar una variable por vez: primero valor/forma de los parches, luego dirección, por último microrelieve con claros interrumpidos y sombra propia corta.
- **Tercera prueba:** separar plantilla, puntadas y canto de suela. Construcción tonal primero, irregularidad y desgaste después; solo entonces añadir grano compatible con piel, cuero y suelo.
- **Regla de cambio de enfoque:** tras dos pruebas comparables con el mismo fallo sin mejora a tamaño final, no variar más el mismo parámetro. Revisar la lectura del original, cambiar de hipótesis (por ejemplo, de ruido a planos), o pasar a la otra zona. Conservar un único control por zona; registrar observado → cambio → resultado y explicitar qué queda fijo. Para avisar al usuario se mantiene el mínimo de diez cotejos distintos y una mejora visible; el diagnóstico no cuenta como variante.

## Retrospectiva 869: el recorte mejoró, la sandalia no cambió de lectura

La 869 atenuó dos tramos de la junta entre la plataforma y el canto. En recorte se ve el claro nuevo; en el pie entero aún parece una tira añadida. La cara de cuero, sus vueltas, el cosido y el apoyo no se reconstruyeron junto a la suela. Este cotejo no demuestra que la observación por trozos sea mala: demuestra que usé el recorte y la máscara como límites del cambio. También seguí refinando la misma hipótesis tonal pese a que no cambiaba la lectura del conjunto. El rojo comprobó alcance, no correspondencia. Parte del diagnóstico de material y la falta de ambición provienen de Víctor; no cuentan como detección autónoma.

- [x] **Fallo y causa revisados.** Observación incompleta de la relación entre capas al alejarse; ejecución e integración demasiado parciales. La instrucción «una variable por vuelta» ya escrita reforzaba el fallo.
- [ ] **Siguiente candidato.** Cotejar el pie entero, el cruce cuero–plataforma–canto y sus microrecortes. Ampliar la región si se corta la caída de luz o el recorrido de una fibra. En el mismo candidato reconstruir el giro y el apoyo, la jerarquía clara de la suela, el sepia local, gradientes y sombras, haces de caña con cuerpo, desgaste del cuero y cosido cuando sea visible. Proteger trayectoria de las tiras, piel no intervenida, silueta y máster.
- [ ] **Prueba antirregresión.** Comparar original, 690 y nuevo sin marcas a escala de pie, y al 100 % en punta, centro y talón. La suela no debe parecer un ribete; los haces deben doblar o perderse en la junta; el cuero debe leerse como pieza cosida, no como una banda plástica. Registrar qué zonas se preservan, qué queda pendiente y qué hipótesis cambiar si no pasa. No subir notas por píxeles cambiados ni por número de variantes.

La regla transferible vive en el bucle principal; el ejemplo y su evidencia permanecen aquí. Esta revisión aún no acredita una mejora visual integrada.

## Plan y bitácora de calidad por acción

La 874 es la primera evidencia para este registro, no una aprobación. Los criterios de abajo son verificables; no se atribuyen a la prueba tolerancias numéricas que no se fijaron antes. N1 = rasgo, N2 = unión, N3 = pieza completa, N4 = salida en la escena.

| ID · acción del plan | Hecho en 874 | Medición frente al objetivo | Estado · próxima acción |
|---|---|---|---|
| P-01 · A + plantilla + canto: espesor sin ribete y cuero cosido | Se repintaron juntos cuero, giro, plantilla y haces. | N1: mediana Y de plantilla 178,27 y canto 161,56 frente a A 159,48; cumple la jerarquía local. N2–N3: luces discontinuas, pero la caña no abraza el labio y la costura no se lee. N4: no evaluado en la escena final. | [ ] En prueba · rehacer continuidad y atados. |
| P-02 · A/B + empeine: extremo asentado sin halo | Se probó un remate más ancho y sombra sobre el plano receptor. | N1: extremo visible frente al control; N2: parece añadido en la unión; N3: no se lee el apoyo en el pie entero; N4: no evaluado. No se midió anchura de sombra. | [ ] En prueba · reconstruir el plano desde el nacimiento de B y volver a revisar ambos lados. |
| P-03 · D + talón + suelo: apoyo natural | Se ensayó la vuelta de D y un contacto local; no se repintó el suelo. | N1: se distingue la vuelta; N2–N3: el remate no se integra con la plantilla; N4: pendiente, no se comprobó la sombra en la escena final. | [ ] En prueba · incluir el receptor, la sombra y el canto. |
| P-04 · Dedos como grupo | Sin repintar. | N1–N4: no medidos en esta prueba. | [ ] Pendiente · comprobar forma, uñas, pliegues y contacto. |
| P-05 · C + tobillo + amarre | Sin repintar; banda C protegida. | N1–N4: no medidos para ese objetivo; protección confirmada por máscaras. | [ ] Pendiente · cotejar solapes, grosor del lazo y sombra sobre la piel. |

[Original, control y 874 en el cotejo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/imagenes/PIE_RECONSTRUCCION_INTEGRADA_COTEJO.jpg). El contraste local de P-01 no cierra el objetivo de material. La 690 sigue de control y el máster no se modifica.

**P-02 · 880:** 880 prolonga y ensancha B desde el cruce bajo A hasta la plantilla. El extremo gana un oscuro de asiento en recorte, pero el pie entero aún muestra una tira demasiado ancha en la salida de A y una transición blanda en la plantilla. Estudio sin integrar; 690, control general; máster intacto. [Ficha](../../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#correa-b-desde-el-cruce-al-asiento-875880).

**P-02/P-03 · 884:** 884 estrecha la salida de B en el cruce de A y ensaya un apoyo más corto en el talón de D. La costura de B se distingue algo mejor en recorte, pero aún se ve un salto en la salida y el extremo de D sigue pareciendo un ribete. Estudio sin integrar; 690, control general; máster intacto. [Ficha](../../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#secciones-enlazadas-del-cruce-y-apoyos-b-y-d-881884).

**15 dic., tanda 09:00 Madrid · Dedos exteriores y valores por material 885–890 · 6 cotejos desde la lámina 884.** 889 baja medios tonos del cuero y de la cara de caña sin oscurecer toda la sandalia. 890 mantiene ese ajuste y conserva las uñas mientras trabaja el contacto de los dos dedos exteriores; aún no recupera su encaje natural. 889 queda como control tonal de estudio, no aprobación. 690 sigue de control general y el máster intacto. [Ficha](../../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#dedos-exteriores-y-valores-por-material-885890).
