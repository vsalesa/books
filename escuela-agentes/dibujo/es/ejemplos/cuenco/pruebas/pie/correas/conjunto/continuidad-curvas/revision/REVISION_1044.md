# 1044 · 22 dic., 01:00 Madrid · Once correcciones de perfil y relieve 1044 · 42 cotejos desde la lámina 1002 (91 desde la 953).

No adoptada. B3 enlaza mejor al salir y D2 suaviza el exterior, pero A4 deja un abultamiento y D5 sigue difuso. 992 retenida, máster intacto, archivado 37/100.

Una sola ejecución desde 992, dos ajustes de perfil y nueve de relieve sin solape: 1.797 píxeles y 14 controles íntegros. Se revisaron los once recortes, el pie entero y la superposición al 50 %. Rojo respecto de 992. Los controles de píxel no bastan para aceptar una forma.

[Comparativa a pie entero](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1044_PIE.jpg) · [Once recortes numerados](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1044_RECORTES.jpg) · [Mapa y plan previos](REVISION_1043.md#preparación-de-la-próxima-tanda)

- (corrección) A2: 3/7 caídas interiores frente a 1/7 en 992 a σ1,15; el borde se conservó.
- (corrección) A3: se oscurece el valle sin otra raya clara, pero no recupera todo el relieve.
- (corrección) A4: acerca el borde en el centro, con un abultamiento visible en la salida. Bloquea la adopción.
- (corrección) B3: la caída en la salida sube de 6/12 a 11/12 a σ1,15; la entrada solo 3/11.
- (corrección) B4: el relieve gana contraste local, pero no se recupera la caída inferior fiable.
- (corrección) C1: la luz se hace visible como marca local; no aparece el retorno continuo esperado.
- (corrección) C3: se evita la caída prematura, sin recuperar el pliegue completo.
- (corrección) C4: el retorno claro se desplaza localmente sin mover el contorno; falta continuidad.
- (corrección) D2: el exterior se aproxima en el tramo medio; la salida fija se mantiene.
- (corrección) D4: cambia el hombro, pero no mejora la continuidad a varias escalas.
- (corrección) D5: baja el contraste contra 992, pero el borrón se sigue leyendo y 1043 daba mejor contraste local.

Siguiente: conservar solo la evidencia. Para A4, reconstruir la tangente de salida con anclas continuas, no volver a empujar el centro. Conservar la continuidad parcial B3 sin prolongar una mancha en su entrada. No tocar el máster ni iniciar hilos.

[Script y entradas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_conjunto_1044.py) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/campos_1044.csv) · [Datos y controles](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1044.csv). Desde scripts: `OPENBLAS_NUM_THREADS=1 python lote_conjunto_1044.py ORIGINAL.png 992.png SALIDA`.
