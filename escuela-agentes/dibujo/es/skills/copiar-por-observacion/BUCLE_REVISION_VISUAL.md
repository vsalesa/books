# Bucle de revisión para cualquier dibujo

[English version](../../../en/skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md)

La revisión empieza por lo que la imagen debe comunicar, no por el primer defecto que alguien señala. Funciona con o sin original: en un estudio de observación se compara con el original; en una creación se compara cada rasgo con su referencia pertinente y el conjunto con el encargo. No medir semejanza que el encargo no exige. No aplicar todas las técnicas por defecto.

## Reconstrucción integral por zona

**Trocea para cubrir, no para recortar el pensamiento ni la pintura.** Haz inventario de toda la escena y conserva estados por zona y subparte (`corregir`, `preservar`, `pendiente`, `no aplica` con motivo). Observa primero el conjunto para entender luz, proporciones y apoyos; acércate a cada detalle para ver su material y construcción; aléjate al elemento completo y sus vecinos para seguir las relaciones. El recorte es una ventana, no una frontera: amplíalo o cambia de encuadre si un pliegue, gradiente, reflejo, fibra, cruce o sombra sale por el borde. Repite este cambio de escala **antes, mientras pintas y al validar**. No fuerces el cambio a caber en la primera máscara.

1. **Observa a fondo antes de tocar nada.** Con referencia y estudio separados y luego alineados si son homólogos, registra para cada subparte: forma, orientación, escala, apoyos y oclusión; color local, temperatura y rebotes; luz, medios tonos, sombra propia, de contacto y proyectada; inicio, fin, dirección, pendiente y anchura del gradiente; textura estructural, grano, desgaste, brillo y uniones. Indica qué evidencia falta y qué rasgos deben quedar intactos. Vincula cada diferencia con su ID y peso de rúbrica, o registra la carencia. No des por observado lo que solo sugirió el usuario.

   **Ficha ultradetallada previa (obligatoria):** guarda la referencia limpia, un recorte amplio con vecinos y microrrecortes nativos de cada unión o cambio de material. Para cada vista marca dos anclas, proporción o anchura en tramos y qué tapa a qué. Sigue cada línea, cambio de color, brillo, fibra y sombra de nacimiento a desaparición; donde cambie la luz, anota valores comparables y perfiles transversales en varios puntos. Describe estructura, densidad, orientación y variación de la textura antes de decidir el pincel. Anota `observado / inferido / incierto` y la evidencia; ampliar no crea detalle que la fuente no tiene. Recorre los bordes de todos los recortes y vuelve a la vista amplia para comprobar continuidad. No empieces esa zona hasta tener una ficha y una prueba visible por cada rasgo aplicable; si falta evidencia esencial, abre otra vista autorizada o deja pendiente solo esa decisión.

2. **Pinta una zona completa en un solo candidato.** Define un cambio visible de lectura, no una cantidad de píxeles. Sobre copia editable, corrige conjuntamente todas las señales que fallen. Puedes usar capas distintas y un orden técnico, pero no repartas el color, la textura, las luces, sombras y gradientes de la misma reconstrucción entre rondas sucesivas. Si la causa exige rehacer un plano o una unión completa, hazlo; protege lo que sí funciona. Un ajuste aislado puede servir de control diagnóstico; nunca reemplaza el candidato completo ni cuenta como avance de la zona.
3. **Coteja antes de incorporar.** A = versión anterior, B = reconstrucción integrada. Compara original, A y B sin guías, en microdetalle, en el elemento con su entorno inmediato y a tamaño final. Si aparece una costura artificial, un salto de color o un gradiente cortado, amplía el área de observación y vuelve a comprobar ambos lados. Superposición para posición, vistas limpias para color y materia, mapa de diferencias solo para alcance. Un rasgo crítico sin resolver no queda aprobado porque haya mejorado otra variable; conserva la base cuando B no mejora la lectura o causa una regresión.
4. **Convierte cada fallo en una prueba para la siguiente versión.** Registra `síntoma → evidencia → causa (observación / hipótesis / ejecución / integración / validación) → regla a cambiar → prueba antirregresión → resultado`. Separa lo que la skill ya decía pero no se aplicó, lo que indicaba mal y lo que faltaba. Después de un candidato integrado fallido, vuelve a observar y cambia el mecanismo antes de hacer otra variación de intensidad. Registra si esa prueba luego evita el error sin pistas; una regla escrita no demuestra transferencia.

**Prueba de control:** un pliegue parece una raya y la trama se corta. Falla si solo se oscurece la raya o se añade trama uniforme. Pasa cuando en un único candidato se leen cresta, valle y caída, el color y los medios tonos siguen esa misma forma, la trama gira y se pierde donde toca, y el paño sigue asentado en el conjunto. Si el primer recorte no muestra dónde nace el pliegue o sobre qué apoya, abre el encuadre antes de corregir.

## Prueba de calidad multinivel por cambio

**Unidad de control: una acción con ID estable y una prueba por nivel, no una carpeta de imágenes ni una puntuación global.** Si una reconstrucción contiene varios cambios (forma, luz, color, textura), cada uno conserva su ID. Se pueden evaluar sobre el mismo candidato, pero no se heredan veredictos de otras acciones. En versión de trabajo, deja [la ficha de cierre](CONTROL_COBERTURA.md#ficha-de-cierre-por-cambio) en el registro existente.

| Nivel | Qué verifica | Ejemplo de desviación → corrección |
|---|---|---|
| 1 · Rasgo en recorte nativo | Observación concreta, anclas, proporción, dirección, borde, gradiente o trama esperados. Coteja A (última válida), B (candidata) y fuente; no uses ampliación para inventar detalle. | Una fibra crece hacia el lado equivocado → repinta su recorrido y su sombra; vuelve a 1. |
| 2 · Unión y vecinos | Quién tapa a quién, continuidad, contacto, sombra y temperatura a ambos lados. Amplía el encuadre hasta incluir origen y destino, y coteja las notas de las dos zonas. | El borde local es fiel pero aparece un halo con el vecino → reabre ambas fichas y corrige la unión, no solo el borde. |
| 3 · Elemento completo | La forma, el peso y el material se leen sin guías y con una sola luz; no se pierde ninguna señal válida al reducir. | El recorte muestra textura pero el objeto parece plástico → cambia las masas, el giro o la distribución del acabado; no aumentes el grano automáticamente. |
| 4 · Composición y salida | A tamaño de destino (y en miniatura cuando importe la lectura global) comprueba jerarquía, iluminación coherente, apoyo y zonas preservadas. | El objeto gana contraste pero deja de pertenecer a la escena → corrige sus relaciones de valor y color con el entorno y vuelve a cotejar las zonas afectadas. |

1. **Define las cuatro condiciones antes de pintar.** Para cada nivel escribe qué debe verse, con qué referencia anclada y qué desviación invalida el resultado. Cuando pueda medirse sin falsa precisión, fija unidad, tolerancia y método de medida antes de ver B (p. ej., tolerancia de registro en píxeles de la exportación, anchura relativa de un contacto o diferencia de valor local). Para un criterio perceptivo, fija un contraste explícito: «la sombra toca el apoyo, no se ve como raya separada». Anota ID de rúbrica y peso disponible, qué se preserva y qué verificaciones dependen de la acción; una puntuación alta no compensa un fallo crítico.
2. **Ejecuta y registra evidencia por nivel.** Identifica versión, escala/encuadre, fuente, resultado observado y estado: `pasa`, `desviación`, `bloqueado` o `no aplica` (solo con motivo previo, nunca por falta de tiempo). La superposición comprueba registro y contorno, no sustituye evaluar color, luz o textura sin mezclar. El mapa rojo mide alcance, no calidad.
3. **Corrige desde el primer nivel que falla.** Aísla la causa, anota la acción correctiva y rehaz junto con ella las señales de esa zona que dependan del cambio. Una desviación de nivel superior puede invalidar una lectura local: ajusta la anotación, reabre su ficha y la del vecino, no maquilles el conjunto para salvar un recorte. Repite el nivel fallido y todos los niveles y zonas afectados, también los aprobados antes. Si dos candidatos repiten el mismo fallo, cambia de mecanismo o reúne la evidencia que falta; conserva A.
4. **Cierra solo con evidencias de la misma versión.** Marca `[x]` únicamente cuando los cuatro niveles aplicables pasan en B, están accesibles sus evidencias y no hay regresión en las partes preservadas. No cierres el elemento ni la escena si queda una acción aplicable abierta. Si existe un validador de cobertura, su resultado valida campos, no imágenes ni aprobación artística.

## Controles de construcción, dentro de la misma reconstrucción

Estos controles ordenan las capas dentro del mismo candidato, no son entregas ni rondas de trabajo independientes. Revisar cada elemento y luego la composición a tamaño final: un buen recorte no compensa un fallo en el conjunto.

| Ciclo | Qué se cambia | Control para pasar al siguiente |
|---|---|---|
| 1 · Boceto | Silueta, proporciones, perspectiva, apoyos y solapes. Solo anotar luz y textura. | La forma se lee sin sombras en el boceto y en la versión aplicada. |
| 2 · Sombras | Situar masas claras y oscuras y separar sombra propia, contacto y proyección. Usar pocos valores, sin usar degradados para corregirlas. | Se leen el volumen, el apoyo y la dirección de la luz con masas simples y coherentes. |
| 3 · Gradientes | Afinar velocidad y dirección de las transiciones, anchura y dureza de bordes. No mover las masas ni la silueta para compensar. | Cada transición explica el giro o el material, sin halos ni sobrecontraste, en recorte y conjunto. |

Si falla una transición, revisa si sus masas estaban bien puestas antes de retocarla. Si cambia un contorno importante, vuelve a boceto y revalida sombras y gradientes en la zona. Acabados de grano, trama y brillo solo después de estos controles.


Para medir cuánto se parece una iteración a la referencia y detectar geometría de acabado, aplica la [rúbrica ponderada](RUBRICA_CORRESPONDENCIA_VISUAL.md) antes de validar cada ciclo. / To score correspondence and detect overly geometric finish, apply the [weighted rubric](RUBRICA_CORRESPONDENCIA_VISUAL.md) at each gate.

Para cada corrección, registra el ID dueño, peso nominal/efectivo y cobertura del criterio; si falta, anota la carencia sin cambiar pesos durante la tanda.

En los ciclos 2 y 3, usa la [rúbrica tonal](RUBRICA_CORRESPONDENCIA_VISUAL.md#luz-y-valores--22-puntos) para separar masa, sombra propia, proyección, degradado y contraste.

## Inventario de variables en orden

| ID | Variable | Qué se observa | Prueba visible |
|---|---|---|---|
| C1 | Intención, gesto y foco | Qué debe entenderse primero, dirección y recorrido visual, masas y espacio negativo. | Miniatura sin títulos ni guías: ¿se entiende el sujeto, lo que hace y dónde mirar? |
| F1 | Silueta, proporciones y colocación | Ejes, inclinación, tamaños relativos, huecos, apoyos y contactos entre formas. | Siluetas y tres anclas relativas; comparar sin sombras ni textura cuando sea posible. |
| F2 | Perspectiva, escorzo y construcción | Planos que giran, convergencias, elipses, volumen, solapes y orden de profundidad. | Recorte con guías en hoja separada y luego sin ellas; la forma debe seguir siendo legible. |
| L1 | Masas de valor y contraste | Dónde caen claros, medias tintas y oscuros; rango general frente al contraste puntual. | Imagen reducida y en gris: debe leerse el volumen antes del grano. |
| L2 | Luz, gradiente y sombras | Separar lado iluminado, sombra propia, contacto y sombra proyectada. Anotar por separado salto tonal, distancia de transición y dirección. | A/B a igual forma: cambiar solo intensidad o ancho del degradado; comprobar apoyo sin halos y profundidad sin rayas. |
| K1 | Color y temperatura | Temperatura de papel, sombras y luces, saturación y relaciones locales. | Muestras comparables de claros y medias tintas; comparar también en gris para detectar cambios involuntarios de valor. |
| M1 | Estructura del material | Dirección, escala, densidad y continuidad de vetas, hilos, poros, escamas, pelo o fibras. Cómo giran o se comprimen en la forma. | Dos recortes del mismo material en planos distintos: deben parecer la misma materia en orientaciones distintas. |
| M2 | Grano y marcas a dos escalas | Relieve de la unidad y microdetalle dentro de ella. Qué trazos se agrupan, se superponen o desaparecen. | Comparar a igual ancho y al tamaño final. Si solo hay ruido o estampado, revisar M1 antes de añadir detalle. |
| E1 | Bordes y jerarquía del detalle | Bordes duros, blandos y perdidos; puntos de énfasis y transiciones entre capas. | Volver al conjunto sin guías: suficiente detalle en el foco, ningún contorno ni textura que compita sin motivo. |
| I1 | Integración y salida | Coherencia de luz, perspectiva y contacto entre zonas; recorte, legibilidad y soporte final. | Comparar con el último estado válido y revisar cada contacto vecino. Reabrir las variables aguas arriba si cambia una forma. |

Ejes de iteración, no notas de calidad: una variable puede estar `pasa`, `iterar`, `preservar` o `fuera_de_alcance` con motivo. Una ilustración estilizada puede omitir perspectiva realista, grano o detalle fino **si el encargo lo requiere**; comprobar que la decisión sea consistente. Si falta evidencia, decirlo y mantener abierto el rasgo; no sustituir la observación por una cifra.

## Procedimiento

En la primera observación y al volver a medir, usa la [subskill de Observación](subskills/observacion/SKILL.md) para el registro espacial y la ficha por rasgo.

1. **Fijar el punto de partida.** Guardar versión, intención, escala de salida y referencias. Leer el conjunto primero; inventariar todas las zonas visibles con el [control de cobertura](CONTROL_COBERTURA.md). Dividir cada zona por planos, materiales o función cuando cambie su comportamiento. Marcar lo que debe preservarse.
2. **Recorrer las variables, antes de pintar.** En cada zona anotar diferencia observada, evidencia en recorte, causa probable (no necesariamente cierta), gravedad y veredicto. Los defectos de comprensión y geometría anteceden a los de valores y apoyo; estos anteceden a materia y pulido. Preparar el [plan previo de técnicas](PLAN_TECNICAS.md) solo para el siguiente bloque. Recuperar la técnica por el ID y la causa, no por el objeto: L2 se necesita tanto para un pliegue como para un plano de piedra.
3. **Definir una reconstrucción comprobable.** Especifica qué se mantiene, qué señales acopladas cambian y cómo se leerán en la zona y el conjunto. Si el primer recorte oculta una relación, amplíalo.

4. **Probar y comprobar.** Guardar A=última versión válida y B=una reconstrucción integrada. Revisar primero B sin su explicación, después en recorte homólogo y escena completa a igual escala; con original, colócalo a la izquierda. Buscar cambios en regiones vecinas y confirmar invariantes (posición, alfa, valores o capas), cuando sean verificables. Una métrica o un mapa de diferencias corroboran alcance, pero no deciden calidad visual.
5. **Decidir y repetir.** Adoptar B como base solo si mejora el criterio y no genera una regresión relevante. Si no mejora, revertir y cambiar la hipótesis, no acumular adornos. Tras **dos ensayos fallidos de la misma causa**, volver a observar el original/referencia o probar otra técnica antes de un tercer intento. Si cambió una silueta, una luz principal o el material, reabrir las variables derivadas y sus contactos. Registrar prueba útil aunque se descarte.
6. **Cerrar o declarar pendiente.** Pasar por toda la escena al menos una vez en miniatura y a tamaño de salida. Ninguna región inventariada sin juicio, ningún defecto que rompa la intención sin resolver. Si lo que queda no justifica el coste en este encargo, registrar qué se pospone y por qué. Pedir intervención humana solo si cambia el objetivo, hay una elección expresiva real o falta una referencia esencial, no para descubrir lo que el agente podía revisar. Verificar y guardar la versión y los pendientes.

**Registro por vuelta:** `zona · ID · evidencia · hipótesis · criterio · qué se mantiene fijo · A/B · regresiones · decisión · siguiente revisión`.

**Ejemplos de transferencia**

- Una cortina parece pintada sobre la pared: probar **L2** (contacto y caída) antes de **M1**. Si la trama gira bien pero el paño sigue sin peso, volver al contacto; no realzar la textura.
- En un retrato las manos distraen del rostro: revisar **F1/F2** antes de suavizar su borde en **E1**. Si son anatómicamente coherentes y aún atraen la vista, el problema puede ser de contraste o foco, no de tamaño.
- Metal mate y madera se confunden: mantener valores de forma fijos y probar **M1** por separado. Un metal no adquiere veta longitudinal por compartir el mismo tono del fondo.


### Tres escalas de revisión: capa, elemento y composición
**Secuencia:** hacer un intento → comparar con la referencia y con el intento anterior → detectar una diferencia que se pueda señalar → cambiar solo la causa de esa diferencia → volver a comparar. Repetir si no pasa. Las tres revisiones son distintas y no se sustituyen:

1. **Capa aislada.** Comparar la contribución sola y encendida/apagada: ¿mejora precisamente volumen, borde, veta, luz o sombra sin estropear otra capa? Guardar el intento en el historial, no la hipótesis como verdad.
2. **Elemento completo.** Revisar sus capas juntas en detalle y al tamaño que tendrá en la escena. Deben coincidir silueta, material y apoyo. Si la capa pasó pero el elemento no, volver a la capa causante, no retocar todo.
3. **Composición.** Medir proporciones bajo el mismo encuadre y comparar la miniatura antes de volver al detalle. Confirmar escala relativa, perspectiva, dirección de luz, huecos, apoyos y oclusión. Si dos elementos buenos no encajan, corregir sus relaciones antes de redecorar ambos. Un visto bueno de elemento se conserva para el elemento, nunca se hereda al montaje.

**Cuándo se convierte en aprendizaje.** Al pasar su revisión, archivar una regla breve con evidencia anterior y posterior, qué cambió y dónde aplica. Si solo pasó en una pieza, consolidar la regla para esa pieza con ese alcance. Si el director da el visto bueno, registrar exactamente a qué se refiere. La mejora observada que aún no pasa se queda en el registro de intentos; no se promueve a regla validada. Para declarar transferencia, tiene que pasar en otra escena elegida por el evaluador, retirando una ayuda a la vez.

## Despiece recursivo obligatorio · del grupo a la microforma

Un recorte no es una hoja terminal si contiene dos rasgos visibles que requieren decisiones distintas: por ejemplo, un dedo contiene punta, unión, uña y marcas de flexión. Recorrer **escena → objeto → subpieza → microforma**; a cada nivel dar un nombre y un recorte con anclas que incluyan parte de la pieza vecina. En cada hoja, registrar contorno/posición, materia/dirección, claro–media tinta–sombra/contacto y qué no se alcanza a observar. Seguir dividiendo mientras el **detalle visible cambie lo que hay que dibujar**; no inventar poros o partes tapadas para completar la tabla. Antes de cerrar el grupo, comprobar que ningún hijo visible quede sin veredicto; un veredicto del grupo no da por resueltos los hijos. Si hay incertidumbre real, dejarla abierta con el motivo.

**Ciclo por hoja:** observar ampliado con el vecino → escribir dónde difiere → una microprueba (forma antes de sombra y materia) → comprobar en recorte con el vecino → reensamblar y volver a tamaño final. Si al retocar aparece un borde artificial al reintegrar, no adoptar aunque la ampliación aislada parezca mejor.


**Ejemplos opcionales:** consulta el [archivo de ejemplos](../../ejemplos/README.md) solo si necesitas un precedente comparable. No lo cargues por defecto ni en una prueba de transferencia sin ejemplos.

## Microdetalle verificable y referencias complementarias

- **Define qué debes ver antes de pintar.** Para cada rasgo independiente anota su ancla, largo/ancho relativos, cambios de curvatura, solape visible, material, y dónde abre, pierde o recupera el borde. Una marca no sustituye al plano: en una pieza fina registra por separado superficie visible, borde libre, borde oculto y transición hacia su soporte. Si no se distingue algo en la fuente, márcalo como incierto; no lo inventes.
- **Diagnostica en orden.** Alinea a escala uniforme con dos anclas fuera del detalle y contrasta una tercera; no uses el borde que quieres corregir para encajar. Si el apoyo o el ángulo aún fallan con el grano apagado, vuelve al boceto. Conserva una base común y separa tres láminas: forma/valor, textura y detalle de borde. No compenses una silueta equivocada oscureciéndola ni refuerces un contorno porque no se lea el plano.
- **Busca grano que siga al valor y al material.** Compara sin grano, punteado fino y grupos irregulares con huecos. Limita la textura a donde la referencia la muestra y deja que pierda fuerza al entrar en la media tinta. Evalúa si aparecen un ribete, suciedad o patrones repetidos. Verifica cada microforma en su recorte con el plano vecino, en superposición al 50 % si la vista lo permite, y después en el conjunto a tamaño de salida. Si solo mejora en el zoom, conserva la evidencia, no la des por resuelta.

- **Siempre que la tarea lo permita, busca referencias visuales en internet antes del boceto.** Prefiere colecciones con procedencia y condiciones claras. Anota URL, autor, derechos si se conocen, rasgo observado y qué tomas de él. Para una escena nueva, usa fuentes distintas para preguntas distintas (p. ej., forma, caída de la tela y luz), elige una perspectiva y una iluminación comunes y dibuja una composición propia. No trasplantes píxeles, composición ni luz incompatible. Si no hay acceso a internet o no hay una referencia adecuada, regístralo y trabaja con las fuentes disponibles. No publiques referencias de terceros sin comprobar que puedes hacerlo.
- **Cierre verificable:** anota cada variante, qué cambió y qué quedó fijo, evidencia y veredicto. Marca `no verificado` si depende de un encaje dudoso. Escribe la regla general aquí; deja las coordenadas, puntuaciones y pruebas concretas en su carpeta de ejemplo. Una prueba local no demuestra transferencia.

### Color propio, iluminación y accidentes de superficie

- Antes de iluminar, anota el color dominante y los secundarios observables por zonas. Pinta manchas de tamaño y bordes distintos que sigan el volumen. No uses el mismo degradado cromático para todos los materiales.
- Aplica después una fuente de luz común. Separa la dirección y el valor de la luz del color propio; vuelve a mirar en gris. El brillo cambia de anchura, intensidad y dureza con el material. Un punto blanco idéntico en cada objeto aplana el conjunto.
- Distingue manchas que cambian el pigmento de cavidades que también cambian el relieve. Añade las segundas con moderación: centro más oscuro y borde irregular en la cara que recibe luz si es visible. Comprueba en recorte y conjunto que no parezcan puntos repetidos o suciedad añadida.

**Cavidades y marcas de superficie** Distingue el hombro curvo, la pared interna iluminada y el fondo en oclusión. Primero comprueba que la depresión se lee sin líneas. Después añade pinceladas interrumpidas de distinto color, ancho y ángulo que se curvan al pasar de un plano a otro y pierden contraste al entrar en sombra. Evita un aro plano, un abanico regular o una silueta dentada para simular una depresión interior.

**Microrrelieve y acabado** En una superficie porosa y satinada, resuelve por separado el pigmento, la forma, el perfil de cada hoyuelo y el reflejo. Un poro no es un punto negro: el borde orientado a la luz y la pared en sombra se alternan a escalas distintas. Modula su densidad en grupos y comprímelos según el escorzo. Aplica al final un brillo ancho, difuso e interrumpido por el relieve local; la luz no tiene que borrar los poros ni formar un espejo. Comprueba en recorte y en el conjunto.
**Regularidad por variable** No confundas borde, tamaño, separación y brillo. Una superficie puede pedir marcas de contorno irregular pero separación bastante constante. Si el espaciado es regular sobre un volumen, constrúyelo allí primero: en perspectiva se comprime hacia los bordes. No uses una rejilla plana como sustituto del giro ni exageres el azar sin evidencia.

### Entorno y superficies de apoyo

1. **Antes del detalle:** haz una prueba sin los protagonistas. Sitúa fondo, superficie de apoyo, planos y uniones; marca el eje de perspectiva y la procedencia de la luz. Si no se distingue horizontal de vertical o qué pieza está encima, corrige valores y bordes, no añadas trama.
2. **Por material:** la veta sigue el plano y la perspectiva de la madera, y se interrumpe en juntas o cambios de cara. El hilo sigue la caída de la tela y cambia de dirección y densidad al girar el pliegue. Dibuja cresta, valle y sombra antes del tejido. Evita repetir el mismo ritmo en todas las zonas.
3. **Al recomponer:** comprueba contactos en dos escalas. La sombra corta ancla lo que toca; la proyectada explica el hueco y la dirección de luz. Los materiales se leen al tamaño final sin quitar protagonismo al motivo. Si solo se distinguen al ampliar, revisa las masas; si compiten con la figura, reduce contraste o densidad localmente.


**Concavidades vistas de lado.** Si el borde lejano oculta el hueco, mantén la silueta. Estrecha la abertura en perspectiva, modela la sombra hacia el fondo y deja un labio cercano más claro si lo justifica la luz. El recorte debe leer profundidad sin un anillo oscuro ni muescas nuevas en el perfil.


**Prueba de volumen y desgaste** En tela, oculta la trama y comprueba que la cresta, el valle y el quiebre del borde siguen leyendo como volumen; después deforma la trama con el giro y baja su presencia en sombra. En metal usado, localiza pocas abolladuras del perfil y comprueba que alteran el ancho y la continuidad del reflejo. Añade después pátina y grupos pequeños de rayas orientadas por el uso, sin simetría ni ruido por toda la superficie. Valida en un recorte y en el conjunto.
**Reflejos difusos con color** Una superficie de metal mate puede recoger el color de un objeto cercano sin dibujar su silueta. Separa el reflejo del color propio, la pátina y la sombra de contacto. Ubica la mancha junto al elemento que la causa, deforma y extiende su caída con la curva, y conserva la diferencia entre halo suave y brillo de canto. En la prueba sin el objeto emisor debe desaparecer la mancha de color, no la pátina ni la luz de la pieza.
### Curva base, oclusión y grafito por presión

Usa estas comprobaciones antes de añadir detalle, tanto al crear una escena como al cotejar una referencia. No presupongas que una textura o un ajuste funcionará en todos los medios.

| Variable | Procedimiento reutilizable | Cómo decidir |
| --- | --- | --- |
| Silueta orgánica | Marca puntos de apoyo, máximos de anchura, ejes y cambios reales de inclinación. Une esos puntos con curvas amplias. Añade solo irregularidades localizadas, de escala y separación desiguales, que tengan sentido por crecimiento, tensión o desgaste. | Ve la silueta rellena y la escena completa. Si parece una forma geométrica perfecta, recupera el cambio de plano perdido; si ondula como una onda periódica, retira esos detalles antes de tocar el volumen. |
| Proporciones entre objetos | Usa un objeto o medida visual como ancla. Compara los demás a la escala de la escena, con su punto de vista y distancia, antes de pintar piel, veta o trama. Si cambias tamaño, verifica de nuevo solapes, apoyo y sombra. | Compara miniaturas con el mismo encuadre. El cambio debe corregir la relación sin provocar solapes accidentales ni volver ambiguo el apoyo. |
| Sombra propia, contacto y proyección | Modela en tres capas: giro en el objeto; contacto corto cuya posición coincide con el apoyo; sombra proyectada que se abre y se pierde al alejarse. El rebote del soporte puede levantar el interior de la sombra propia, sin convertirlo en contorno claro. | Revisa en grises con el grano apagado, y luego en color. Si el objeto levita, desplaza o estrecha el contacto; no oscurezcas el objeto entero ni pintes una banda. |
| Grano y presión de grafito | Separa el diente del papel, la carga de grafito y la dirección del trazo. Prueba al menos tres combinaciones en la misma base: grano uniforme de control; dos tamaños con carga localizada en la media tinta; presión variable con reservas de papel y trazos cortos en el sentido del plano. No confundir la textura de la materia con la presión del lápiz. | Fija silueta y luz. Coteja forma/valores sin textura y con textura a 100 % y a tamaño de salida. Descarta grano que parece suciedad, un ribete, una cuadrícula o manchas aisladas. No compenses falta de volumen con aumentar el contraste de toda la textura. |
| Relieve de materiales a color | Separa color propio, relieve y brillo. Haz que un grano grueso tenga un lado iluminado y una caída, distinta a la respuesta de una superficie mate o lisa. El grano cambia de amplitud, separación y visibilidad según lo que recibe luz. | Debe leerse como material tanto en el recorte como en el conjunto. Si solo se ve al aumentar, ajusta escala o agrupación; si parece estampado, reduce regularidad. En tejidos, la trama debe seguir el pliegue, no atravesarlo recta como una impresión. |


**Grafito firme y microrreservas.** Para imitar pequeños claros de papel, modula únicamente la deposición de grafito: deja discontinuidades de tamaño desigual y calibra su densidad en claro, media tinta y sombra. Comprueba con la misma sombra sin textura, con reservas finas y agrupadas. No pintes puntitos blancos encima ni deduzcas el grado exacto del lápiz solo por la imagen: papel, presión y punta también pueden producir ese aspecto. Si solo se lee en el zoom, registra la prueba como pendiente.

