# Krita y GIMP: recetas, presión y controles

Primero decide si necesitas **presión de tableta**, **marcas con motor de pincel** o **edición/exportación por capas**. Son tres verificaciones distintas. Las CLIs de terceros enlazadas aquí no son prueba de que una app reciba presión. Una prueba técnica que pasa tampoco acredita la calidad artística.

## Krita

- **Referencias:** [skill CLI-Anything de Krita](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-krita/SKILL.md) para su interfaz de comandos; [ajustes y probador oficiales de tableta](https://docs.krita.org/en/reference_manual/preferences/tablet_settings.html) para entrada física.
- **Tableta física:** abrir Preferencias/Configurar Krita → Tableta → Probador. Confirmar que el lápiz emite varios valores de presión al trazar con suavidad y luego firme. El probador comprueba la entrada y no aplica la curva global del pincel. Ir al editor de pincel (F5), duplicar un preset sencillo de punta redonda; tamaño máximo inicial **42 px**, curva **lineal**, presión solo a **tamaño**, opacidad y flujo fijos al **100 %** para el control. Desactivar otras dinámicas que interfieran y repetir tres trayectos equivalentes: suave, firme y rampa. Alternar el sensor de presión apagado/encendido en una capa nueva. Guardar preset, versión, PNG y evidencia de entrada; ajustar la curva solo después. La presión física no está verificada por esta documentación.
- **Exportación comprobada:** [entrada ORA](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/C08_CUENCO.ora), [prueba histórica](https://github.com/vsalesa/books/actions/runs/47624955642). El control abrió seis capas, guardó KRA y exportó PNG 720 × 1080. En Linux con pantalla virtual local se usó esta receta, sin volver a activar ningún workflow:

```bash
# From a writable copy of the experiment folder
xvfb-run -a krita --export --export-filename "$PWD/cuenco.kra" "$PWD/C08_CUENCO.ora"
xvfb-run -a krita --export --export-filename "$PWD/cuenco.png" "$PWD/cuenco.kra"
test -s cuenco.kra && test -s cuenco.png
```

- **Presión programada experimental, no operativa verificada:** [presion_krita.py](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/presion_krita.py), depende de PyQt6, `Node.paintLine` expuesto y preset Basic-5 Size. En un lienzo 760 × 660 usa máximo 42 px, baja 0,18, alta 0,68 y rampa 0,13→0,94. Son **entradas propuestas que están en el código**, no parámetros aprobados: [la ejecución falló](https://github.com/vsalesa/books/actions/runs/47627925116), no hay salida aprobada. No usarlo como receta de producción ni confundir una llamada programada con presión física.

## GIMP

- **Referencias:** [skill CLI-Anything de GIMP](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-gimp/SKILL.md) para su interfaz de comandos; [dispositivos](https://docs.gimp.org/3.0/es/gimp-prefs-input-devices.html) y [dinámicas de pintura](https://docs.gimp.org/3.0/en/gimp-tool-dynamics.html) para la tableta y el trazado. La receta comprobada de abajo llama al motor de GIMP 3 / Python-Fu directamente, no al envoltorio CLI-Anything.
- **Tableta física:** habilitar el lápiz en Dispositivos de entrada según versión. En el editor de dinámica duplicar un preset editable; asignar **Presión → Tamaño** con curva lineal, no velocidad, aleatorio u opacidad todavía. Punto de partida para validar: pincel circular, 42 px, opacidad 100 %, dureza 55 %, mismo color. Hacer suave, firme y rampa con y sin dinámica, sin modificar tamaño entre trazos. La presión emulada al trazar un camino no demuestra presión de lápiz. No afirmar calibración sin verificar la entrada y la imagen.
- **Pincel nativo con tamaño variable por script, comprobado:** [pincel_gimp.py](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/pincel_gimp.py), [PNG](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.png), [XCF](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.xcf), [prueba histórica aprobada técnicamente](https://github.com/vsalesa/books/actions/runs/47627133851). Lienzo **820 × 1000**, semilla **107**, **2.462 trazos / 5 capas**, GIMP 3 de Debian 13 con Python-Fu y Xvfb. La función `stroke` asigna tamaño en píxeles, opacidad 0–100 y dureza dividida entre 100. Por defecto: **2 px, 70 % y 0,55**; la primera aguada usa **37–103 px, 2–7 %, dureza 0,20**. Cambiar solo el mando que responde al defecto. Usa `Gimp.paintbrush_default` con dinámica desactivada: **pincel del motor de GIMP, sin presión real**. La comprobación de esta sesión no repitió el dibujo: el GIMP disponible no tenía pantalla ni Xvfb. La prueba histórica sí generó y verificó los archivos.

```bash
# From a writable copy of the experiment folder, with GIMP 3 + Python-Fu
export ARTE_OUT="$PWD"
export GIMP3_DIRECTORY="$(mktemp -d)"
xvfb-run -a gimp --new-instance --no-interface \
  --batch-interpreter=python-fu-eval \
  -b 'exec(open("pincel_gimp.py",encoding="utf-8").read())' --quit
test -s PINCEL_GIMP_C08.xcf && test -s PINCEL_GIMP_C08.png
```

## Control común y parámetros trazables

1. **Mismo papel blanco o transparente, idéntico color oscuro, recorrido, longitud, velocidad aproximada y preset.** Si el objetivo es tamaño, mantener opacidad fija. Si es depósito, mantener tamaño fijo. Guardar el PNG sin redimensionar y comparable a 100 %.
2. **Tres trazos**, bajo, alto y rampa, más control sin dinámica. Registrar si la fuente fue tableta, API programada o tamaño por segmentos. Medir zonas del mismo ancho y alto, evitando extremos salvo que se estudien precisamente las puntas. El umbral 1,35 pertenece a esta calibración, no mide calidad de arte.
3. [`verificar_presion.py`](verificar_presion.py) requiere Python y Pillow. En esta sesión pasó tres pruebas sintéticas: respuesta fuerte/variable, rechazo de líneas iguales y rechazo de base vacía. Mide oscuridad sobre blanco y **no** identifica la procedencia. Coordenadas para la lámina experimental 760 × 660; en otra lámina elegir las cajas reales e indicarlas en el registro:

```bash
python verificar_presion.py lamina.png --ratio 1.35 \
  --low 200 69 510 115 --high 200 135 510 181 \
  --ramp-start 130 201 245 247 --ramp-end 510 201 625 247
```

4. **Guardar settings, evidencia y límites.** Editor/versión, sistema, preset/curva, tamaño, opacidad, flujo o dureza, modalidad de presión, PNG/editable, cajas medidas, resultado. Si falla la tableta, revisar entrada antes del pincel. Si falla la API, diagnosticar versión y exportación; usar tamaño programado o pintar con lápiz físico si está disponible, sin cambiar la etiqueta de lo demostrado. El siguiente paso artístico se decide con [la guía de diagnóstico y color](HERRAMIENTAS_Y_CALIDAD.md), no con un porcentaje de presión.
