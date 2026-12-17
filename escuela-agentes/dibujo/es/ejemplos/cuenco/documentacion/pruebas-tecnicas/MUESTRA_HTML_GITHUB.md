# Laboratorio: HTML dentro de un `.md` de GitHub

Muestra independiente. Las tres notas de la tabla son un corte de ejemplo, no una segunda fuente de verdad. [Tablero y notas vigentes](../../TABLERO_DE_PROGRESO.md).

**Ir a:** [Gráfico](#1-gráfico-incrustado) · [Resumen](#2-resumen-en-html) · [Evidencias](#3-evidencias-plegables) · [Límites](#4-pruebas-de-límites).

## 1. Gráfico incrustado

<p align="center">
  <a href="../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg">
    <img src="../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg" alt="Tablero de calidad del cuenco por zona, con las notas vigentes" width="1040">
  </a>
  <br>
  <sub>Pulsa la imagen para abrir el SVG completo. El ancho se solicita en HTML; GitHub adapta la vista al espacio disponible.</sub>
</p>

Piezas de la prueba: `<p>`, `<a>`, `<img>` con `alt` y `width`, y `<sub>` como pie de imagen.

## 2. Resumen en HTML

<table>
  <thead>
    <tr>
      <th scope="col">Detalle</th>
      <th scope="col">Nota de muestra</th>
      <th scope="col">Qué se comprueba y dónde</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>F1 · Dedo gordo</strong></td>
      <td><code>1/4</code></td>
      <td>Curva, unión y apoyo. <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Ver ficha y decisión · ZIP</a> <code>escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md</code>.</td>
    </tr>
    <tr>
      <td><strong>R2a · Vuelta de la cuerda</strong></td>
      <td><code>2/4</code></td>
      <td>Recorrido bajo el cuello. <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Abrir comparativa · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CUERDA_Y_PIE_SEPIA_COMPARATIVA.jpg</code>.</td>
    </tr>
    <tr>
      <td><strong>IC · Sepia</strong></td>
      <td><code>3/4</code></td>
      <td>Temperatura y conservación de valores. <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Abrir comparativa · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg</code>.</td>
    </tr>
  </tbody>
</table>

La tabla usa encabezados semánticos, énfasis y enlaces internos al repositorio. No requiere CSS propio ni un archivo aparte.

## 3. Evidencias plegables

<details>
<summary><strong>F1 · Abrir el antes/después del dedo gordo</strong></summary>

[Original, antes y ensayos del dedo gordo · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/f1/imagenes/DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg`)

- [Nota de reconstrucción, pruebas y por qué no se incorporó · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md`)
- [Criterio de 4/4 y método](../PLAN_DESPIECE_MINUCIOSO_CUENCO.md#objetivo-de-calidad-44-por-detalle-aplicable)

</details>

<details>
<summary><strong>IC · Abrir el montaje y la evidencia del sepia</strong></summary>

<p>
  <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">&lt;img src=&quot;../../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg&quot; width=&quot;740&quot; alt=&quot;Original, estudio anterior y migración a sepia&quot;&gt; · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg</code>
</p>

[Plan de color y comprobaciones · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/es/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/revision/PLAN_SEPIA_CUENCO.md`) · [Montaje de 18 capas](../../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_SEPIA.ora)

</details>

Aquí se combinan etiquetas HTML con Markdown dentro del desplegable. Las líneas en blanco separan el HTML del contenido Markdown.

## 4. Pruebas de límites

| Prueba | Lo que sí puede hacerse | Lo que no se obtiene |
|---|---|---|
| Navegación | Enlaces, saltos a encabezados, bloques plegables e imágenes clicables. | Un panel que ordene, filtre o recalcule cifras al pulsar un control. |
| Diseño | Tablas, imágenes con ancho solicitado, pies y SVG como archivo externo incrustado. | Estilos o scripts propios para convertir el visor Markdown en una aplicación. |
| Código literal | Mostrar etiquetas como `<script>`, `<style>` e `<iframe>` entre comillas de código. | Ejecutar o incrustar esos objetos en el Markdown renderizado. |

No hay JavaScript, CSS personalizado, iframes, servicios externos ni despliegue. Fuentes: [HTML complementario en Markdown de GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github), [secciones plegables](https://docs.github.com/es/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) y [filtrado de HTML en GFM](https://github.github.com/gfm/#disallowed-raw-html-extension).


## 5. Texto, medidas y estructura semántica

<p><strong>Negrita</strong> · <em>cursiva</em> · <ins>subrayado</ins> · <del>descartado</del> · <mark>resaltado</mark> · A<sub>base</sub> → B<sup>2</sup> · <small>nota pequeña</small>.</p>

<p><kbd>⌘</kbd> + <kbd>F</kbd> · <samp>Prueba guardada</samp> · <var>nivel</var> · <code>F1</code> · <abbr title="GitHub Flavored Markdown">GFM</abbr> · <time datetime="2026-12-06">6 de diciembre</time>.</p>

<blockquote><p><q>La nota solo sube si pasa la prueba en el recorte y en el conjunto.</q> <cite>Plan del estudio</cite></p></blockquote>

<dl>
  <dt>Ensayado</dt><dd>Hay evidencia publicada. No equivale a aprobación.</dd>
  <dt>Correspondencia suficiente</dt><dd>Se comprueba en el recorte comparable y a escala de salida.</dd>
</dl>

<ol start="2">
  <li>Probar una causa.</li>
  <li>Revisar el recorte y la escena.</li>
</ol>

HTML de esta sección: párrafos, citas, lista ordenada con inicio, lista de definiciones, énfasis, abreviatura, fecha y teclas. La apariencia de los elementos más pequeños depende del navegador y del tema.

## 6. Tabla con celdas combinadas y secciones anidadas

<table>
  <caption>Cabecera agrupada, no una tabla Markdown corriente</caption>
  <thead>
    <tr><th rowspan="2" scope="col">Zona</th><th colspan="2" scope="colgroup">Pruebas emparejadas</th></tr>
    <tr><th scope="col">Forma y luz</th><th scope="col">Materia</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Cuenco</th><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Apoyo · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SOMBRA_APOYO_COMPARATIVA.jpg</code></td><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Veta · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_Y_CUENCO_MATERIA_SEPIA_COMPARATIVA.jpg</code></td></tr>
    <tr><th scope="row">Manta</th><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Pliegues · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegue-bajo-cuerda/imagenes/MANTA_PLIEGUE_BAJO_CUERDA_COMPARATIVA.jpg</code></td><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Trama · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/trama-y-grano/imagenes/MANTA_PUNTAS_GRANO_COMPARATIVA.jpg</code></td></tr>
  </tbody>
</table>

<details open>
  <summary>Prueba con el desplegable exterior abierto</summary>
  <p>Dentro cabe otro desplegable. No es un conjunto de pestañas ni un filtro.</p>
  <details>
    <summary>Abrir el desplegable interior</summary>
    <p><a href="../../TABLERO_DE_PROGRESO.md#pie-y-sandalia">Ir a la zona del pie en el tablero</a>.</p>
  </details>
</details>

## 7. Imagen según el tema, figura y accesibilidad

<figure>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./EJEMPLO_GRAFICO.svg">
    <img src="../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg" alt="Vista de muestra en oscuro o tablero completo en claro" width="650">
  </picture>
  <figcaption>Prueba de cambio según el tema del sistema: en oscuro se solicita el SVG compacto; en claro, el gráfico completo. No implica que un tema recalculase notas.</figcaption>
</figure>

Prueba de enlace con salto a una explicación: <a href="#8-controles-y-multimedia-pruebas-de-frontera">ir a los controles</a>. Las imágenes incluyen texto alternativo.

## 8. Controles y multimedia: pruebas de frontera

No son controles del tablero. Los ejemplos no envían nada ni exponen un reproductor real: sirven para comprobar qué etiquetas conserva el HTML servido por GitHub.

<p>Indicador de ejemplo: <progress max="4" value="2">2 de 4</progress>. Medidor de ejemplo: <meter min="0" max="4" value="2">2 de 4</meter>.</p>

<form>
  <label>Entrada de muestra <input type="text" value="No editable" disabled></label>
  <button type="button" disabled>Botón de muestra</button>
</form>

<p>Objeto de audio sin pista: <audio controls aria-label="Prueba sin pista">Alternativa de audio.</audio></p>

<p>Objeto de vídeo sin pista: <video controls width="180" aria-label="Prueba sin pista">Alternativa de vídeo.</video></p>

<p>SVG escrito como etiqueta: <svg width="30" height="22" aria-label="Prueba de SVG en línea"><rect width="30" height="22" fill="#397c72"></rect></svg> · SVG como archivo externo: <img src="../../../../../common/ejemplos/cuenco/documentacion/pruebas-tecnicas/EJEMPLO_GRAFICO.svg" width="145" alt="Muestra en SVG externo">.</p>

<p><span style="color:#a5162b">Prueba inocua de estilo en línea: si el atributo se elimina, este texto usa el color normal.</span></p>

`<script>`, `<iframe>` y `<style>` se muestran solo como código. El laboratorio no intenta ejecutar código ni cargar un marco. Que GitHub admita vídeos adjuntos por otro mecanismo no garantiza que preserve una etiqueta `<video>` escrita a mano.

## 9. Cómo leer la prueba

Abrir **Preview** y comparar con **Code**. Una etiqueta puede conservar el texto pero perder el elemento o uno de sus atributos. Por eso este es un catálogo reproducible de familias y pruebas, **no una lista oficial exhaustiva e inmutable**. En particular, el documento no promete filtros, formularios funcionales o gráficos que se recalculen dentro del visor. El [SVG principal](../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg) y el [tablero de notas](../../TABLERO_DE_PROGRESO.md) no cambian.

## 10. Resultado observado en el HTML que sirve GitHub

Comprobación de la vista `Preview`, inspeccionando el cuerpo `article.markdown-body` del [commit de la muestra](https://github.com/vsalesa/books/blob/1fe400215c453f60a8db0fb0e3c21e225e987a8b/escuela-agentes/dibujo/ejemplos/cuenco/MUESTRA_HTML_GITHUB.md). Esto comprueba qué etiquetas y atributos llegan al navegador, no la apariencia en todos los clientes.

| Resultado | Ejemplos |
|---|---|
| **Conservados** | Tabla con `rowspan` y `colspan`; secciones `details` anidadas y el atributo `open`; `picture` con `source media`; ancho de `img`; `mark`, `kbd` y lista de definiciones. |
| **Eliminados como etiquetas en esta prueba** | `caption`, `figure`, `figcaption`, `abbr`, `time`, `progress`, `meter`, `form`, `input`, `button`, `audio` y `video` escritos a mano. El texto alternativo puede quedar aunque no quede el elemento. |
| **Filtrados** | El atributo `style` del texto de prueba y el dibujo SVG en línea (los únicos SVG en línea restantes son iconos añadidos por GitHub). El archivo SVG externo mediante `img` sí es el método recomendado aquí. |

Para imitar un tablero sin HTML libre: tabla con celdas combinadas, enlaces, evidencias plegables y SVG externo. Los indicadores y botones son recursos visuales estáticos, no controles reales.
