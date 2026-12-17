# Archivo de notas de la práctica, no parte del método general

Estas recetas, imágenes y medidas pertenecen a una escena concreta. Los enlaces a ensayos antiguos son evidencia, no requisitos para dibujar otra escena.

## Bitácora de ejercicios de la escena

## Ejercicio 02 · Rehacer una lámina completa a partir de una referencia

[Referencia generada](../../../../../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png) · [Dibujo de estudio](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg) · [original de ocho capas](../../../../common/ejemplos/cuenco/montajes/ESCUELA_DIBUJO_CUENCO_COMPLETO.ora) · [fuente · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/observacion/scripts/estudio_lamina_cuenco.py`).

Recreación por observación y dibujo por código, sin calcar, importar, transformar ni reutilizar píxeles de la referencia. Repite el encuadre horizontal y todos los elementos: cuenco volcado, cordel que rodea su pie, dos piedras, manta y flecos, suelo y sandalia de Elian. Regeneración: `python pruebas/cuenco/observacion/scripts/estudio_lamina_cuenco.py` con Python, Pillow y NumPy. Sin generador, sin Actions.

**Aprendizaje:** con varios objetos juntos, una sombra uniforme no basta. Piedra, cuenco y suela necesitan sombras estrechas donde de verdad se apoyan; la cuerda necesita la suya siguiendo todo el recorrido. Separar las texturas antes de unificar el contraste evita que piel, madera y lana parezcan lo mismo.

**Diferencias con la referencia:** el nuevo dibujo recupera la composición y el cordel trenzado. La sandalia tiene los dedos demasiado redondos y la correa frontal demasiado rígida; la manta aún no tiene los pliegues profundos ni cambios de trama de la referencia. La ilustración original del libro permanece intacta. Esta práctica todavía no acredita el examen: Víctor elegirá una escena distinta cuando considere el momento.

## Método de práctica: dividir y reunir solo después

Víctor detectó deformación en el pie, poca definición, proporciones relativas inexactas y un cordel poco creíble. Desde aquí, trabajar **un problema por vez**: estudiar aislado, comparar a tamaño real en la lámina, anotar qué mejoró y solo entonces pasar al siguiente. En el montaje se comprobará que las piezas compartan escala, punto de vista y luz. No sustituir arte del libro.

### 02a · Pie y sandalia, sin cordel ni montaje

[Estudio aislado · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/PIE_SANDALIA_ESTUDIO.jpg`) · [capa transparente posicionada respecto al encuadre 1320 × 646 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIE_CAPA_1320x646.png`) · [fuente · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py`). La vista aislada se amplía para juzgar definición; la capa conserva las proporciones para una futura composición, con ancho útil de aproximadamente un tercio del cuadro, similar a la referencia. Ejecutar `python estudio_pie.py` con Pillow y NumPy.

**Aprendizaje de esta pasada:** los dedos pierden naturalidad cuando se dibujan como cinco círculos aislados. Deben salir de un mismo empeine, tener anchos distintos y solaparse en perspectiva. La sandalia gana definición con la suela afinada, sus puntadas y la sombra que dejan las correas sobre la piel. Todavía hay demasiado orden en las puntadas y las uñas; el pie no está aceptado como acabado final. No se rehízo aquí el cordel ni se ensambló una nueva lámina.

### 02b · Cordel de tres cabos

[Estudio aislado, recorrido y detalle · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_ESTUDIO.jpg`) · [cordel a escala · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_CAPA_1320x646.png`) · [sombra separada · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_SOMBRA_1320x646.png`) · [fuente · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py`). Reproducir con `python pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py` (Pillow, NumPy y SciPy). Sin importar imágenes, sin generador ni Actions.

La primera lámina sugería el trenzado con rayas superpuestas a un trazo uniforme. Aquí cada cabo pasa por delante y luego queda parcialmente tapado por el siguiente. El giro se orienta a lo largo de la curva; una punta muestra fibras sueltas. Se comprobó a tamaño del encuadre 1320 × 646 y en un detalle a la resolución de dibujo: el cuerpo queda en torno a 10 píxeles de ancho y sigue reconociéndose. Ese grosor es provisional hasta contrastar todas las proporciones. La sombra está separada para que en montaje se puedan distinguir los tramos apoyados en la manta de los que rodean el pie del cuenco. El pie y la lámina completa no cambiaron.

### 02c · Mejorar el cuenco volcado aislado

[Vista aislada](../../../../common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_ESTUDIO.jpg) · [cuenco a escala · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_CAPA_1320x646.png`) · [sombra separada · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_SOMBRA_1320x646.png`) · [fuente · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py`). Reproducir con `python pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py` (Pillow y NumPy). Capas comprobadas 1320 × 646 con transparencia; el cuenco ocupa un ancho visible de 465 px, provisional hasta la pasada de proporciones.

**Prioridad del director:** la cuerda es lo más conseguido; el pie aislado, segundo; el cuenco necesita más trabajo. No alterar la cuerda para compensar otra pieza. **Aprendizaje de esta pasada:** resolver primero la semiesfera y el plano de apoyo evita un cuenco hecho de manchas. La huella de sombra debe seguir la elipse que toca el suelo, no ser una mancha difusa cerca. Las primeras vetas periódicas parecían impresas; se redujeron y se añadieron vetas discontinuas con direcciones distintas en el casco y en el pie. La forma y el apoyo mejoraron; las superficies todavía son demasiado uniformes comparadas con el cordel. No mezclar todavía las capas.

## Pruebas históricas de editor y presión · EDITORES_Y_PRESION.md

## Krita

- **Referencias:** [skill CLI-Anything de Krita](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-krita/SKILL.md) para su interfaz de comandos; [ajustes y probador oficiales de tableta](https://docs.krita.org/en/reference_manual/preferences/tablet_settings.html) para entrada física.
- **Tableta física:** abrir Preferencias/Configurar Krita → Tableta → Probador. Confirmar que el lápiz emite varios valores de presión al trazar con suavidad y luego firme. El probador comprueba la entrada y no aplica la curva global del pincel. Ir al editor de pincel (F5), duplicar un preset sencillo de punta redonda; tamaño máximo inicial **42 px**, curva **lineal**, presión solo a **tamaño**, opacidad y flujo fijos al **100 %** para el control. Desactivar otras dinámicas que interfieran y repetir tres trayectos equivalentes: suave, firme y rampa. Alternar el sensor de presión apagado/encendido en una capa nueva. Guardar preset, versión, PNG y evidencia de entrada; ajustar la curva solo después. La presión física no está verificada por esta documentación.
- **Exportación comprobada:** [entrada ORA](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/C08_CUENCO.ora), [prueba histórica](https://github.com/vsalesa/books/actions/runs/47624955642). El control abrió seis capas, guardó KRA y exportó PNG 720 × 1080. En Linux con pantalla virtual local se usó esta receta, sin volver a activar ningún workflow:

```bash
# From a writable copy of the experiment folder
xvfb-run -a krita --export --export-filename "$PWD/cuenco.kra" "$PWD/C08_CUENCO.ora"
xvfb-run -a krita --export --export-filename "$PWD/cuenco.png" "$PWD/cuenco.kra"
test -s cuenco.kra && test -s cuenco.png
```

- **Presión programada experimental, no operativa verificada:** [presion_krita.py](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/presion_krita.py), depende de PyQt6, `Node.paintLine` expuesto y preset Basic-5 Size. En un lienzo 760 × 660 usa máximo 42 px, baja 0,18, alta 0,68 y rampa 0,13→0,94. Son **entradas propuestas que están en el código**, no parámetros aprobados: [la ejecución falló](https://github.com/vsalesa/books/actions/runs/47627925116), no hay salida aprobada. No usarlo como receta de producción ni confundir una llamada programada con presión física.

## GIMP

- **Referencias:** [skill CLI-Anything de GIMP](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-gimp/SKILL.md) para su interfaz de comandos; [dispositivos](https://docs.gimp.org/3.0/es/gimp-prefs-input-devices.html) y [dinámicas de pintura](https://docs.gimp.org/3.0/en/gimp-tool-dynamics.html) para la tableta y el trazado. La receta comprobada de abajo llama al motor de GIMP 3 / Python-Fu directamente, no al envoltorio CLI-Anything.
- **Tableta física:** habilitar el lápiz en Dispositivos de entrada según versión. En el editor de dinámica duplicar un preset editable; asignar **Presión → Tamaño** con curva lineal, no velocidad, aleatorio u opacidad todavía. Punto de partida para validar: pincel circular, 42 px, opacidad 100 %, dureza 55 %, mismo color oscuro. Hacer suave, firme y rampa con y sin dinámica, sin modificar tamaño entre trazos. La presión emulada al trazar un camino no demuestra presión de lápiz. No afirmar calibración sin verificar la entrada y la imagen.
- **Pincel nativo con tamaño variable por script, comprobado:** [pincel_gimp.py](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/pincel_gimp.py), [PNG](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.png), [XCF](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.xcf), [prueba histórica aprobada técnicamente](https://github.com/vsalesa/books/actions/runs/47627133851). Lienzo **820 × 1000**, semilla **107**, **2.462 trazos / 5 capas**, GIMP 3 de Debian 13 con Python-Fu y Xvfb. La función `stroke` asigna tamaño en píxeles, opacidad 0–100 y dureza dividida entre 100. Por defecto: **2 px, 70 % y 0,55**; la primera aguada usa **37–103 px, 2–7 %, dureza 0,20**. Cambiar solo el mando que responde al defecto. Usa `Gimp.paintbrush_default` con dinámica desactivada: **pincel del motor de GIMP, sin presión real**. La comprobación de esta sesión no repitió el dibujo: el GIMP disponible no tenía pantalla ni Xvfb. La prueba histórica sí generó y verificó los archivos.

```bash
# From a writable copy of the experiment folder, with GIMP 3 + Python-Fu
export ARTE_OUT="$PWD"
export GIMP3_DIRECTORY="$(mktemp -d)"
xvfb-run -a gimp --new-instance --no-interface \
  --batch-interpreter=python-fu-eval \
  -b 'exec(open("pincel_gimp.py",encoding="utf-8").read())' --quit
test -s PINCEL_GIMP_C08.xcf && test -s PINCEL_GIMP_C08.png
```

## Medidas y parámetros históricos de los scripts

Ejemplos guardados, consultables para practicar pero excluidos de la prueba sin ejemplos:

| Código | Valores que están en la fuente | Qué verificar |
|---|---|---|
| [Cuenco · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py`) | 1320 × 646, S=3, semilla NumPy 13344, proyección de 26° para este casco. | Volumen antes de veta, sombra y objeto separados. No copiar los 26° de oficio. |
| [Cordel · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py`) | 1320 × 646, S=3, semillas 1391 y 631; trayectoria definida por puntos, tres cabos. | Alternancia de oclusión y fibras a lo largo del eje. Cuerpo de unos 10 px en este estudio, no medida general. |
| [Pie · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py`) | Trabajo local 450 × 460, S=3, capas RGBA al marco 1320 × 646 con origen local (870,0); semillas 863 y 13793 más el [estado de continuidad](../../../../common/ejemplos/cuenco/documentacion/datos/pie_semilla_capas.txt). | Cambiar una zona sin mutar el cuero ni la suela. El PNG de objeto actual **no** incluye sombra de suelo independiente. |

## Recetas reproducibles de la etapa inicial

### Recetas comprobadas que se pueden volver a ejecutar

Trabaja en una carpeta escribible que no sea la del manuscrito. Copia el script de GitHub y los archivos auxiliares que indique. Python reutiliza NumPy y Pillow; el cordel usa también SciPy. No requieren imágenes de entrada.

```bash
python pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py
python pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py
python estudio_pie.py
```

- **Cuenco:** [fuente · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py`), [vista](../../../../common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_ESTUDIO.jpg), [objeto · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_CAPA_1320x646.png`) y [sombra · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_SOMBRA_1320x646.png`). Primero proyección del casco y del pie de madera; después superponer marcas interrumpidas que acompañen el material. Separar sombra para mover el contacto sin contaminar el dibujo.
- **Cordel:** [fuente · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py`), [vista · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_ESTUDIO.jpg`), [fibra · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_CAPA_1320x646.png`) y [sombra · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_SOMBRA_1320x646.png`). La curva dirige el eje. Tres cabos rotan alrededor de él y se elige cuál tapa a cuál. Las fibras salen en la dirección del giro; en los extremos algunas se abren. Alternar densidad y espaciamiento es mejor que rayar un tubo liso. El grosor cercano a 10 px de esta prueba es provisional, no un valor universal.
- **Pie:** [fuente · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py`), [semilla de las capas no cambiadas](../../../../common/ejemplos/cuenco/documentacion/datos/pie_semilla_capas.txt), [vista · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/PIE_SANDALIA_ESTUDIO.jpg`) y [capa · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIE_CAPA_1320x646.png`). La semilla se carga desde la misma carpeta que el script para que la suela, las correas y las costuras no se regeneren al tocar los dedos. El dibujo tiene que leerse sin aumentar el contraste de toda la piel. Para verificar un retoque localizado, compara los dos PNG RGBA cuyo marco y posición coinciden; la caja de píxeles distintos debe quedar en la zona que declaraste.
- **Jarra:** [fuente](../../../../common/ejemplos/jarra/estudio_jarra.py) y [editable](../../../../common/ejemplos/jarra/ESCUELA_DIBUJO_JARRA.ora). Ensayo de barro: trama de torno corta, poros, reflejo interior del asa y sombra en cada unión. No reutilizar la veta de madera para representar barro.
- **Cautelas sobre Krita y GIMP.** Se comprobó edición y exportación por capas, y un dibujo aislado con pincel nativo de GIMP. Una exportación idéntica no verifica estilo. La prueba de presión nativa de Krita no quedó validada; no contarla como técnica dominada. No relanzar Actions de esta práctica ni depender de una descarga grande para poder dibujar. El flujo local verificado permite practicar mientras otro método está bloqueado.

## Plan previo aplicado al caso

## Aplicación antes de pintar · cresta alta detrás del cuenco

**Observación:** al comparar la zona alta (original, x445–1100 / y85–330 del lienzo 1820 × 864), se ve una cresta que se estrecha al subir y dos caras con distinta transición de valor. En nuestro estudio la silueta se lee en pico, pero el centro de la tela está demasiado uniforme: el valor no conduce hasta el extremo. No confundir un borde de fondo con la cresta interna. No seguir usando más grano como sustituto del giro.

| Riesgo | Qué traer y por qué | Control |
|---|---|---|
| Punta que no tiene relieve | [Volumen sin líneas](../../../skills/copiar-por-observacion/SKILL.md#prueba-de-volumen-sin-líneas): construir una cara amplia, media tinta y cara que se aleja. | La punta tiene dos caras reconocibles al reducir la imagen sin guías, antes de añadir grano o línea. |
| Claro que termina en halo o en banda | [Aguada y veladura](../../../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md#2-aguada-veladura-y-bordes--para-volumen-luminoso): reservar el claro del extremo y variar gradualmente ancho, valor y caída según el giro; perder el borde que no lo justifique. | Mismo perfil: una luz uniforme es el control; la luz afinada debe mejorar la lectura sin pintar una raya blanca. |
| Sombra caricaturesca o textura que llama demasiado | [Claroscuro y grano](../../../skills/copiar-por-observacion/SKILL.md#reducir-el-recorte-perspectiva-forma-y-sombras): mantener textura existente y oscurecer con media tinta localizada, no con contorno ni efecto de profundidad de mapa. | Revisar original al lado, a escala general y 100 %. Si solo se lee en un mapa amplificado, revertir. |

**Congelado:** silueta, color base, trama, cordel, cuenco, pie, piedras, gravilla y sombra proyectada. La prueba es de valores dentro de un solo pliegue. Los relieves de los demás extremos, hilos nuevos y flecos se dejan para otra etapa. No se aplica presión de lápiz ni el simulador externo. La guía no vuelve histórica una forma ni implica copiar píxeles. La observación y el plan están preparados; esta ficha no acredita todavía una mejora visual.

## Plantilla de planificación

Antes de pintar, anotar: `brief/baseline · crop/anchor · visible risk · named local technique or source section/revision · why it fits · layer and order · one variable/settings · what stays fixed · crop and output-size acceptance checks · deliberately omitted/deferred methods`. Incluir forma y perspectiva, luz, sombra y apoyo, y superficie solo cuando proceda. Cargar la sección pertinente, no todas las referencias. Volver tras cada pasada: registrar si se adopta, revierte o queda pendiente, y actualizar el plan si cambia la causa. En el pliegue alto, trabajar solo el estrechamiento de las transiciones tonales: claros y oscuros deben describir la punta estrecha manteniendo silueta y trama. Conservar la referencia principal a la vista.

**Comprobación de esta vuelta:** [comparativa sin mapa · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/imagenes/MANTA_LUZ_PUNTA_COMPARATIVA.jpg`). La separación de las caras mejora; esta prueba es local y no resuelve ni aprueba la silueta de la manta. Ver medidas y receta en [caso del cuenco](CASO_CUENCO.md).

## Aplicación · grupos de pliegues alrededor de un objeto

[Plan previo y resultados: centro de la manta · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/revision/PLAN_PLIEGUES_CENTRO.md`). En pliegues relacionados, planificar una cresta dominante y crestas y valles secundarios. Mantener el contorno y la textura fijos para el ensayo tonal, y evitar que todos los picos tengan el mismo brillo o ancho. Comparar la escena completa y recortes homólogos, no un mapa de diferencias exagerado.

## Aplicación · romper una trama demasiado periódica

[Ficha de observación y prueba bajo la suela · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/revision/PLAN_TRAMA_SUELA.md`). Limitar el ensayo al patrón de hilos y preservar las masas de luz y la silueta. En lugar de difuminar una trama demasiado regular, sustituirla por direcciones coherentes con interrupciones. Cotejar la agrupación de hilos con el original a la misma escala.

[Prueba controlada de pendiente tonal · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/composicion/estudio-global/revision/PLAN_PENDIENTE_GRADIENTE.md`): distinguir la diferencia de valor de la distancia de transición; cotejar en la tela misma, a idéntica amplitud y contorno.

[Separar temperatura de contraste en el estudio del cuenco · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/revision/PLAN_SEPIA_CUENCO.md`): no asumir blanco y negro por apariencia. Medir papel, medias tintas y madera en la fuente; migrar a gris cálido con una curva que conserve valor, alfa y capas.

## Fuentes de observación de la práctica

## Ejemplos comprobados para próximos estudios · consulta 2026-12-06

| Pregunta | Fuente y estado | Qué se puede estudiar · qué no se traslada |
|---|---|---|
| Cuero, suela y sistema de tiras | [Pair of sandals, The Met, 36.3.235a,b](https://www.metmuseum.org/art/collection/search/548949). La ficha tiene imagen, descarga y marca Public Domain. | Usar como candidata para observar cómo una pieza de cuero construye el calzado y cómo se ve en vista de catálogo. No usar dimensiones como talla de Elian ni como evidencia directa de calzado de su periodo: la ficha la sitúa ca. 1473–1458 a. C. |
| Diferenciar lana tejida de grano mineral | [Textile Fragment, The Met, 90.5.159](https://www.metmuseum.org/art/collection/search/443645). Ficha visual Public Domain, lana de ligamento tafetán, siglos IV–V. | Buscar dirección estructural y escala de hilos en el detalle. No adoptar decoración, fecha ni luz de la toma para afirmar que esta manta se usó en el periodo de la novela. Para caída del paño, buscar además un tejido visible en perspectiva. |
| Grava hundida y tierra | [Gravel road with gravel beaten into dirt, Mateusz Konieczny](https://commons.wikimedia.org/wiki/File:Gravel_road_with_gravel_beaten_into_dirt.jpg), archivo publicado por el autor con CC0. | Ver agrupación de gravilla y relación entre partículas y suelo; no tomar la carretera moderna como escenario ni transferir sus píxeles. |
| Descarte útil | [Sole of a Sandal, The Met, 90.5.38a](https://www.metmuseum.org/art/collection/search/443623). Tiene ficha descriptiva, pero no imagen. | No usar el texto como si probara un detalle visual de la unión o la costura. |

Son referencias candidatas para la siguiente observación, no materiales usados en la lámina actual ni prueba histórica de que los objetos del libro coincidan con esos ejemplares.

## Resumen del caso práctico anterior

[Referencia](../../../../../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png) · [recreación completa descartada](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg). El cuenco aislado fue aceptado por volumen y apoyo; el cordel trenzado es la pieza aislada que el director considera más conseguida. La pierna y el pie siguen abiertos: comprobar inclinación y forma, luego sombras independientes de pantorrilla y tobillo, pie y dedos, y uniones de la sandalia antes de integrar. Mantener un marco común de 1320 × 646. Cotejar el ancho de la sandalia con el del cuenco, el diámetro del cordel con el grosor de la suela y el hueco visible. Retirar sombras de pie obsoletas y rehacer el contacto y la oclusión antes del montaje.

## Aplicación de veladura al caso

## Microprueba prevista · manta del cuenco, fase de observación cerrada

Original del proyecto: recorte B, x1080–1740, y505–831 (1820 × 864), al lado de nuestro montaje. En el original el claro superior baja con suavidad, el valle junto al borde conserva sombra y la trama cambia de densidad con el giro; en nuestro montaje queda una alternancia de hilos demasiado regular. Referencia secundaria consultada: [fragmento de lana 90.5.159, Met](https://www.metmuseum.org/art/collection/search/443645), Public Domain en la ficha. En su fotografía se leen dos familias de hilos y espaciado variable cerca de zonas gastadas. Es un fragmento extendido: **no** prueba la caída del paño, una iluminación en escena ni la época del libro. La caída se toma únicamente del original del proyecto.

**Prueba elegida antes de pintar:** solo un recorte bajo la suela. Limitar a una veladura amplia y otra localizada aplicada a la sombra del valle, con una reserva en la cresta. Mantener el hilo ya dibujado, la silueta, las sombras de apoyo, la grava y todos los objetos. Comparar antes/pasada suave/pasada selectiva al tamaño de salida y en recorte. Criterio: la cresta y el valle deben separarse sin raya oscura, sin perder tejido ni ensuciar el claro. No trasladar ningún píxel de ambas referencias a las capas. Si gana contraste pero se vuelve banda, no promover la pasada.


**Resultado de la microprueba:** la veladura amplia sí separa la cresta del valle sin borrar la trama; el efecto no exige blanco añadido. Una primera veladura selectiva demasiado ancha dejaba una mancha oscura. Se descartó y se acotó al arco del valle, preservando la cresta. La segunda queda más limpia, pero es una mejora pequeña al reducir y no resuelve la regularidad de la trama. Se guarda como ensayo, no como aprobación ni cambio del montaje. [Comparación original/antes/veladuras · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_VELADURA_COMPARATIVA.jpg`).
