# Krita y GIMP: recetas, presión y controles

[English version](../../../en/skills/copiar-por-observacion/EDITORES_Y_PRESION.md)

Primero decide si necesitas **presión de tableta**, **marcas con motor de pincel** o **edición/exportación por capas**. Son tres verificaciones distintas. Las CLIs de terceros enlazadas aquí no son prueba de que una app reciba presión. Una prueba técnica que pasa tampoco acredita la calidad artística.

## Krita y GIMP

Usar un editable de prueba del encargo, de varias capas, y registrar la versión y los ajustes realmente expuestos. Verificar por separado apertura, guardado, exportación y presión: una exportación o variación programada de tamaño no verifica presión de tableta. Conservar presets, salidas y registro de lo que falló.

## Control común y parámetros trazables

1. **Mismo papel blanco o transparente, idéntico color oscuro, recorrido, longitud, velocidad aproximada y preset.** Si el objetivo es tamaño, mantener opacidad fija. Si es depósito, mantener tamaño fijo. Guardar el PNG sin redimensionar y comparable a 100 %.
2. **Tres trazos**, bajo, alto y rampa, más control sin dinámica. Registrar si la fuente fue tableta, API programada o tamaño por segmentos. Medir zonas del mismo ancho y alto, evitando extremos salvo que se estudien precisamente las puntas. El umbral 1,35 pertenece a esta calibración, no mide calidad de arte.
3. [`verificar_presion.py`](../../../common/herramientas/observacion/verificar_presion.py) requiere Python y Pillow. En esta sesión pasó tres pruebas sintéticas: respuesta fuerte/variable, rechazo de líneas iguales y rechazo de base vacía. Mide oscuridad sobre blanco y **no** identifica la procedencia. Coordenadas para la lámina experimental 760 × 660; en otra lámina elegir las cajas reales e indicarlas en el registro:

```bash
python verificar_presion.py lamina.png --ratio 1.35 \
  --low 200 69 510 115 --high 200 135 510 181 \
  --ramp-start 130 201 245 247 --ramp-end 510 201 625 247
```

4. **Guardar settings, evidencia y límites.** Editor/versión, sistema, preset/curva, tamaño, opacidad, flujo o dureza, modalidad de presión, PNG/editable, cajas medidas, resultado. Si falla la tableta, revisar entrada antes del pincel. Si falla la API, diagnosticar versión y exportación; usar tamaño programado o pintar con lápiz físico si está disponible, sin cambiar la etiqueta de lo demostrado. El siguiente paso artístico se decide con [la guía de diagnóstico y color](HERRAMIENTAS_Y_CALIDAD.md), no con un porcentaje de presión.
