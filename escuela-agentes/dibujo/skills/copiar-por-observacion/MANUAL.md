# Manual del copiador por observación

Para continuar sin chat previo. Empezar por [SKILL.md](SKILL.md); ir a [caso del cuenco](CASO_CUENCO.md) y [reglas y plan como datos](cuenco.json) solo para el ejemplo real. Lo aquí escrito refleja cómo se trabajó, qué fue visto y qué se sigue proponiendo, no conceptos recuperados de la memoria de un agente.

## 1. Qué hace la escuela y qué no

Se trata de **apuntalamiento progresivo**, no de entrenamiento del LLM ni de un programa que calque. La escuela conserva ejemplos, técnicas reproducibles, decisiones, comparativas y reglas con evidencia. Cuando un criterio pasa en un elemento, se guarda para ese alcance. El director elige la escena de transferencia y qué apoyo se puede retirar. Una regla no gana transferibilidad por repetirse en el mismo objeto ni por sonar convincente.

- **Apoyo 1:** referencia y guía de formas, escala y luz. Útil cuando cuesta ver por qué una composición funciona.
- **Apoyo 2:** regla de técnica con antes/después. Útil cuando se identifica el fallo pero no cómo corregirlo.
- **Apoyo 3:** herramienta, script o capa de ejemplo. Útil cuando todavía cuesta ejecutar la técnica.
- No quitar dos ayudas a la vez. Aceptar una escena con apoyo y afirmar que salió sin él falsea el examen.
- Si no se conoce el origen de una técnica, describir su efecto visible y ensayar la forma de reproducirlo, no inventar autor, pincel ni presión.

## 2. Cómo mirar antes de tocar la herramienta

Completa el [plan previo de técnicas](PLAN_TECNICAS.md) junto a la hoja de observación. No confiar en recordar secciones a mitad de una capa.

Si faltan referencias para resolver una pregunta concreta, consultar [cómo buscarlas y sintetizarlas](REFERENCIAS_WEB.md) antes de cerrar la ficha.

La [puerta de análisis fino](SKILL.md#puerta-de-arranque-análisis-fino-antes-de-pintar) es un requisito de arranque. No sustituirla por «luego ya afinaré». La hoja de observación, las mediciones y las preguntas se preparan antes de pintar.

Cuando haya que comparar proporciones o una posición difícil, añade una [cuadrícula guía que se amplía con el lienzo](SKILL.md#cuadrícula-de-observación-y-zoom). Identifica la misma casilla en ambas imágenes, subdivide solo si lo exige el detalle, vuelve a comparar casillas vecinas y apaga la guía antes de exportar.

Aplica el [protocolo de recortes y detalle útil](SKILL.md#trocear-la-referencia-para-entender-el-detalle). Para cada motivo, conserva un recorte con contexto y otro más cerrado si responde una pregunta distinta. Revisa el microrecorte en este orden: perspectiva y tamaño relativo, forma y solapes, sombra propia/contacto/proyectada, rugosidad específica. Vuelve al entorno entre pasadas. Si en el recorte no se ve el plano receptor, no cierres la sombra todavía. Obsérvalos con la imagen completa: un borde perfecto aislado puede ser incorrecto al volver a la pose o a la zona que lo sostiene.

1. **Tamaño de salida.** Abrir la referencia completa y localizar el punto focal, lo que pasa en la escena y qué partes no debería competir con él. Usar miniatura sin herramienta de detalle para analizar las masas de luz y sombra.
2. **Escala relativa.** Anclar una medida útil, como el ancho del cuenco. Cocientes interesantes: ancho proyectado de suela/ancho de cuenco; ancho de cordel/espesor de cuero; hueco entre cuenco y pie/ancho de cuenco. Comparar vistas desde la misma perspectiva, no confundir banda visible con diámetro real. Anotar rangos o «aproximado». Una cifra en píxeles sirve solo para ese lienzo.
3. **Volumen y contacto.** Señalar qué toca la superficie, qué se despega y qué queda detrás. Mirar el contacto en pequeño; si da sensación de flotar, una textura más bonita no lo arregla. Calibrar una luz común, decidir dónde hay sombra de contacto frente a la más blanda y dejar espacio visual donde la referencia lo deja.
4. **Detalle.** Observar qué material es, cómo cambia el trazo al curvarse, qué bordes se pierden y cuáles se marcan. Escribir primero un hecho visible («la hebra desaparece detrás de otra»); luego una hipótesis («modelar tres cabos con oclusión»). La hipótesis es una forma de conseguir el efecto, no una afirmación de cómo se hizo la referencia.
5. **Convertir a un paso que se pueda ejecutar.** Buen ejemplo: «Dibuja los dedos saliendo de un solo antepié; oscurece solo el lado que entra bajo el cuero; no cambies la suela». Mal ejemplo: «Mejora anatomía y realismo». Dar una comprobación antes de iterar.

## 3. Sacar partido a las herramientas

Consultar [herramientas, parámetros, color y diagnóstico](HERRAMIENTAS_Y_CALIDAD.md) para seleccionar la ruta, calibrar el pincel, ajustar una variable y validar los riesgos de cada dibujo.

| Necesidad | Usar | Qué verificar |
|---|---|---|
| Probar tamaño, espacio y silueta | Lienzo fijo, formas simples, cajas o miniatura; no empezar con detalle. | Un objeto no invade a otro ni parece de escala distinta. |
| Dibujar una pieza reproducible sin la cuota del generador | Script local, papel y una capa transparente por contribución; iniciar con formas y después detalle. | Misma versión de fuente y dependencias, semilla estable y archivos abiertos después de renderizar. No llamar trazo de tableta a un cálculo por código. |
| Cambiar manualmente borde, dibujo o mezcla sin perder partes | Abrir el OpenRaster en un editor por capas, p. ej., Krita; poner un ajuste por encima, alternar su visibilidad y guardar el editable, no solo el JPEG. | Ver la capa apagada/encendida. Si se usa pincel con presión, probar el mismo recorrido a presión baja, alta y variable antes de adjudicarle una mejora. |
| Integrar elementos que ya funcionaban solos | Capas con el mismo origen, resolución y dirección de luz. Orden en profundidad; máscara donde una pieza pase por delante o atrás. | El apoyo no se duplica: eliminar la sombra vieja al cambiar una silueta. No pintar una sombra uniforme sobre cuerda, manta y cuenco. |
| Validar en pequeño y de cerca | Vista plana (JPEG/PNG) al tamaño objetivo y recorte al 100 %. Conserva el editable transparente y el código, si lo hay. | A la escala real se lee la composición; de cerca las texturas no se convierten en patrón repetitivo. |

### Recetas comprobadas que se pueden volver a ejecutar

Trabaja en una carpeta escribible que no sea la del manuscrito. Copia el script de GitHub y los archivos auxiliares que indique. Python reutiliza NumPy y Pillow; el cordel usa también SciPy. No requieren imágenes de entrada.

```bash
python estudio_cuenco_volcado.py
python estudio_cordel.py
python estudio_pie.py
```

- **Cuenco:** [fuente](../../estudio_cuenco_volcado.py), [vista](../../CUENCO_VOLCADO_ESTUDIO.jpg), [objeto](../../CUENCO_VOLCADO_CAPA_1320x646.png) y [sombra](../../CUENCO_VOLCADO_SOMBRA_1320x646.png). Primero proyección del casco y del pie de madera; después superponer marcas interrumpidas que acompañen el material. Separar sombra para mover el contacto sin contaminar el dibujo.
- **Cordel:** [fuente](../../estudio_cordel.py), [vista](../../CORDEL_ESTUDIO.jpg), [fibra](../../CORDEL_CAPA_1320x646.png) y [sombra](../../CORDEL_SOMBRA_1320x646.png). La curva dirige el eje. Tres cabos rotan alrededor de él y se elige cuál tapa a cuál. Las fibras salen en la dirección del giro; en los extremos algunas se abren. Alternar densidad y espaciamiento es mejor que rayar un tubo liso. El grosor cercano a 10 px de esta prueba es provisional, no un valor universal.
- **Pie:** [fuente](../../estudio_pie.py), [semilla de las capas no cambiadas](../../pie_semilla_capas.txt), [vista](../../PIE_SANDALIA_ESTUDIO.jpg) y [capa](../../PIE_CAPA_1320x646.png). La semilla se carga desde la misma carpeta que el script para que la suela, las correas y las costuras no se regeneren al tocar los dedos. El dibujo tiene que leerse sin aumentar el contraste de toda la piel. Para verificar un retoque localizado, compara los dos PNG RGBA cuyo marco y posición coinciden; la caja de píxeles distintos debe quedar en la zona que declaraste.
- **Jarra:** [fuente](../../estudio_jarra.py) y [editable](../../ESCUELA_DIBUJO_JARRA.ora). Ensayo de barro: trama de torno corta, poros, reflejo interior del asa y sombra en cada unión. No reutilizar la veta de madera para representar barro.
- **Cautelas sobre Krita y GIMP.** Se comprobó edición y exportación por capas, y un dibujo aislado con pincel nativo de GIMP. Una exportación idéntica no verifica estilo. La prueba de presión nativa de Krita no quedó validada; no contarla como técnica dominada. No relanzar Actions de esta práctica ni depender de una descarga grande para poder dibujar. El flujo local verificado permite practicar mientras otro método está bloqueado.


Antes del detalle, hacer la [prueba de volumen sin líneas](SKILL.md#prueba-de-volumen-sin-líneas): apagar delineado interior, grano y sombra proyectada; juzgar primero el giro de los planos. Reponer el contacto para juzgar el apoyo, y solo luego el detalle que tenga una función.

### Acabado de pierna, pie y sandalia

| Pasada | Intervención aislada | Qué debe poder señalar el revisor |
|---|---|---|
| A · Ejes y apoyo | Sobre una guía descartable, unir centro de pantorrilla, tobillo y talón; marcar la dirección del antepié y el plano de suela. Comparar inclinaciones en idéntico encuadre. | La pierna continúa en el tobillo sin quiebro o pinzamiento artificial; talón, empeine y dedos pertenecen al mismo pie y respetan el escorzo. Leer primero en silueta sin textura. |
| B · Sombra propia de la pierna | Separar la media tinta que envuelve la pantorrilla, el paso hacia la tibia y el giro de los maléolos. Probar primero en escala de grises; mantener suave el giro de la forma y endurecer el borde solo si hay oclusión o un plano que lo justifique. Proteger el contorno. | Al apagar la capa, se pierde volumen, no la pose; al encenderla, la sombra sigue la luz común y no parece una raya pegada ni ennegrece toda la pierna. Mirar en especial el cambio de plano antes del tobillo. |
| C · Sombra propia del pie | Modelar empeine, talón y dedos con la misma luz. Distinguir volumen de la piel de los oscuros estrechos que proyectan o causan las correas. | El pie no parece plano; el sombreado no separa los dedos en cinco piezas y no se confunde con la sombra de la pierna. |
| D · Dedos | Partir de una sola masa del antepié. Revisar el solape visible de las falanges, ancho y largo aparentes, pliegues y dirección de las uñas; perder algunos bordes. | No hay dedos clonados, ranuras negras uniformes, uñas pegadas como placas ni contornos de partes ocultas. |
| E · Uniones de sandalia | Seguir cada tira hasta su anclaje; resolver antes qué cruza por arriba, dónde entra en la suela y con qué espesor. Añadir costura, luz de canto y sombra de contacto en capas separadas. | Ninguna tira acaba en el aire ni se funde con la piel. Los cruces tienen orden y el cuero mantiene volumen sin dibujar un borde oscuro alrededor de todo. |
| F · Contacto con el suelo | En una capa aparte, rehacer el contacto bajo los puntos que soportan el pie y separar la proyección más blanda. Si cambia la postura, invalidar la sombra anterior. | No se ve una línea de luz bajo los apoyos ni una sombra doble. El borde se suaviza al alejarse del suelo o del apoyo inmediato, según la luz. |

#### Dedos: resolver forma antes que uñas

1. **Mapa sin detalle:** dibujar una masa común de antepié; marcar desde dónde sale cada dedo y su eje visible. No partir de cinco óvalos. Comparar dimensiones proyectadas, no imponer una escala igual ni una progresión universal.
2. **Oclusiones y articulación:** dibujar primero los dedos del fondo y luego los de delante. Variar ancho, largo visible, giro y remate. Las separaciones se leen donde de verdad se abren los dedos, se estrechan hacia la raíz y se pierden bajo el cuero cuando corresponde. No oscurecer toda la costura entre dos dedos.
3. **Microdetalle anatómico:** colocar cada uña en el plano de su falange, no como una placa centrada. Integrar la base, insinuar el canto visible y variar cuánto se ve en función del escorzo. Mostrar los pliegues que explican una articulación y omitir los que la toma no deja ver. Dar contacto a las partes que cargan peso, no la misma sombra debajo de cada punta.
4. **Prueba y parada:** apagar uñas, pliegues y grano: aún se debe leer un conjunto de dedos con una raíz común. Volver a encender; a 100 % se distinguen planos, solapes y al menos los detalles que la vista realmente muestra. A tamaño de salida no parecen cinco cuentas ni una franja sin forma. Comparar la región cambiada y el conjunto con la versión anterior; si una marca fina no aporta anatomía, material o profundidad, retirarla.

En cada pasada: guardar antes y después en igual encuadre y escala; alternar la capa; revisar al 100 % y al tamaño real. Si la zona del fallo está en el tobillo, no compensar oscureciendo todo el pie. Si se cambia por código, fijar encuadre y semilla de las capas no intervenidas y comparar los RGBA: declarar qué región debía cambiar; fuera de ella solo admitir cambios de suavizado previamente esperados. Si se cambia el eje, volver a verificar las sombras, los anclajes y el apoyo que dependen de él. Guardar editable por capas, vista plana y decisión. Esta lista prescribe una revisión; no acredita que el pie del cuenco haya pasado.

## 4. Iteración y prueba de aceptación

| Nivel | Comparar | Falla típica | Corrección |
|---|---|---|---|
| Capa | Apagada/encendida y frente a la capa anterior. | El borde mejora, pero toda la pieza aumenta de contraste. | Acotar la modificación, congelar las otras capas y comprobar la diferencia RGBA. |
| Elemento | Todas sus capas en detalle y tamaño de uso. | Cinco uñas idénticas, cuerda que es un tubo, cuenco que flota o se ve estampado. | Volver a la capa causal: anatomía y luz, oclusión de cabos, apoyo y veta. |
| Composición | Miniatura sin anotaciones y detalle contextual. | El pie luce bien aislado, pero crece frente al cuenco o hereda un halo de su posición anterior. | Alinear origen, medir relaciones y retirar sombras heredadas antes de retocar texturas. |
| Examen | Escena distinta elegida por Víctor con una ayuda retirada. | Sale la misma lámina, o solo sale repitiendo el código y la referencia. | No acreditar extrapolación; restaurar solo el apoyo que faltó y reintentar. |

**Entregar al guardar:** vista, editable/capas, fuente y dependencias, enlace a la referencia permitida, estado y arte original sin tocar. Usar las mismas rutas para iteraciones sobre el mismo ejercicio; Git guarda las anteriores. Si la mejora aún no pasa, dejarla como intento, no promoverla a regla validada. Si el director da el visto bueno, conservar a qué alcance: capa, elemento, composición o examen.

## 5. Hoja de relevo para otro agente

Esta hoja permite continuar **una práctica abierta**. Para crear una escena inédita sin contexto previo, usar en su lugar la [petición y rúbrica de transferencia](PRUEBA_TRANSFERENCIA.md). Un relevo con los archivos del ejercicio no equivale a transferencia.

```yaml
referencia: ruta o enlace con versión
propósito: ejercicio | transferencia
marco: [ancho, alto, unidad ancla, origen, vista, dirección de luz]
hipótesis: qué efecto se quiere conseguir sin afirmar cómo se hizo antes
pieza: único objeto y única variable de esta vuelta
congelado: qué otras piezas o capas no se tocan
paso_previo: identificador y estado real
comparación:
  antes: ruta o commit
  después: ruta o commit
  zona_al_100: coordenadas o descripción
  en_miniatura: criterio de lectura
  resultado: mejora | empeora | igual | no comprobado
estado: intento | aceptado_en_su_alcance | transferido
regla_si_pasa: instrucción verificable + límites
qué_sigue: solo el siguiente cambio útil
```

### Antipatrones de esta práctica

- Más pinceladas no garantizan mejor anatomía, material ni composición.
- Un gráfico de capas o un export técnicamente correcto no constituye aprendizaje de dibujo.
- Una veta modular regular a escala grande puede parecer estampado al reducir; romper longitudes y direcciones según el volumen.
- Los dedos parecen cuentas cuando tienen la misma forma, brillo y borde. Distinguir cuánto asoma cada uña y modelar la sombra donde el dedo termina sobre la suela.
- **No unir solo porque estén disponibles los PNG.** Primero se acepta el encaje de una miniatura; después se ajustan contactos y profundidad. Si hay un cambio simultáneo de tamaño y luz, no se puede atribuir a uno de ellos la mejora.
