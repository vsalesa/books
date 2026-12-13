# Herramientas, insumos y reproducción

La raíz de cuenco conserva solo **README, archivo, tablero, SVG y checklist**. Los montajes editables están en [montajes](../../../../common/ejemplos/cuenco/montajes/). Los planes y notas se organizan por la parte correspondiente o en [documentación](../../../../common/ejemplos/cuenco/documentacion/). Cada prueba va bajo pruebas/elemento/subparte/, con una serie adicional si hace falta y scripts/, imagenes/ y revision/ separados.

## Reconstruir el directorio de trabajo de una tanda

Los scripts antiguos usan nombres y rutas relativas. El repo no vuelve a aplanarse para admitirlos: [preparar_prueba.py](../../../../common/ejemplos/cuenco/herramientas/preparar_prueba.py) crea **copias** en un directorio temporal vacío y verifica los blobs con [el manifiesto](../../../../common/ejemplos/cuenco/herramientas/RUTAS_PRUEBAS.json).

Desde la raíz del repo, con Python 3:

```bash
python escuela-agentes/dibujo/common/ejemplos/cuenco/herramientas/preparar_prueba.py \
  --clon . --destino /tmp/cuenco-pie --grupo pie-correas
```

Para una tanda sin clon, usa el script con `--ref <SHA completo>` en lugar de `--clon .`. El grupo `pie-correas` contiene la base sepia y las dependencias del estudio 452. `--archivo NOMBRE` agrega una dependencia inventariada. El grupo `todo` materializa recursos reproducibles antiguos; no descarga una copia de la documentación. `--sin-original` permite usar otra referencia autorizada en el directorio de trabajo. Ejecuta el script concreto **desde ese directorio de trabajo**. Si guarda en una subcarpeta, créala ahí antes de ejecutar. Solo publica los nuevos archivos evaluados en sus rutas de pruebas, no los insumos temporales.

## Regenerar tablero

Desde el directorio `cuenco/`, ejecuta `python herramientas/generar_grafico_progreso.py`. Regenera el SVG y la lista global, y rechaza el cierre sin evidencia. En un directorio temporal se pueden pasar rutas explícitas con `--tablero`, `--out` y `--checklist`.

Al ejecutar el generador compartido desde el repositorio, lee los tableros de ambas ediciones y genera una lista por idioma y un solo SVG común. Para ensayos temporales, usa `--tablero` y `--tablero-en` si hay dos tableros, y `--out` para el SVG.
