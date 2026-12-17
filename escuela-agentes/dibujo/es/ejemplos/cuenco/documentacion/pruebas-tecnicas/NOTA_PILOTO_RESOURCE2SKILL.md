# Piloto: aprender técnicas pictóricas desde tutoriales

Estado: preflight y prueba de integración local; **sin destilación de vídeo ni promoción a la skill principal**. No se usaron claves, APIs de pago ni GitHub Actions.

## Qué publica Microsoft

[Resource2Skill](https://microsoft.github.io/Resource2Skill/) convierte recursos humanos en fichas con texto, evidencia visual y, cuando procede, código ejecutable. El [repo oficial](https://github.com/microsoft/Resource2Skill/tree/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866) publica el motor y cinco dominios de ejemplo; no hay uno para Krita, GIMP o pintura. En ese commit, [el analizador](https://github.com/microsoft/Resource2Skill/blob/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866/core/analyzer.py) envía la URL y un prompt a Gemini. El informe del estudio sobre otros dominios no demuestra mejora en pintura.

| Fuente primaria | Qué queremos observar | Evidencia actual |
|---|---|---|
| [Rusty Nelson: pliegues y tela en acuarela](https://www.youtube.com/watch?v=tXaSSnGctJg) | Orden de aguadas, forma del valle, reserva de crestas, remates; distinguir pliegue de trama. | Descripción del vídeo comprobada. Pendiente cotejar fotogramas y tiempos. |
| [Paul Clark: sombras oscuras y luz moteada](https://www.youtube.com/watch?v=Eea_Qe75HgE) | Bordes de distintas durezas, sombras agrupadas y luces irregulares. | Descripción del vídeo comprobada. Pendiente cotejar fotogramas y tiempos. |
| [Matthew White: sombras moteadas, demostración escrita y vídeo](https://www.learntopaintwatercolor.com/blog/dappled-shadows-in-watercolor) | Aguada clara, sombra amplia continua, oscuros y acentos al final. | Procedimiento cotejado en el texto del propio pintor; no atribuirlo a los otros dos vídeos. |

## Resultado reproducible sin credenciales

Con `google-genai`, `python-dotenv` y `pyyaml` en un entorno temporal:

```bash
env -u GEMINI_API_KEY python cli.py batch --domain blender \
  --urls 'https://www.youtube.com/watch?v=tXaSSnGctJg' \
         'https://www.youtube.com/watch?v=Eea_Qe75HgE' \
  --output-dir /tmp/r2s-preflight --dry-run
```

Resultado: reconoció dos entradas y marcó ambas `skipped`; cero extracciones. Blender se usó únicamente para comprobar el CLI, no como técnica de pintura. Probé también el analizador oficial sin credenciales: exige `GEMINI_API_KEY` antes de llamar. Con un proveedor simulado local confirmé que empaqueta URL, tramo y prompt y devuelve texto. Los valores 15s–45s fueron datos sintéticos de integración, no marcas de la lección.

## Técnica candidata y prueba de transferencia

**Separar masa, borde y textura.** Primero fijar una mancha de luz y una sombra amplia; después modelar los valles sin convertir cada borde en un contorno; al final añadir grano o trama que siga la superficie. Es una adaptación propuesta a partir del tutorial escrito de White, no una extracción automática de los vídeos.

1. Congelar geometría, recorrido de la cuerda y escala. A: método actual. B: capa de masas de valor por separado de las capas de contacto y trama.
2. Comparar a tamaño de página y en recorte. La forma debe leerse en miniatura incluso apagando la capa de grano. Examinar los valles y transiciones: el borde de apoyo no se difumina como el giro de la tela.
3. Llevar la técnica a una segunda tela distinta. No guardar un patrón de picos ni asumir que reproduce la manta del ejemplo. Solo promover a la skill central si funciona en ambas y se puede repetir.
4. Si se habilita un backend audiovisual sin coste, destilar primero un tramo corto de Nelson: minuto/fotograma, acción, finalidad, contraste entre estados, condiciones de uso y contraejemplo. Guardar reglas propias y enlaces; no incorporar vídeo, fotogramas ni transcripciones al repo.


## Continuación sin Gemini: métodos de pintores y validación

- [Thomas W. Schaller, *Shadows and Light*](https://www.thomaswschaller.com/workshop/29214/shadows-and-light): en acuarela transparente, la luminosidad máxima es la del papel reservado; los oscuros estructuran cómo se lee esa luz. Adaptación digital: fijar las zonas claras antes de pintar las sombras; no recuperar un pliegue a base de líneas blancas o de subir toda la capa.
- [Joseph Zbukvic, declaración del artista](https://www.josephzbukvic.com/about-1/): valora el equilibrio de valores, diseño, color y ambiente. Lo uso como comprobación del conjunto: un recorte más contrastado no vale si acapara la mirada en la composición. La comprobación en miniatura es nuestra adaptación, no un procedimiento atribuido al pintor.
- [Matthew White, demostración escrita](https://www.learntopaintwatercolor.com/blog/dappled-shadows-in-watercolor): organiza primero las luces y una forma de sombra conectada; añade los acentos después. Aplicado al relieve de lana como hipótesis, no como receta literal de follaje.

### Prueba M2a: lomo delantero de la manta

[Comparativa original / A / B con reducción de microdetalle · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_M2A_MASAS_COMPARATIVA.jpg`) · [Código · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/prueba_masas_m2a.py`).

B añade una masa tonal curvada y corta en la capa de tela; no modifica el grano, el alfa, el perímetro, el resto del dibujo ni el contraste global. En la ventana de medida, los percentiles de luminancia P10/P50/P90 pasan de 131,0/166,5/194,0 a 128,2/161,3/192,9. Se mantiene la cresta clara y mejora la distinción local del valle, pero la caída es demasiado uniforme en relación con el original, incluso al reducir el detalle. **Se conserva como ensayo, M2a sigue en 2/4.** La comprobación en una segunda tela queda pendiente antes de promover la técnica.
