# La jarra: animación artesanal por poses · prueba C01

[MP4 de 5,5 segundos](C01_GIRO_JARRA_POR_POSES.mp4) · [Lámina de poses](CONTACTO_POSES.jpg) · [44 exposiciones y 13 poses principales (ZIP)](C01_DIBUJOS_Y_POSES.zip)

Agarre, giro, comprobación de la grieta y retirada del pulgar. La cámara no cambia. 13 poses principales definidas manualmente sobre la ilustración base; 44 exposiciones calculadas a partir de ellas. Cada exposición se mantiene durante tres fotogramas de vídeo (8 exposiciones/s, salida a 24 fps) y hay pausas sostenidas, sin disolver las poses entre sí. No son 44 reilustraciones independientes. No se usó un servicio de generación de vídeo.

**Prueba**, no integrada todavía en los 16 minutos. Sin voz en este plano aislado; en el capítulo conserva la pista completa de Santa. Comprobados 132 fotogramas y fondo superior inmóvil entre los dibujos contrastados. SHA-256 del MP4: `e458517bd7fe98a4500f4f8991f47bd7bd0e77085771a359c26a7828c2d23701`.

Para regenerar: copiar [la ilustración original p02](../../../shorts/c01-piloto/p02.jpg) a `base.jpg` delante de `animar.py`; ejecutar con Python, Pillow, NumPy, SciPy y FFmpeg. [Archivo de poses](poses.json).
