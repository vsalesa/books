# Diagnóstico y método de prueba · cuero de la correa A y base de la sandalia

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
