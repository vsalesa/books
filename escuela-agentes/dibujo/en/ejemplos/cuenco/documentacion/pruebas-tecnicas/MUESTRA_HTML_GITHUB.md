# Lab: HTML inside a `.md` on GitHub

Standalone sample. The three scores in the table are an illustrative snapshot, not a second source of truth. [Current board and scores](../../TABLERO_DE_PROGRESO.md).

**Jump to:** [Chart](#1-embedded-chart) · [Summary](#2-html-summary) · [Evidence](#3-collapsible-evidence) · [Limits](#4-boundary-tests).

<a name="1-gráfico-incrustado"></a>

## 1. Embedded chart

<p align="center">
  <a href="../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg">
    <img src="../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg" alt="Bowl quality board by area, showing the current scores" width="1040">
  </a>
  <br>
  <sub>Click the image to open the full SVG. Width is requested in HTML; GitHub fits the view to the available space.</sub>
</p>

Parts under test: `<p>`, `<a>`, `<img>` with `alt` and `width`, and `<sub>` as an image caption.

<a name="2-resumen-en-html"></a>

## 2. HTML summary

<table>
  <thead>
    <tr>
      <th scope="col">Detail</th>
      <th scope="col">Sample score</th>
      <th scope="col">What is checked and where</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>F1 · Big toe</strong></td>
      <td><code>1/4</code></td>
      <td>Curve, junction, and contact. <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">View record and decision · ZIP</a> <code>escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md</code>.</td>
    </tr>
    <tr>
      <td><strong>R2a · Rope wrap</strong></td>
      <td><code>2/4</code></td>
      <td>Path below the neck. <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Open comparison · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CUERDA_Y_PIE_SEPIA_COMPARATIVA.jpg</code>.</td>
    </tr>
    <tr>
      <td><strong>IC · Sepia</strong></td>
      <td><code>3/4</code></td>
      <td>Temperature and value preservation. <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Open comparison · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg</code>.</td>
    </tr>
  </tbody>
</table>

The table uses semantic headers, emphasis, and links within the repository. It requires no custom CSS or separate file.

<a name="3-evidencias-plegables"></a>

## 3. Collapsible evidence

<details>
<summary><strong>F1 · Open the big toe before/after comparison</strong></summary>

[Original, before image, and big toe trials · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/f1/imagenes/DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg`)

- [Reconstruction note, trials, and why the change was not integrated · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md`)
- [4/4 criterion and method](../PLAN_DESPIECE_MINUCIOSO_CUENCO.md#quality-target-44-for-each-applicable-detail)

</details>

<details>
<summary><strong>IC · Open the composite and sepia evidence</strong></summary>

<p>
  <a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">&lt;img src=&quot;../../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg&quot; width=&quot;740&quot; alt=&quot;Original, previous study, and sepia conversion&quot;&gt; · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg</code>
</p>

[Color plan and checks · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/revision/PLAN_SEPIA_CUENCO.md`) · [18-layer composite](../../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_SEPIA.ora)

</details>

The collapsible section combines HTML tags with Markdown. Blank lines separate HTML from Markdown content.

<a name="4-pruebas-de-límites"></a>

## 4. Boundary tests

| Test | What is possible | What you do not get |
|---|---|---|
| Navigation | Links, jumps to headings, collapsible sections, and clickable images. | A dashboard that sorts, filters, or recalculates figures when you click a control. |
| Layout | Tables, images with requested widths, captions, and SVG embedded as an external file. | Custom styles or scripts that turn the Markdown viewer into an app. |
| Literal code | Show tags such as `<script>`, `<style>`, and `<iframe>` as inline code. | Execute or embed those elements in rendered Markdown. |

No JavaScript, custom CSS, iframes, external services, or deployment. Sources: [Supplementary HTML in GitHub Markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github), [collapsed sections](https://docs.github.com/es/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) and [HTML filtering in GFM](https://github.github.com/gfm/#disallowed-raw-html-extension).


## 5. Text, sizing, and semantic structure

<p><strong>Bold</strong> · <em>italic</em> · <ins>underlined</ins> · <del>discarded</del> · <mark>highlighted</mark> · A<sub>base</sub> → B<sup>2</sup> · <small>small note</small>.</p>

<p><kbd>⌘</kbd> + <kbd>F</kbd> · <samp>Trial saved</samp> · <var>level</var> · <code>F1</code> · <abbr title="GitHub Flavored Markdown">GFM</abbr> · <time datetime="2026-12-06">6 December</time>.</p>

<blockquote><p><q>Raise the score only if it passes in the crop and the whole scene.</q> <cite>Study plan</cite></p></blockquote>

<dl>
  <dt>Tested</dt><dd>Evidence has been published. This does not mean approval.</dd>
  <dt>Sufficient agreement</dt><dd>Check a comparable crop and at output scale.</dd>
</dl>

<ol start="2">
  <li>Test one cause.</li>
  <li>Review the crop and the scene.</li>
</ol>

This section uses HTML paragraphs, quotations, an ordered list with a starting number, a definition list, emphasis, an abbreviation, a date, and keyboard keys. The appearance of small elements depends on the browser and theme.

## 6. Table with merged cells and nested sections

<table>
  <caption>Grouped header rather than a standard Markdown table</caption>
  <thead>
    <tr><th rowspan="2" scope="col">Area</th><th colspan="2" scope="colgroup">Paired trials</th></tr>
    <tr><th scope="col">Form and light</th><th scope="col">Material</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Bowl</th><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Contact · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SOMBRA_APOYO_COMPARATIVA.jpg</code></td><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Grain · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_Y_CUENCO_MATERIA_SEPIA_COMPARATIVA.jpg</code></td></tr>
    <tr><th scope="row">Blanket</th><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Folds · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegue-bajo-cuerda/imagenes/MANTA_PLIEGUE_BAJO_CUERDA_COMPARATIVA.jpg</code></td><td><a href="https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip">Weave · ZIP</a> <code>escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/trama-y-grano/imagenes/MANTA_PUNTAS_GRANO_COMPARATIVA.jpg</code></td></tr>
  </tbody>
</table>

<details open>
  <summary>Test with the outer disclosure open</summary>
  <p>It can contain another disclosure. This is not a set of tabs or a filter.</p>
  <details>
    <summary>Open the inner disclosure</summary>
    <p><a href="../../TABLERO_DE_PROGRESO.md#foot-and-sandal">Go to the foot section on the board</a>.</p>
  </details>
</details>

## 7. Theme-specific image, figure, and accessibility

<figure>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./EJEMPLO_GRAFICO.svg">
    <img src="../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg" alt="Sample view in dark mode or full board in light mode" width="650">
  </picture>
  <figcaption>System theme switching test: dark mode requests the compact SVG, and light mode the full chart. Neither theme recalculates scores.</figcaption>
</figure>

Link test that jumps to an explanation: <a href="#8-controles-y-multimedia-pruebas-de-frontera">go to controls</a>. The images include alternative text.

<a name="8-controles-y-multimedia-pruebas-de-frontera"></a>

## 8. Controls and media: boundary tests

These are not board controls. The examples submit nothing and expose no real player: they show which tags the HTML served by GitHub preserves.

<p>Sample progress indicator: <progress max="4" value="2">2 of 4</progress>. Sample meter: <meter min="0" max="4" value="2">2 of 4</meter>.</p>

<form>
  <label>Sample input <input type="text" value="Not editable" disabled></label>
  <button type="button" disabled>Sample button</button>
</form>

<p>Audio element without a track: <audio controls aria-label="Test without a track">Audio fallback.</audio></p>

<p>Video element without a track: <video controls width="180" aria-label="Test without a track">Video fallback.</video></p>

<p>SVG written as a tag: <svg width="30" height="22" aria-label="Inline SVG test"><rect width="30" height="22" fill="#397c72"></rect></svg> · SVG as an external file: <img src="../../../../../common/ejemplos/cuenco/documentacion/pruebas-tecnicas/EJEMPLO_GRAFICO.svg" width="145" alt="External SVG sample">.</p>

<p><span style="color:#a5162b">Harmless inline style test: if the attribute is stripped, this text uses the regular color.</span></p>

`<script>`, `<iframe>`, and `<style>` appear only as code. The lab does not try to execute code or load a frame. GitHub may allow video attachments through another mechanism without preserving a hand-written `<video>` tag.

## 9. How to read the test

Open **Preview** and compare it with **Code**. Text may survive even when its tag or an attribute is stripped. This is therefore a reproducible catalog of element families and tests, **not an exhaustive, immutable official list**. In particular, it does not promise filters, working forms, or charts that recalculate in the viewer. The [main SVG](../../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg) and the [score board](../../TABLERO_DE_PROGRESO.md) are unchanged.

## 10. Observed results in the HTML served by GitHub

Checked the `Preview` view by inspecting the `article.markdown-body` element at the [sample commit](https://github.com/vsalesa/books/blob/1fe400215c453f60a8db0fb0e3c21e225e987a8b/escuela-agentes/dibujo/ejemplos/cuenco/MUESTRA_HTML_GITHUB.md). This checks which tags and attributes reach the browser, not how the page looks in every client.

| Result | Examples |
|---|---|
| **Preserved** | Table with `rowspan` and `colspan`; nested `details` sections and the `open` attribute; `picture` with `source media`; `img` width; `mark`, `kbd`, and definition lists. |
| **Tags stripped in this test** | `caption`, `figure`, `figcaption`, `abbr`, `time`, `progress`, `meter`, `form`, `input`, `button`, and hand-written `audio` and `video`. Fallback text may remain after the element is stripped. |
| **Filtered** | The test text’s `style` attribute and the inline SVG drawing (the only remaining inline SVGs were icons added by GitHub). An external SVG through `img` is the recommended method here. |

To mimic a board without arbitrary HTML, use a table with merged cells, links, collapsible evidence, and an external SVG. Indicators and buttons are static visuals, not real controls.
