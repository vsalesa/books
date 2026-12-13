# Organización de la Escuela de dibujo

Estas normas se aplican dentro de escuela-agentes/dibujo; no cambian la organización de los manuscritos ni de otros proyectos.

- La skill contiene instrucciones transferibles, plantillas y herramientas genéricas. Un ejercicio, sus capas, imágenes, recortes y tablero se guardan bajo su propia carpeta de ejemplos.
- En la raíz de cada ejemplo quedan la entrada README, el tablero y su gráfico, el plan o diagnóstico vigente, referencias/master editables y las dependencias compartidas que deban mantener ruta. Las **pruebas nuevas** van en `pruebas/<elemento>/<subelemento>/` (por ejemplo `pruebas/pie/correas/`), no en la raíz.
- Guarda el comparativo, las capas específicas y el script del ensayo juntos. Documenta el comando, el directorio desde el que se ejecuta y las dependencias. Los scripts históricos archivados pueden seguir necesitando ejecutarse desde la raíz del ejemplo; respetar lo que indique su receta. Verificar los enlaces y reabrir el resultado antes de publicarlo.
- Conserva nombres estables por prueba; usar commits o tags para versiones, no duplicados por fecha. El tablero enlaza a los artefactos en su subcarpeta y a la evidencia por commit cuando se comparte fuera del repositorio. Antes de mover un recurso, buscar consumidores (Markdown, scripts, montajes y automatizaciones), corregir rutas y verificar que se pueden volver a abrir. No mover un máster, una dependencia en uso o una entrada compartida sin esa comprobación.
