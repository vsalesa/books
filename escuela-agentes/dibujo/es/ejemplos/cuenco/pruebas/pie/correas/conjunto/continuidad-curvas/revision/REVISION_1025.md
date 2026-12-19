# 1025 · Perfiles acotados

**19 dic., 01:00 Madrid · Diez perfiles 1025 · 23 cotejos desde la 1002 mostrada a las 19:45 (72 desde la lámina 953).**

A3 y D3 recuperan relieve local, pero C4 deforma el contorno y A4 deja una marca. No se adopta: 992 retenida, máster intacto.

Una ejecución desde 992, diez cambios y 1.707 píxeles. Sondas: 26 más cerca, una intacta y tres más lejos (no son medidas de forma). Huellas significativas disjuntas, nueve controles intactos y ningún cambio en D4. Archivado: 18/100.

[Pie completo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1025_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1025_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1025_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/perfiles_1025.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_perfiles_1025.py) · [Plan A1–D5](TANDA_TRAS_1024.md)

- **A1 (corrección):** La cresta antigua baja, pero la transición sigue visible.
- **A2 (corrección):** Pliegue interior más oscuro; falta textura.
- **A3 (corrección):** Valle desplazado y recuperado; falta relieve a escala completa.
- **A4 (corrección):** La rampa se acerca, pero se ve el empalme.
- **B2 (corrección):** Valle distal recuperado, entrada intacta.
- **B4 (corrección):** Contacto más visible, no continuo.
- **C1 (corrección):** Vuelve el par luz/sombra; transición localizada.
- **C4 (corrección):** El desplazamiento concentra un bulto.
- **D2 (corrección):** Rampa suavizada sin mover el borde en la sección medida.
- **D3 (corrección):** Giro interior más legible en recorte.

En A1 x1032, el salto y303→304 baja de +56,4 a +13,4; la subida y296→297 queda +21,0 frente a +30,2 en el original. En A3 y331, la pendiente del valle se desplaza a x1060–1061 pero llega a −17,0 frente a −37,0 en x1061→1062 en el original. C4: no repetir un desplazamiento local del contorno sin alinear la unión con el resto del arco. D4 sigue en pausa.

## Cotejo de empalmes · 19 dic., 01:30 Madrid

Sin render nuevo. [Medidas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1025.csv) · [Script de lectura](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_empalmes_1025.py)

- **C4:** En y208–212 la cresta de la 1025 cae en x1277 como la referencia en la ventana exterior; en y214 vuelve a x1273 y en y216 a x1268. El original en esas estaciones sigue en x1277 y x1274. Ampliar la ventana rescata la cresta de la 992 en y216–224, pero mezcla el borde interior del original en y210–212. Próximo diseño: identificar y seguir las dos crestas por separado; extender el diagnóstico hasta reencontrar los dos extremos, no desplazar solo el tramo central.
- **A4:** En x1111, y329→330, el original sube +33,8 y la 992 apenas cambia (+0,2); la 1025 baja −38,8. Entre y332–342 el máximo local de la nueva rampa sigue en la misma x que en 992. Reducir el contraste del borde viejo no basta: antes de ensayar otro perfil hay que ubicar el contorno en toda la entrada y comprobar también la pendiente longitudinal.

Son picos y pendientes de luminancia, no ancho físico ni medidas de calidad. La 992 se mantiene. D4 sigue en pausa. Archivo: 18/100.

## Trazado de dos contornos · 19 dic., 02:00 Madrid

[81 líneas: cabecera y 80 cortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/arcos_1025.csv) · [Trazador](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seguimiento_arcos_1025.py)

- **C4:** Al seguir la misma cresta exterior en todo el arco, las diferencias original−992 en y197/203/209/215/218/224/236 son −4/−1/+4/+9/+10/+6/+4 px. El error cambia de signo y no se cierra donde terminaba la 1025. No aplicar un parche ni una traslación uniforme. Para otra tanda, continuar el trazado por abajo hasta un empalme verificable y controlar que no se deforme la cresta interior.
- **A4:** En y323/329/335/343/350, las diferencias original−992 son +13/+12/+9/+6/+1 px. El error ya está antes de la ventana editada. La cresta exterior del original se debilita en y335–338, donde el máximo sin seguimiento puede saltar a otra estructura. No volver a oscurecer el borde existente: primero comprobar la correspondencia física desde la entrada.

Trazado guiado por corredores y continuidad, no segmentación automática ni ancho físico. Se usan 43 cortes de C4 y 37 de A4 a escala de la 992, sin render ni cambio de puntuación. Próximo paso: buscar anclajes verificables fuera de ambas ventanas y revisar el resto del mapa antes de armar una tanda de al menos diez correcciones independientes.

## Zonas de reserva · 19 dic., 02:30 Madrid

[30 cortes, 540 muestras](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/reservas_pos1025.csv) · [Script de lectura](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_reservas_1025.py)

- **B1:** Entrada proximal, x1096–1102. En x1099 el original es +68 a +69 niveles más claro en el centro (y302–304); no repetir el ajuste distal x1111. Antes de desplazar la transición de y310, separar labio y sombra del cruce.
- **B3:** Cara distal x1158–1164. En x1158/y335 el original baja 56 niveles; en x1164/y345 baja 68. Seguir la banda oblicua, no extender el resalte de x1147.
- **C2:** Hombro proximal x1177–1189. En x1177/y220 la cresta ascendente coincide (+35 original, +61 estudio) pero le falta la caída anterior (−43 original, −5 estudio en sus mínimos). No mover el borde como primera medida; aislar el par.
- **D1:** Salida y259–265. En y262/x1287 el original está 85 niveles por debajo; en y265 la subida más fuerte se desplaza de x1287 a x1290. Delimitar este enlace antes de y268, sin entrar en D5 ni en D4.
- **A5 y C3:** Reservas sin receta. En A5 aún se cruzan dos crestas cerca de x1095–1107. En C3 y219 cambia de signo respecto al tramo y207–216: comprobar si ya pertenece al retorno del pliegue antes de extender una sombra.

Sin render. Estas observaciones no prueban ancho ni alteran la 992, el máster o el archivo (18/100). No ejecutar sin 10 correcciones compatibles y con evidencia.

[Plan tras 1025 / Plan after 1025](TANDA_TRAS_1025.md)
