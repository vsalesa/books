# Qué hemos aprendido al intentar igualar el grafito y la aguada de C08

Fecha: 6 de diciembre de 2026. **Prueba de método; ningún resultado de esta carpeta está aceptado para montaje.**

## Evidencia, no promesas

| Prueba | Lo que comprobó | Lo que no comprobó |
|---|---|---|
| OpenRaster de seis capas ([vista previa](C08_CUENCO.jpg), [editable](C08_CUENCO.ora), [lectura en Krita](https://github.com/vsalesa/books/actions/runs/47624955642)) | Papel, cuenco, cordel, piedras y sombras se pueden editar por separado. GIMP CLI recompuso el mismo boceto con Pillow sin cambiar sus píxeles. | No era mano alzada ni se parecía al libro. Un export correcto no dice nada del nivel del dibujo. |
| [GIMP nativo, 324 trazos / 4 capas](https://github.com/vsalesa/books/blob/22a55b8a64fa6d62d46219dd1f2650cdd5406ba9/ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.png) | El vuelco se lee desde un dibujo original, sin SVG importado ni calco. | La sombra es una nube; la madera y la piedra no se distinguen bien. |
| [GIMP nativo, 2.462 trazos / 5 capas](PINCEL_GIMP_C08.png) · [control](https://github.com/vsalesa/books/actions/runs/47627133851) | Separar la manta y concentrar la sombra justo bajo el pie da un apoyo más claro. Hacer que la trama cambie con el pliegue es mejor que añadir grano uniforme. | La veta sigue demasiado regular y el interior no transmite la profundidad del referente. Multiplicar trazos no equivale a dibujar mejor. |
| [Krita: presión nativa](https://github.com/vsalesa/books/actions/workflows/presion-krita-c08.yml) | Control pendiente: misma trayectoria a presión baja y alta, y una rampa. La prueba medirá la diferencia de masa óptica, además de mostrar una curva de cuenco. | La diferencia de presión no acredita, por sí sola, volumen, textura ni estilo. |
| [Difusión local](generar_local.sh) | Contraste previsto: texto solo frente a texto y boceto propio. Sin reutilizar fotos ni enviar a un proveedor las referencias del libro. | Aún no se ha evaluado una imagen. No presuponer que conserve los objetos o el acabado. |

## Regla de producción

1. **Elegir qué contar antes de trazar.** La imagen del cuenco recién volcado sirve para estudiar materiales. Para contar la escena, preferimos el instante anterior: Elian mira a Daro y el lector ve rodar la primera piedra. No intentar resolver pose, encuadre y acabado como si fueran la misma cosa.
2. **Resolver geometría en pequeño.** En miniatura deben leerse el punto de apoyo, la dirección del vuelco, la diferencia entre el borde y el pie de madera y la relación causal entre cordel y dos piedras. Silueta y continuidad no se negocian a cambio de textura.
3. **Dibujar por material, no por filtro.** En madera la veta sigue la curvatura; en manta la trama gira y se comprime en los pliegues; en cuerda la torsión se lee donde la alcanza la luz; en piedra el grano es irregular. La sombra de contacto es localizada; la aguada más difusa se reserva para los medios tonos. Contraste y bordes cambian con la luz, no con un contorno de grosor constante.
4. **Cambiar una variable de cada vez.** Mantener encuadre y luz al comparar presión, tipo de pincel o acabado. Para medir presión, usar el mismo recorrido y un mismo pincel. Para juzgar ilustración, mirar a tamaño final y después al 100 %. Guardar el original editable y una vista plana, además de receta o código, herramienta y versión. No guardar descargas de modelos ni imágenes repetidas en el repositorio.
5. **Dos aprobaciones distintas.** La técnica pasa si se puede repetir, editar y exportar. El arte pasa si el cuenco, el cordel y la manta se entienden sin explicación y la lámina puede ponerse al lado de la referencia sin que salte el cambio de acabado. Revisar coherencia de los niños en una escena con rostros antes de extender el método a toda la serie. Si solo pasa el primer filtro, rotular «prueba», no «arte final».

Referencia concreta para estudiar materiales: [cuenco generado](../../../../ilustraciones/C08_CUENCO_PRUEBA_V1.png), no aprobado para insertarse en el libro. Estilo de familia y decisiones válidas: [inventario visual](../../../../ilustraciones/INVENTARIO.md). Confirmar que no se repiten dibujos entre planos del montaje.

## Límite operativo detectado en la generación local

Stable Diffusion 1.5 cargó con el ejecutable compatible de stable-diffusion.cpp `e92e86f` (compilación Ubuntu 24.04) y llegó a iterar en CPU: 2 de 20 pasos, en torno a 19 s por paso. El peso de 4 GB se verificó por SHA-256. El ejecutable más nuevo, compilado para Ubuntu 26.04, no se usa en el ordenador actual.

La sesión de cálculo no sobrevivió al siguiente arranque del entorno y no quedó un PNG recuperable; fue la segunda interrupción de la vía local. **Compatibilidad del motor demostrada, imagen no evaluada.** No volver a descargar y ejecutar en el mismo esquema esperando otro resultado. Para retomar, hace falta una máquina que conserve el proceso hasta la salida o una variante CPU más rápida que quepa en una ejecución; comprobar que abre la imagen al terminar y persistirla inmediatamente. No usar GitHub Actions para estas pruebas.

## Nueva práctica directa: veta y sombra (sin Actions)

[Estudio nuevo](C08_ESTUDIO_VETA.jpg) · [OpenRaster de cinco capas](C08_ESTUDIO_VETA.ora) · [fuente reproducible](estudio_veta.py). No es el retoque del dibujo volcado: es otro cuenco, visto desde arriba, para aislar el material. Se dibujó por código directamente, con Python, Pillow y NumPy, sin SVG importado, generador ni una aplicación de pincel nativo. Ejecutar `python estudio_veta.py` para regenerar.

La prueba separa las pinceladas casi concéntricas de la cara interior y las que siguen el casco por fuera. La franja de sombra pegada al pie lo apoya mejor que una mancha uniforme. Al verla al 100 %, el canto aún tiene un brillo demasiado continuo y la pared un acabado más digital que el dibujo de referencia. Próxima corrección de dibujo: interrumpir el brillo, darle un par de mellas al canto y trabajar una veta irregular en lugar de aumentar el número de rayas. No se incorpora al capítulo.

La práctica continúa en la [Escuela de dibujo](../../../../../escuela-agentes/dibujo/README.md), como ejercicios independientes. Se mantiene la ilustración original del cuenco en el libro.
