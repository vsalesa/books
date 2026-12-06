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

1. **Tamaño de salida.** Abrir la referencia completa y localizar el punto focal, lo que pasa en la escena y qué partes no debería competir con él. Usar miniatura sin herramienta de detalle para analizar las masas de luz y sombra.
2. **Escala relativa.** Anclar una medida útil, como el ancho del cuenco. Cocientes interesantes: ancho proyectado de suela/ancho de cuenco; ancho de cordel/espesor de cuero; hueco entre cuenco y pie/ancho de cuenco. Comparar vistas desde la misma perspectiva, no confundir banda visible con diámetro real. Anotar rangos o «aproximado». Una cifra en píxeles sirve solo para ese lienzo.
3. **Volumen y contacto.** Señalar qué toca la superficie, qué se despega y qué queda detrás. Mirar el contacto en pequeño; si da sensación de flotar, una textura más bonita no lo arregla. Calibrar una luz común, decidir dónde hay sombra de contacto frente a la más blanda y dejar espacio visual donde la referencia lo deja.
4. **Detalle.** Observar qué material es, cómo cambia el trazo al curvarse, qué bordes se pierden y cuáles se marcan. Escribir primero un hecho visible («la hebra desaparece detrás de otra»); luego una hipótesis («modelar tres cabos con oclusión»). La hipótesis es una forma de conseguir el efecto, no una afirmación de cómo se hizo la referencia.
5. **Convertir a un paso que se pueda ejecutar.** Buen ejemplo: «Dibuja los dedos saliendo de un solo antepié; oscurece solo el lado que entra bajo el cuero; no cambies la suela». Mal ejemplo: «Mejora anatomía y realismo». Dar una comprobación antes de iterar.

## 3. Sacar partido a las herramientas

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

## 4. Iteración y prueba de aceptación

| Nivel | Comparar | Falla típica | Corrección |
|---|---|---|---|
| Capa | Apagada/encendida y frente a la capa anterior. | El borde mejora, pero toda la pieza aumenta de contraste. | Acotar la modificación, congelar las otras capas y comprobar la diferencia RGBA. |
| Elemento | Todas sus capas en detalle y tamaño de uso. | Cinco uñas idénticas, cuerda que es un tubo, cuenco que flota o se ve estampado. | Volver a la capa causal: anatomía y luz, oclusión de cabos, apoyo y veta. |
| Composición | Miniatura sin anotaciones y detalle contextual. | El pie luce bien aislado, pero crece frente al cuenco o hereda un halo de su posición anterior. | Alinear origen, medir relaciones y retirar sombras heredadas antes de retocar texturas. |
| Examen | Escena distinta elegida por Víctor con una ayuda retirada. | Sale la misma lámina, o solo sale repitiendo el código y la referencia. | No acreditar extrapolación; restaurar solo el apoyo que faltó y reintentar. |

**Entregar al guardar:** vista, editable/capas, fuente y dependencias, enlace a la referencia permitida, estado y arte original sin tocar. Usar las mismas rutas para iteraciones sobre el mismo ejercicio; Git guarda las anteriores. Si la mejora aún no pasa, dejarla como intento, no promoverla a regla validada. Si el director da el visto bueno, conservar a qué alcance: capa, elemento, composición o examen.

## 5. Hoja de relevo para otro agente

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
