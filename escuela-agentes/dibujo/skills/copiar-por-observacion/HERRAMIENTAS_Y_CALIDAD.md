# Herramientas, ajustes, diagnóstico y validación

Lee solo la ruta necesaria. Esta ficha no presupone que el agente tenga programas instalados, tableta ni generador. **Comprobado** significa que hay un artefacto reconstruible en el repositorio; **punto de partida** es una propuesta para probar en el lienzo nuevo, no un preset certificado. No ejecutar instalaciones, servicios externos ni ediciones del libro sin autorización aplicable. Trabajar con referencias visuales autorizadas sin reutilizar sus píxeles en el dibujo.

Para comandos, presets, presión y evidencia por editor, consulta [Krita y GIMP: ejecución, presets y control de presión](EDITORES_Y_PRESION.md).

## 1. Selección de herramienta y entregables

| Tarea | Primera opción | Comprobación antes de usarla | Salida |
|---|---|---|---|
| Explorar encuadre, perspectiva y masas | Miniatura en editor raster o boceto por código con máscaras | Puedes ver la referencia y el nuevo lienzo sin reescalar uno respecto al otro al comparar. | 2–3 miniaturas solo si hay una decisión de encuadre; después elige una. |
| Grafito, aguada o pintura con edición local | Krita, con capas para guías, masas, valores, color, detalle y contacto. | Haz una muestra original con un borde perdido, otro firme y una transición. Guarda y reabre antes de invertir en la escena. | KRA nativo si se usó Krita; PNG plano y recorte 100 %. |
| Máscaras, recortes, ajustes, pintura y exportación raster | GIMP si está disponible | Alterna una máscara sin alterar el original y reabre el proyecto. El ratón y la dinámica emulada no son presión física. | XCF nativo si se usó GIMP; PNG plano. |
| Formas, trazos, sombras y comparaciones reproducibles sin interfaz | Python, NumPy y Pillow; SciPy solo si el script lo necesita | Ejecuta primero una pieza pequeña y vuelve a abrir el resultado. Conserva semilla por capa, entradas propias y dependencias. | Script, PNG RGBA por capa, PNG plano; ORA cuando se compruebe que conserva lo que importa. |
| Generador de imágenes | Solo si está disponible, autorizado y compatible con el ejercicio | Comprueba qué admite de verdad: referencias, máscara, revisión local o semilla. No subir referencias privadas a terceros sin autorización. No usarlo para atribuir un resultado a pincel, CLI o trazo manual. | Salida original, herramienta y entradas autorizadas, ajustes reales que fueron expuestos y posterior control visual. |

Si una ruta no permite **ver la salida**, no pasa el control. Si no permite editar por capas, entregar las etapas que existan y declarar la limitación; no inventar un proyecto editable. OpenRaster es para intercambiar capas raster comunes: conserva además el original nativo y compara una reapertura, porque máscaras y modos pueden no trasladarse tal cual.

## 2. Preparar el documento y los pinceles

- **Tamaño:** fijar destino, relación de aspecto, recorte y márgenes en el encargo. Para un A5 de 148 × 210 mm, 300 ppp corresponden aproximadamente a **1748 × 2480 px** sin sangrado; si va a imprenta, aplicar el sangrado y perfil que indique esa imprenta. Para pantalla, manda el tamaño de píxel del destino. Las pruebas de cuenco usan 1320 × 646; no son un formato universal.
- **Unidades:** si se parte de las cifras de pincel de abajo, asumir lado corto de **1000 px** y multiplicar los tamaños por `lado_corto_px / 1000`. La anchura del contorno y la densidad de textura siguen siendo decisiones visuales, no requisitos matemáticos.
- **Capas, de abajo arriba:** papel/fondo; escenario; sombras proyectadas y de contacto; masas de cada elemento; sombras propias por elemento recortadas a su máscara; color y luz; texturas de cada material; acentos. Guía de escala, ejes y perspectiva arriba, apagada al exportar. Si un elemento proyecta sombra sobre otro, esa sombra debe quedar por encima del receptor y por debajo del que la proyecta, con su máscara; no imponer el orden genérico contra la profundidad de la escena.
- **Prueba antes de una escena:** tres trazos equivalentes (fino, medio, ancho), tres manchas que muestren una pasada y varias superpuestas, y un borde duro junto a uno suave. Hacerla con el perfil que se usará, no con el zoom como sustituto del tamaño real. Si no hay presión física verificada, usar tamaño/opacidad elegidos por pasada o ancho programado. No dar por verificado el soporte de presión nativa.

| Perfil inicial orientativo | Diámetro al lado corto de 1000 px | Opacidad inicial | Flujo inicial si se admite | Ajustar si… |
|---|---:|---:|---:|---|
| Grafito de construcción | 1–3 px | 30–55 % | 25–45 % | Más visible para revisar, bajar la capa antes de acabar. |
| Grafito de detalle | 1–4 px | 35–70 % | 25–55 % | Si queda duro y uniforme baja contraste o interrumpe el borde; no engordar todos los contornos. |
| Sombreado de grafito | 5–22 px | 20–45 % | 15–35 % | Estrechar el gesto donde gira la forma; variar espaciado si parece impreso. |
| Aguada de color o de gris | 25–100 px | 15–40 % | 10–30 % | Si se embarra, reducir superposiciones antes de subir saturación. Comparar acumulación. |
| Contacto y acento | 2–9 px | 35–70 % | 30–60 % | Estrecharlo cerca del punto de apoyo; si es una línea negra continua, levantar y romper. |

En Krita empezar con modo de capa Normal, una punta seca para grafito y una suave para aguada. Cambiar primero **solo opacidad o solo flujo**; comparar una pasada con varias porque no son el mismo mando. Si funciona la tableta, probar presión primero en tamaño, no simultáneamente en todos los controles; si se necesita variar depósito, ensayar ese cambio por separado. En GIMP elegir un diámetro y opacidad iniciales equivalentes y, si el pincel no expone flujo, no sustituirlo por un porcentaje de dureza: usar varias pasadas o una capa separada y volver a comparar. Documentación: [opacidad y flujo de Krita](https://docs.krita.org/en/reference_manual/brushes/brush_settings/opacity_and_flow.html), [dinámicas de GIMP](https://docs.gimp.org/3.0/ro/gimp-tool-dynamics.html) y [herramientas de pintura de GIMP](https://docs.gimp.org/3.2/en_GB/gimp-tools-paint.html). Los rangos de la tabla son para calibrar, no ajustes oficiales de esas herramientas.

## 3. Ruta por código: qué parámetro toca qué problema

- **Lienzo:** `W,H` son el marco o recorte de trabajo y `S` el factor de sobremuestreo donde el script lo use; los estudios usan `S=3`. Reescalar una sola vez al final cuando proceda y revisar si se pierde el grafito fino. No confundir un JPEG de presentación con una capa a tamaño final.
- **Geometría:** controlar puntos de la curva y posición, escala y orden de oclusión antes de color o grano. Normalizar coordenadas al marco para documentar otro formato, pero no estirar una figura no uniforme para adaptarla.
- **Tono:** anotar nivel base, amplitud del cambio, centro y escala espacial de la luz/sombra en la capa. Repartir valores gruesos antes de detalles. Ajustar el radio de borde en unidades del lienzo final y preservar contornos con máscaras. No oscurecer con un incremento global cuando falla solo el tobillo.
- **Material:** orientar el trazo al volumen. Dejar grano grueso y fino en capas distintas; calibrar amplitud, espaciamiento y dirección por separado. Si se ve un patrón, deshacer la periodicidad y comprobar miniatura, no sumar ruido indiscriminado.
- **Regeneración:** guardar versión de Python, de librerías, semilla y hashes de entradas/versiones. Los scripts de ejemplo tienen valores embebidos; **no** interpretarlos como argumentos CLI. Los mandos de un generador, como fuerza de referencia, semilla o pasos, solo se anotan si esa herramienta los expone; probar un incremento o decremento sobre el valor inicial manteniendo el resto fijo. No simular parámetros que no existen.

Ejemplos guardados, consultables para practicar pero excluidos de la prueba sin ejemplos:

| Código | Valores que están en la fuente | Qué verificar |
|---|---|---|
| [Cuenco](../../estudio_cuenco_volcado.py) | 1320 × 646, S=3, semilla NumPy 13344, proyección de 26° para este casco. | Volumen antes de veta, sombra y objeto separados. No copiar los 26° de oficio. |
| [Cordel](../../estudio_cordel.py) | 1320 × 646, S=3, semillas 1391 y 631; trayectoria definida por puntos, tres cabos. | Alternancia de oclusión y fibras a lo largo del eje. Cuerpo de unos 10 px en este estudio, no medida general. |
| [Pie](../../estudio_pie.py) | Trabajo local 450 × 460, S=3, capas RGBA al marco 1320 × 646 con origen local (870,0); semillas 863 y 13793 más el [estado de continuidad](../../pie_semilla_capas.txt). | Cambiar una zona sin mutar el cuero ni la suela. El PNG de objeto actual **no** incluye sombra de suelo independiente. |

Para congelar un render, guardar `python --version` y `python -m pip freeze` junto a la receta del entorno que **de verdad** se usó. Para comparar, alinear los PNG RGBA del antes y el después (si no comparten origen/tamaño, parar), obtener la caja de píxeles distintos y contrastarla con la región declarada. JPEG y PNG no sirven para verificar identidad de píxeles entre sí. Si se trabaja a mano, superponer capturas exportadas de la misma escena y encuadre y alternar la capa de ajuste.

## 4. Color con el mismo nivel de exigencia que el dibujo

1. **Asignar función a los colores:** dominante, apoyo y acento focal; elegir primero una pequeña paleta. Puede empezar con 3–5 familias visibles más papel y neutros; no es un límite. Si hay un personaje conocido, registrar muestras de piel, pelo, ropa y material en luz media, sin hacer de ese RGB un color fijo bajo cualquier luz. Muestras y razonamiento se derivan de observar: no importar la imagen de referencia al arte.
2. **Hacer miniatura de valores y miniatura de color.** Ver ambas a escala real. En escala de grises debe leerse qué va delante y cuál es el foco; si dos colores distintos llegan al mismo valor y pierden un borde necesario, separar valor local o controlar el borde. Después validar en color: el gris no comprueba temperatura ni contraste cromático.
3. **Guardar muestras por material:** tono local, luz, media tinta, sombra propia, rebote y máxima sombra de contacto donde exista. Establecer qué temperatura tienen luz, ambiente y rebotes antes de colorear sombras. No asumir siempre «luz cálida, sombra fría»: decidirlo por la escena. Probar ambientación primero con tres muestras por material si el resto no aporta nada; detallar gradualmente cuando sí lo aporta.
4. **Cambiar una dimensión a la vez:** valor si no se separan las masas; saturación si compite un color secundario; matiz/temperatura si la sombra resulta ajena a la luz. Para piel, madera, cerámica, cuero o tela, contrastar también borde, acabado mate/brillo y cambio de color bajo el contacto. No resolver todos los materiales con el mismo gris o con un baño sepia general.
5. **Máximo detalle cromático donde es visible:** usar rebotes estrechos y cambios de temperatura en giros y oclusiones; conservar el brillo del papel cuando sostenga una aguada. Revisar a 100 % contaminación entre áreas, halos, posterización y textura; a tamaño de uso comprobar que los matices sostienen la forma sin ruido. Probar fondos claros y oscuros si se entrega transparencia.
6. **Exportar y reabrir:** máster de pantalla con perfil sRGB incorporado cuando la herramienta lo permita, revisar el perfil indicado por imprenta antes de convertir una copia, nunca transformar el máster solo por suponer CMYK. Si hay prueba de color, anotar perfil y comparar con la vista de pantalla; si no la hay, indicar «reproducción impresa no comprobada». No confundir un perfil asignado con una conversión de color.

## 5. Diagnóstico que se adapta a cada dibujo

1. **Definir qué intenta conseguir este dibujo**: acción, foco, destino y rasgos imprescindibles. Elegir 2–4 riesgos propios, p. ej., personaje en escorzo, tres planos sin contorno, madera frente a barro, luz nocturna o similitud de un rostro. Para cada riesgo escribir síntoma observable, prueba y condición de aceptación **antes** del retoque.
2. **Encontrar el primer fallo en orden causal:** composición/cámara → geometría y escala → luz/apoyo/oclusiones → color y materiales → microdetalle. Si un riesgo no existe en la escena, marcarlo «no aplica» con razón, no copiar la lista del cuenco.
3. **Intervenir lo mínimo:** elegir una causa y una capa, congelar las demás, registrar ajuste inicial y nuevo. Volver a mirar **la región** y **el conjunto**. Si no mejora el criterio o causa una regresión, revertir ese intento y ensayar la siguiente hipótesis; no encadenar retoques a ciegas.
4. **Cerrar con evidencia:** miniatura sin rótulos, tamaño de salida para lectura, recorte al 100 % del riesgo dominante, y abrir el archivo final. Si hubo color, cotejar también valores en gris y salida en color. Guardar qué pasó y qué sigue pendiente. No subir una nota solo por cantidad de detalle ni marcar transferencia sin examen.

| Síntoma observado | Primera corrección localizada | Prueba decisiva |
|---|---|---|
| No se entiende qué hizo el personaje | Probar silueta y espacio alrededor de la acción; elegir una sola miniatura. | El gesto se entiende sin textura ni explicación. |
| Una figura está bien aislada pero parece deformada al ensamblar | Volver a eje, anclas, altura de cámara y tamaño relativo. Después rehacer sus contactos. | Pasa contorno en pequeño y coinciden sus apoyos con los del resto. |
| El objeto flota o tiene halo | Quitar sombra heredada; devolver contacto estrecho al lugar donde toca y proyección separada. | Al apagar/encender, cambia la sensación de peso sin alterar el volumen propio. |
| La textura parece estampada o invade la forma | Romper repetición y orientar marcas siguiendo el plano del material. | Sigue leyéndose el volumen en miniatura y el material al 100 %. |
| La paleta es atractiva pero todo compite | Reducir saturación o contraste en una sola zona secundaria. | La mirada llega al foco sin perder la lectura de la escena en gris. |
| Piel o sombra se ve sucia | Comparar muestras de valor equivalente; corregir temperatura o saturación de una sola capa. | Piel, cuero y sombra se separan con luz común, sin contorno añadido. |
| Hay detalle, pero uniones y superposiciones son confusas | Dibujar primero qué está encima, punto de anclaje y sombra estrecha de oclusión. | El objeto se puede seguir de un extremo al otro sin adivinar un cruce. |
| El color o el detalle cambia en el archivo entregado | Reabrir perfil, dimensiones y formato final; comparar con el máster en la misma vista. | Se conserva lo necesario a tamaño de salida; si no, exportar una copia corregida. |

**Registro mínimo por vuelta:** `criterio y zona · evidencia del defecto · hipótesis · capa/herramienta/ajuste antes→después · prueba local · prueba global · mejora/regresión/pendiente · decisión`. Si hay aprobación, indicar si es de capa, elemento, composición o transferencia. Para el examen, usar la [rúbrica de escena nueva](PRUEBA_TRANSFERENCIA.md) y añadir los riesgos específicos, no sustituirla por «se parece».
