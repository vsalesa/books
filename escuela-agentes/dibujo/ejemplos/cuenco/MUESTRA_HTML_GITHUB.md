# Laboratorio: HTML dentro de un `.md` de GitHub

Muestra independiente. Las tres notas de la tabla son un corte de ejemplo, no una segunda fuente de verdad. [Tablero y notas vigentes](TABLERO_DE_PROGRESO.md).

**Ir a:** [Gráfico](#1-gráfico-incrustado) · [Resumen](#2-resumen-en-html) · [Evidencias](#3-evidencias-plegables) · [Límites](#4-pruebas-de-límites).

## 1. Gráfico incrustado

<p align="center">
  <a href="./ESTADO_PROGRESO_CUENCO.svg">
    <img src="./ESTADO_PROGRESO_CUENCO.svg" alt="Tablero de calidad del cuenco por zona, con las notas vigentes" width="1040">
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
      <td>Curva, unión y apoyo. <a href="./PLAN_RECONSTRUCCION_DEDO.md">Ver ficha y decisión</a>.</td>
    </tr>
    <tr>
      <td><strong>R2a · Vuelta de la cuerda</strong></td>
      <td><code>2/4</code></td>
      <td>Recorrido bajo el cuello. <a href="./CUERDA_Y_PIE_SEPIA_COMPARATIVA.jpg">Abrir comparativa</a>.</td>
    </tr>
    <tr>
      <td><strong>IC · Sepia</strong></td>
      <td><code>3/4</code></td>
      <td>Temperatura y conservación de valores. <a href="./CUENCO_SEPIA_COMPARATIVA.jpg">Abrir comparativa</a>.</td>
    </tr>
  </tbody>
</table>

La tabla usa encabezados semánticos, énfasis y enlaces internos al repositorio. No requiere CSS propio ni un archivo aparte.

## 3. Evidencias plegables

<details>
<summary><strong>F1 · Abrir el antes/después del dedo gordo</strong></summary>

[![Original, antes y ensayos del dedo gordo](DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg)](DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg)

- [Nota de reconstrucción, pruebas y por qué no se incorporó](PLAN_RECONSTRUCCION_DEDO.md)
- [Criterio de 4/4 y método](PLAN_DESPIECE_MINUCIOSO_CUENCO.md#objetivo-de-calidad-44-por-detalle-aplicable)

</details>

<details>
<summary><strong>IC · Abrir el montaje y la evidencia del sepia</strong></summary>

<p>
  <a href="./CUENCO_SEPIA_COMPARATIVA.jpg"><img src="./CUENCO_SEPIA_COMPARATIVA.jpg" width="740" alt="Original, estudio anterior y migración a sepia"></a>
</p>

[Plan de color y comprobaciones](PLAN_SEPIA_CUENCO.md) · [Montaje de 18 capas](CUENCO_MONTAJE_SEPIA.ora)

</details>

Aquí se combinan etiquetas HTML con Markdown dentro del desplegable. Las líneas en blanco separan el HTML del contenido Markdown.

## 4. Pruebas de límites

| Prueba | Lo que sí puede hacerse | Lo que no se obtiene |
|---|---|---|
| Navegación | Enlaces, saltos a encabezados, bloques plegables e imágenes clicables. | Un panel que ordene, filtre o recalcule cifras al pulsar un control. |
| Diseño | Tablas, imágenes con ancho solicitado, pies y SVG como archivo externo incrustado. | Estilos o scripts propios para convertir el visor Markdown en una aplicación. |
| Código literal | Mostrar etiquetas como `<script>`, `<style>` e `<iframe>` entre comillas de código. | Ejecutar o incrustar esos objetos en el Markdown renderizado. |

No hay JavaScript, CSS personalizado, iframes, servicios externos ni despliegue. Fuentes: [HTML complementario en Markdown de GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github), [secciones plegables](https://docs.github.com/es/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) y [filtrado de HTML en GFM](https://github.github.com/gfm/#disallowed-raw-html-extension).
