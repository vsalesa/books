# Bodegón de frutas · primera prueba de transferencia


Estudio original en color: pera verde inclinada en primer plano, manzana roja detrás y limón a la derecha, sobre una tela que entra por abajo. Una luz lateral alta desde la izquierda. No es una copia de una obra ni una prueba ciega; es una práctica asistida por referencias y la skill. No se usó generador de imágenes ni se importaron píxeles de las obras.

![Bodegón de pera, manzana y limón](../../../common/ejemplos/bodegon-frutas/BODEGON_ESTUDIO.jpg)

## Pliegues más profundos y estaño mate sin veta

[Comparación y tres recortes](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg). El lino tiene valles más oscuros y desiguales, una cresta oblicua bajo el plato y bordes que salen o se recogen al girar. Se interrumpió la luz del canto de la mesa bajo los valles en vez de seguirla con un trazo continuo. En el plato se retiró la textura lineal que recordaba a madera pintada. Se oscureció la base y se usó pátina independiente, con reflejos difusos del entorno y destellos más cortos en el canto.

Se repitió el [control de cobertura de once regiones](COBERTURA_ENTORNO.json), con revisión visual en el tamaño del cuadro y en recorte. El contacto de las tres frutas sigue dentro del mismo plato; su posición no cambia. El reflejo frontal queda menos uniforme, aunque todavía admite una variación más natural.

## Plato de estaño, madera oscura y pliegues

[Antes y después con tres recortes](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg). El plato es un estudio de metal mate: cuerpo, fondo, ala y canto separados. La sombra corta de cada fruta cae sobre el metal; debajo del plato hay otro contacto y una penumbra que alcanzan la tela y la madera. El script comprueba que los tres puntos de apoyo queden dentro del plato. Se tomaron referencias del [plato de estaño de Pieter Claesz](https://www.nortonsimon.org/art/detail/F.1972.39.P/) y de la [mesa de madera y la bandeja de Zurbarán](https://musee.louvre.fr/en/what-s-on/exhibitions/zurbaran/selected-artworks/silent-lives), sin importar sus píxeles ni su composición.

Se oscureció la madera por planos, con juntas, veta y canto gastado, y se reforzaron los valles del tapete. La [cobertura](COBERTURA_ENTORNO.json) revisa once regiones. Sigue pendiente hacer menos uniforme el brillo del ala y dar más variación local a la veta y a la trama. El control de cobertura no certifica calidad artística.

## Mesa con canto, caída del tapete y control de detalle

- [*Still Life with Rummer*, Norton Simon Museum](https://www.nortonsimon.org/art/detail/F.1972.39.P/): cómo el lino cruza un canto real y cambia de plano. [*Still Life with Drinking Vessels*, National Gallery](https://www.nationalgallery.org.uk/paintings/pieter-claesz-still-life-with-drinking-vessels): diferencia de trama y brillo entre un lino grueso y un tejido más fino. Se tomaron estos principios, no sus escenas ni sus píxeles.
- Se hizo visible el canto y la cara frontal de la madera. El tapete ahora tiene una parte apoyada y otra que cuelga, con amplitudes y direcciones de pliegue distintas. La manzana conserva el perfil; la sombra de la cavidad alcanza una zona considerablemente mayor antes de oscurecerse hacia la raíz.
- [Comparación y prueba sin fruta](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_MESA_TAPETE.jpg) · [Control de cobertura de ocho zonas](COBERTURA_ENTORNO.json). El verificador comprueba que ninguna zona se haya omitido; el juicio visual se hizo aparte. Sigue pendiente afinar la veta de la mesa y evitar que los valles y la trama del tapete parezcan demasiado regulares.

## Ajuste de perspectiva: cavidad del pedúnculo

[Antes y después, con detalle](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PEDUNCULO.jpg). No se tocó la máscara de la fruta. Se compararon elipses de sombra en la piel, cambiando su anchura, altura aparente e intensidad. Se conservó la más abierta, con caída progresiva hacia la raíz y una media tinta en el labio cercano. El extremo superior del tallo se mantuvo; solo se prolongó su raíz hasta el fondo pintado. La prueba de diferencias del JPG queda limitada a esa zona; el resto del bodegón permanece igual. En la segunda revisión, la elipse interior pasó de semiejes 32 × 10 a 46 × 17 en el estudio; la raíz no se movió y el cambio visible quedó en el plano superior.

## Sombras propias, pedúnculo y piel del limón

[Antes y después con recortes](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_VOLUMEN.jpg). La manzana mantiene una curva suave arriba. La cavidad se construye con un plano inclinado oscurecido, una sombra más estrecha junto a la raíz del pedúnculo y una media tinta en la parte próxima, en vez de profundizar el recorte de la silueta. En las frutas se separó la sombra propia del rebote tenue que devuelve la superficie de apoyo. No se aclaró el contorno completo.

El limón gana algo de presencia sin mover el nivel de apoyo; el relieve de la piel pasa de poros finos a una mezcla de poros y abultamientos mayores. El detalle se concentra en el lado iluminado y se pierde hacia la sombra. Se comparó a tamaño del cuadro y ampliado, sin muestrear píxeles de la [obra de Zurbarán](https://www.nortonsimon.org/art/detail/F.1972.06.P/).

## Proporciones, apoyo y materiales

- La manzana gana altura manteniendo la base en su sitio. El limón crece en ambos ejes: de radios 98 × 60 a 118 × 76 en el dibujo de control. Se mantiene la forma de la pera.
- La sombra de contacto se coloca bajo el extremo visible de cada fruta, con una franja corta y oscura. La sombra proyectada se ensancha y pierde fuerza hacia la derecha. Se compara especialmente cómo quedan el limón sobre la madera y la pera sobre el tapete.
- Limón: poro de amplitud variable y pequeños relieves que reciben luz en un lado. La [ficha de *Bodegón con limones, naranjas y una rosa*, Louvre](https://musee.louvre.fr/en/what-s-on/exhibitions/zurbaran/selected-artworks/silent-lives) explica el contraste entre la piel granulada del cítrico y la mesa encerada; se tomó ese principio, no la composición ni los píxeles.
- Tapete: trama cruzada que sigue los pliegues, con un borde tejido que pierde continuidad. Madera: veta y un nudo localizado, sin enfocar toda la escena. El tejido se distingue en primer plano; el peso de los pliegues todavía admite mejora.

[Antes, después y recortes de apoyo, piel y trama](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_APOYOS.jpg).

## Ajuste del cuello de la pera

Suavizar toda la silueta había borrado la transición característica entre hombro, cuello y pedúnculo. La [lámina botánica «P. Léon Leclerc» de *Le jardin fruitier du Muséum*](https://upload.wikimedia.org/wikipedia/commons/a/ab/Le_jardin_fruiter_du_mus%C3%A9um_.._%28IA_lejardinfruiterd00deca_0%29.pdf#page=176) sirvió para separar la base redonda del estrechamiento alto. No se copiaron ni ese perfil ni sus píxeles. Sobre la pera del estudio se cotejaron tres inclinaciones: se eligió la más discreta, con asimetría distinta a cada lado. El vientre, la manzana, el limón y el entorno se mantuvieron. [Antes y después, con detalle del pedúnculo](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_CUELLO_PERA.jpg).

**Regla de observación:** conservar la curva que describe el volumen. Introducir irregularidad localizada por cambio de inclinación, abultamiento o apoyo, no una oscilación de amplitud regular en todo el contorno.

## Revisión de siluetas y entorno

- **Fruta:** se retiraron las ondulaciones rápidas del borde de la pera y la manzana. Se conserva asimetría de gran escala, la depresión del pedúnculo, la paleta y la dirección de la luz. Se cotejó contra el archivo anterior, no contra una fruta ideal.
- **Mesa:** primero se separó su plano del fondo por valor y temperatura; luego se añadieron vetas discontinuas, con mayor presencia en primer plano, y una junta tenue a la derecha.
- **Tapete:** dos bordes curvos, crestas y valles de distinta anchura, trama que sigue el giro, remate discontinuo y sombra corta sobre la mesa. [*Dish of Apples*, The Met](https://www.metmuseum.org/art/collection/search/437989) y [*Still Life*, Claude Monet, National Gallery](https://www.nationalgallery.org.uk/paintings/claude-monet-still-life) se usaron como referencias de caída de tela, no como fuentes de píxeles. La composición es propia.
- **Validación:** [antes, estudio actual y entorno sin fruta](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_ENTORNO.jpg). La mesa y la tela se distinguen sin la fruta. Una segunda pasada separó el mate irregular de la pared, las fibras horizontales interrumpidas de la madera y la trama del tapete que se curva con sus pliegues. No se aplicó enfoque global. La tela aún puede ganar peso y la sombra del limón seguir afinándose. Para revisar ese entorno sin frutas ni sus sombras: `BODEGON_SOLO_ENTORNO=1 python pintar_bodegon.py entorno.jpg`.

## Revisión de color

- [Chardin, *Still Life with a White Mug*, National Gallery of Art](https://www.nga.gov/artworks/53124-still-life-white-mug): observé amarillos y verdes dentro de las manzanas rojas, y brillos en la zona que recibe luz de la izquierda. Lo trasladé a manchas de color propio, no a tres gradientes monocolor.
- [Cézanne, *Still Life with Apples and Pears*, The Met](https://www.metmuseum.org/art/collection/search/435883): referencia complementaria de color quebrado sin reproducir su composición. [National Gallery, *Still Life with Apples and a Pomegranate*](https://www.nationalgallery.org.uk/paintings/catalogues/herring-2019/still-life-with-apples-and-a-pomegranate): el catálogo distingue piel sana de marcas por deterioro o insectos. Las marcas que pinté sugieren pequeñas picaduras, no pretenden identificar su causa.
- Apliqué tres cosas separadas: color propio verde, amarillo, rojo o pardo según la fruta; valores y brillo de una única luz alta a la izquierda; pocas picaduras con centro oscuro y contorno pardo irregular. La manzana recibe el reflejo más marcado; el limón queda más mate. No se usaron píxeles de los cuadros.
- Mejoran la variedad cromática y la lectura de la piel. La tela y el contacto del limón no se corrigieron en esta revisión; quedan para otra pasada. La versión anterior queda en el historial Git.

## Qué se tomó de cada referencia

| Fuente | Pregunta | Decisión propia |
| --- | --- | --- |
| [Paul Cézanne, *Still Life with Apples and Pears*, The Met](https://www.metmuseum.org/art/collection/search/435883) | ¿Cómo diferenciar fruta por contorno y manchas de color? | Base ancha y cuello inclinado en la pera; hombros anchos separados por la depresión del pedúnculo en la manzana. Colores quebrados dentro de cada fruta. No se importó la perspectiva múltiple de la obra. |
| [Jean Siméon Chardin, *Fruit, Jug, and a Glass*, National Gallery of Art](https://www.nga.gov/artworks/12202-fruit-jug-and-glass) | ¿Cómo unificar objetos distintos con luz lateral? | Una fuente alta a la izquierda; propia, proyectada y contacto son funciones distintas. Sin usar la cesta, la jarra, el vaso ni su distribución. |
| [Paul Cézanne, *Dish of Apples*, The Met](https://www.metmuseum.org/art/collection/search/437989) | ¿Cómo dar relieve a una tela por crestas y valles? | La tela conduce desde la base del encuadre hacia el grupo, sin reproducir el recorrido de los pliegues de la pintura. Los contrastes más fuertes se reservaron para el contacto. |

## Cotejos 

1. **Forma y apoyos.** Primera pasada: la manzana tenía un pico y las frutas flotaban. Se invirtió el hundimiento del pedúnculo, se estrechó la sombra justo en los contactos y se revisó el solape pera/manzana. Las tres frutas se distinguen en pequeño; el apoyo, especialmente el del limón, aún admite revisión.
2. **Plano y material.** Mancha más amplia en la manzana, marcas finas en la pera y puntos más pequeños y localizados en el limón. La textura del limón se empieza a diferenciar; los pliegues siguen demasiado regulares y la tela pide una trama más convincente.
3. **Conjunto.** La luz tiene la misma procedencia en todas las piezas; el resultado es una primera prueba de composición y no demuestra una calidad equivalente a la de un estudio de copia. Siguiente: comparar por separado el giro de la piel del limón y un único pliegue sin retocar toda la escena.

Reproducción local (Python, NumPy, Pillow y SciPy): `python pintar_bodegon.py BODEGON_ESTUDIO.jpg`. El script no necesita conectarse a internet ni descargar las referencias para reproducir la imagen. El resultado tiene semilla fija; los bytes pueden variar con versiones de las bibliotecas.

## Cotejo del plato mate

[Antes, después y plato sin fruta](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg). Tres pasadas con geometría y contactos fijos: reducir textura direccional y oscurecer el metal, concentrar la respuesta en la curvatura del borde, y aclarar solo tramos cortos del canto. El fondo del plato tiene reflejos amplios y apagados; la cara exterior oscura separa su espesor de la mesa. La pátina tenue no sustituye al modelado. Revisado en recorte y conjunto; sigue siendo un estudio pendiente de aprobación.

## Volumen del paño y desgaste del metal

[Cotejo anterior/actual y plato aislado](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg). El paño se modeló primero en altura: un pliegue oblicuo sobre la mesa y dos caídas desiguales sobre el canto. La luz sale de la orientación de esas pendientes. El tejido se deforma sobre ellas y su trama pierde fuerza en los valles. Para el plato se ensayaron pequeñas deformaciones localizadas del borde que interrumpen el reflejo, pátina irregular y unas pocas rayas separadas. [Referencia de materiales: Pieter Claesz, National Gallery](https://www.nationalgallery.org.uk/paintings/pieter-claesz-still-life-with-drinking-vessels). Sin reutilizar píxeles. Los tres apoyos de la fruta conservan sus coordenadas. Cotejado a tamaño completo y en recorte; reproducción local idéntica en dos ejecuciones.

## Pátina cromática irregular

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg). Cotejé tres intensidades con la forma, la luz y los soportes fijos: 0,55 apenas rompía el gris; 0,80 dejaba zonas pardas, azul grisáceo y gris ceniza visibles sin perder la lectura del canto; 1,18 hacía más evidente el cambio, pero algunas zonas parecían manchas superpuestas. Elegí 0,80. La pátina varía en tamaños y se concentra en zonas, no en vetas ni en ruido uniforme.

## Repintado por masas de color y valor

El [plato de las fresas de Pieter Claesz (National Gallery, NG2592)](https://www.nationalgallery.org.uk/paintings/pieter-claesz-still-life-with-drinking-vessels) se revisó en recorte: cara izquierda parda, fondo mucho más oscuro, claros cortos gris oliva en la curva interior y un filo fino irregular sobre una cara exterior oscura. No toda la diferencia es desgaste: varios cambios acompañan la curvatura. Se redibujó el estudio con esa jerarquía, sin reutilizar píxeles ni invertir la luz del bodegón. Se comparó a tamaño de lectura y en recorte: se eligió una separación fuerte entre las grandes zonas frente a la variante más tímida. [Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg).

## Reflejos difusos de la fruta

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg). El ejemplo de Claesz sugirió separar tres cosas: la pátina del plato, los claros del borde y el color que recibe de los objetos cercanos. Se compararon dos intensidades y se conservó la más visible: oliva debajo de la pera, rojizo bajo la manzana y dorado bajo el limón. Cada reflejo se ensancha y se apaga de forma distinta; ningún reflejo dibuja el contorno de la fruta. Se conservan las sombras de contacto y la forma del plato. En modo entorno se retiran los tres reflejos junto con la fruta.

## Vetas hacia el pedúnculo

[Antes y después, con detalle](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg). Se conservaron silueta, hueco y posición del tallo. Se probaron dos intensidades de vetas de pigmento, sobre todo en la pendiente delantera: curvas de diferente extensión, tonalidad, ancho y separación que convergen hacia el pedúnculo y se desvanecen en la sombra. La más intensa parecía un abanico de rayas pintadas; se conservó la moderada. Regla transferible: una marca de superficie debe seguir el giro del plano; no sustituir el volumen ni cruzar en línea recta una transición de pendiente.

## Cavidad del pedúnculo a partir del ejemplo de Víctor

La referencia al óleo que aportó Víctor muestra el cambio de plano: pinceladas amarillas interrumpidas en el hombro y la pared iluminada; sombra cálida y muy corta en el fondo, bajo el tallo. Se ensayó la intensidad del fondo y luego se separaron pequeños planos claros en el labio anterior sin trazar un aro. Las vetas convergentes quedaron subordinadas al relieve. Se conservó la silueta y no se reutilizaron píxeles de la referencia. [Cotejo anterior/actual](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg).

## Cavidad asimétrica y perspectiva

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg). Se sustituyó la base elíptica por seis zonas de contornos distintos: hombro ocre, pared corta en sombra cálida, giro oliva, pared izquierda dorada, labio frontal claro y encaje oscuro del tallo. La boca tiene menos altura detrás del tallo y más caída hacia el observador. Se eligió el contraste moderado de las dos pruebas: el más oscuro volvía a leerse como una mancha negra. Forma exterior y resto de la escena sin cambios.

## Comprobación de profundidad por solape

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg). Se probaron dos intensidades manteniendo los colores y la silueta. Se prolongó el tallo hacia el interior y se ocultó su tramo final detrás del labio próximo. El borde delantero pasa de un quiebre claro a la izquierda a una transición perdida a la derecha; detrás de él queda una sombra corta separada del fondo. Se conservó la pasada menos contrastada para no dibujar una línea de corte regular.

## Pendiente del color hacia el fondo

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg). Se mantuvo la geometría y el solape del tallo. La pared iluminada baja del dorado al ocre a lo largo de una transición más ancha; el lado oliva gira más rápido hacia el marrón del fondo. La variante con gradiente más largo lavaba la pared; se conservó la más corta de las dos pruebas. El resultado se lee mejor ampliado que en la escena completa, así que no se da la profundidad por resuelta.

## Amarillo exterior más amplio

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg). Se amplió el amarillo sobre el hombro de manera asimétrica: se integra en el rojo por el lado iluminado y gira hacia amarillo verdoso en el otro. Se alargó el gradiente de la pared interior sin subir la luz del fondo. La variante de mayor extensión conserva la forma y se distingue mejor en la escena completa, sin crear un anillo alrededor del tallo.

## Piel satinada y porosa del limón, hombro dorado de la manzana

[Antes y después con dos recortes](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). En el limón, se separaron hoyuelos de distinto diámetro y agrupación, microrrelieve orientado a la luz y reflejo satinado que deja ver la piel. Los extremos conservan matices verdes y la cara en sombra pasa a ocre. Se conservó la intensidad de poro moderada; la alta competía con el volumen. En la manzana se amplió la zona exterior amarilla y se fundió con el rojo y el ocre sin alterar la cavidad. Se mantuvieron soportes, plato, tela y pera.

## Separación de los hoyuelos sobre la piel

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). En lugar de dispersarlos al azar sobre una imagen plana, se distribuyeron con una cadencia regular sobre la superficie curva y luego se proyectaron al dibujo. Cerca del contorno se comprimen en la proyección; se conserva una ligera variación en forma y orientación. Hay un centro hundido y un borde iluminado, con brillo satinado encima. Se compararon dos diámetros y se eligió el mayor porque se lee en el conjunto. La regularidad es un criterio de representación en este ejercicio, no una afirmación de que la piel real tenga distancias idénticas. La manzana no se modificó.

## Limón más grueso, hoyuelos oscuros y unión a la rama

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). Se amplió el eje corto de 81 a 97 y se compensó la posición vertical: el apoyo recalculado pasó de y=635 a y=640; sigue dentro del plato. Los centros de los hoyuelos pasan a pardo casi negro, acotado al interior; el borde y la respuesta satinada no se oscurecieron en bloque. Del ejemplo aportado por Víctor se tomaron únicamente el pezón verde y las franjas de la unión, manteniendo el dibujo verdoso, sin flor ni rodaja. Se añadieron cinco franjas cortas de tono que convergen hacia el pedúnculo, un trozo de ramita con dos hojas unidas por pecíolos y una pequeña superficie clara de corte. La lámina de cítrico en [Plantæ utiliores, lámina botánica](https://upload.wikimedia.org/wikipedia/commons/1/19/Plant%C3%A6_utiliores_%28IA_burnettplantae1842_1%29.pdf#page=88) sirvió para contrastar la relación entre rama, hojas y fruto, no para tomar píxeles. La manzana, la pera y el resto de la escena no se redibujaron.

## Corrección de la unión y contraste de los puntos

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). La rama anterior salía de la cara lateral. Se ancló aproximadamente 36 píxeles hacia dentro desde el extremo derecho y 7 por debajo del contorno superior local, donde confluyen las franjas; se acortó y se ajustó el pequeño corte claro a la escala de la rama. Se conservaron las posiciones y tamaños de los poros; se eliminó la capa oscura que los hacía parecer un patrón estampado. El centro vuelve a la fórmula suave anterior, con profundidad aumentada un 24 %. No cambian el volumen del fruto ni sus puntos de apoyo.

## Forma y orientación de las hojas

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). Los pecíolos salen de dos puntos distintos del tallo y orientan las hojas de manera desigual. Se sustituyeron las palas estrechas y quebradas por dos siluetas elípticas, con nervio curvo, transición tonal a través de la lámina y nervios secundarios apagados. Se conservó la paleta oliva y la colocación del tallo en la fruta. No se repintó la piel ni se cambiaron forma, apoyo o poros del limón.

## Tallo en el extremo, sin hojas

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). Se eliminó el conjunto de hojas y pecíolos. El minitallo y las franjas se anclaron al extremo proyectado del eje largo, no a la cara superior del fruto. El tallo conserva un pequeño corte claro. No se cambiaron contorno, poros, paleta ni apoyo.

## Tallo al ras de la punta

[Cotejo anterior/actual](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). Se comparó un corte al ras del contorno con la alternativa sin tallo ni franjas. Se conservó el corte al ras: las marcas de unión se limitan a los primeros 15 píxeles desde el extremo y dejan de avanzar hacia el centro de la fruta. Se acortó el tallo y se mantuvo el pequeño claro en el corte. La alternativa sin tallo se puede reproducir con `BODEGON_LIMON_TALLO=0 python pintar_bodegon.py`.

## Estrechamiento del hombro y anclaje del tallo

[Antes y después](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). Tras cotejar la referencia aportada por Víctor, se conservaron dos ideas: el hombro se estrecha de forma desigual hasta el tallo y la unión tiene pequeñas franjas que terminan en su base. El tallo parte ahora del vértice del estrechamiento proyectado, no de la tripa: se ensanchó, se añadió un collar verde lobulado y se conservó el corte claro. Las franjas siguen el giro en los últimos 17 píxeles. Sin hojas ni cambios en el apoyo del fruto.

## Cotejo de la unión al final del estrechamiento

[Comparación en recorte y conjunto](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). En la ilustración aportada, las dos caras del hombro convergen directamente en el cuello verde; al lado exterior del cuello se ve fondo, no otra porción de piel. Se rechazó el recorte recto porque creaba un escalón. Se eligió una transición suave de ambas caras hacia el punto de unión, con un cuello más ancho que cubre la costura, franjas cortas y el corte pálido. No se incorporaron hojas ni píxeles de la referencia.

## Tallo por detrás de la silueta

[Comparación ampliada de la unión](../../../common/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg). Se cambió el orden de pintado: el tallo se pinta detrás del limón, de modo que la zona opaca de la piel cubre toda su base. Las rayas van solo en la piel, en una franja de hasta 9,3 píxeles desde la unión. El corte claro del tallo queda fuera del contorno. El contraste anterior de la rama sobre la cara del fruto no se conserva.
