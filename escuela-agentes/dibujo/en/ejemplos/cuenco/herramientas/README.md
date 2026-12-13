# Tools, inputs, and reproduction

The root of cuenco keeps only the **README, archive, progress board, SVG, and checklist**. Editable composites are in [montajes](../../../../common/ejemplos/cuenco/montajes/). Plans and notes are organized by the relevant part or in [documentation](../../../../common/ejemplos/cuenco/documentacion/). Each trial goes under pruebas/elemento/subparte/, with an additional series if necessary and separate scripts/, imagenes/, and revision/ directories.

## Rebuild a work session's working directory

Older scripts use relative names and paths. The repository is not flattened again to accommodate them: [preparar_prueba.py](../../../../common/ejemplos/cuenco/herramientas/preparar_prueba.py) creates **copies** in an empty temporary directory and verifies the blobs against [the manifest](../../../../common/ejemplos/cuenco/herramientas/RUTAS_PRUEBAS.json).

From the repository root, using Python 3:

```bash
python escuela-agentes/dibujo/common/ejemplos/cuenco/herramientas/preparar_prueba.py \
  --clon . --destino /tmp/cuenco-pie --grupo pie-correas
```

For a work session without a clone, run the script with `--ref <SHA completo>` instead of `--clon .`. The `pie-correas` group contains the sepia base and the dependencies for study 452. `--archivo NOMBRE` adds an inventoried dependency. The `todo` group materializes reproducible legacy resources; it does not download a copy of the documentation. `--sin-original` allows another authorized reference in the working directory. Run the specific script **from that working directory**. If it saves to a subfolder, create it there before running. Publish only new evaluated files in their trial paths, not the temporary inputs.

## Regenerate the progress board

From the `cuenco/` directory, run `python herramientas/generar_grafico_progreso.py`. This regenerates the SVG and overall checklist and rejects closure without evidence. In a temporary directory, you can pass explicit paths with `--tablero`, `--out`, and `--checklist`.

When run in the repository, the shared generator reads both language boards and writes one checklist per language and a single shared SVG. For a temporary study, pass `--tablero` and `--tablero-en` when you have both boards, and `--out` for the SVG.
