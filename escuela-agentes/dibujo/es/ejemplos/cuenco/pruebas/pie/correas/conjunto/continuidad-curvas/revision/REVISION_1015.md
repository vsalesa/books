# Prueba 1015 · Diez perfiles sustituidos sobre 992

**18 dic., 05:30 Madrid · Diez perfiles sustituidos 1015 · 13 cotejos desde la 1002 mostrada a las 19:45 (62 desde la lámina 953).** B4 recupera valores locales, pero C4 y D1 se leen como recortes pegados y A1 deja una mancha. 1015 no se adopta; 992 retenida, máster intacto.

[Pie](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1015_PIE.jpg) · [Recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1015_RECORTES.jpg) · [Estudio](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1015_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/planos_1015.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_planos_1015.py)

[Mapa numerado A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg)

Diez cambios en una sola salida, 3.505 píxeles desde 992, sin solapes y seis recortes reservados idénticos. En vez de sumar cintas de luz, se reemplazaron los perfiles normales con extremos conservados de 992 y se atenuó parte de su detalle fino cerca de la transición anterior. No se copiaron píxeles del original. Misma escala, superposición al 50 % y rojo contra 992.

Décima corrección, **C2**: en x1220/1224/1228 la caída del original se sitúa en y235/236/237; 992 conserva casi la posición, pero da −3,1/−6,9/−5,3 frente a −12,4/−13,4/−10,1 Y′/px. A σ1,2 y controles σ0,85/1,65, usando mediana de tres columnas. Reemplazar la caída en el tramo final, no el bolsillo anterior de 1013. Las otras nueve se justifican en la [revisión precedente](REVISION_1014.md).

## Revisión de los 18 puntos antes de ejecutar

- **A1 · Incluido.** Entrada al contacto antes de y296; conservar pliegue inferior.
- **A2 · Fuera.** No se ha homologado el segundo flanco; no repetir la pieza pegada.
- **A3 · Incluido.** Sustituir el flanco prematuro y recuperar las dos caras de la hendidura.
- **A4 · Fuera.** El ribete no es homólogo del plano receptor aún.
- **A5 · Incluido.** Reconstruir la rampa anterior al canto, sin mover la caída.
- **B1 · Incluido.** Recuperar el labio anterior sin trasladar la salida.
- **B2 · Fuera.** La evidencia favorable de 1013 no se arrastra a 992.
- **B3 · Fuera.** No reejecutar el tramo de 1014 sin una nueva delimitación.
- **B4 · Incluido.** Reemplazar los dos flancos del arco receptor temprano, no el extremo de B.
- **C1 · Fuera.** No se vuelve a suavizar un borde que no se resolvió en 1014.
- **C2 · Incluido.** Reponer la caída x1218–1228 sin moverla; conservar C3.
- **C3 · Fuera.** Cresta de 1014 solo como evidencia, no se reejecuta.
- **C4 · Incluido.** Sustituir la frontera prematura y recuperar la salida visible del cuero.
- **D1 · Incluido.** Componer las dos transiciones entre cabo y arranque, sin entrar en D2.
- **D2 · Fuera.** La corrección del hombro no se arrastra desde 1014.
- **D3 · Fuera.** No hay nueva evidencia para cambiar el flanco interior.
- **D4 · Incluido.** Flanco alto de apoyo antes de la raya clara, sin modificar la suela.
- **D5 · Incluido.** Concentrar el contacto en y274–278 conservando centro, sombra natural y extremos.

## Resultado por punto

- (corrección) **A1** · El valle aparece, pero se lee como una mancha aislada.
- (corrección) **A3** · Regresa la cara iluminada en el recorte; queda un canal demasiado liso.
- (corrección) **A5** · La rampa sigue sin alcanzar el original y aparece una marca antes del canto.
- (corrección) **B1** · Se acerca la salida medida y persiste el cambio de plano brusco.
- (corrección) **B4** · El perfil local se acerca, pero el pie entero muestra un área plana en vez del apoyo.
- (corrección) **C2** · Pierde continuidad en el flanco claro; no mejora el borde.
- (corrección) **C4** · Desaparece parte del borde prematuro, pero el plano añadido termina como una pestaña abrupta.
- (corrección) **D1** · Mejoran dos puntos interiores y aparece un recorte visible al salir al fondo.
- (corrección) **D4** · El apoyo queda plano y su cresta sube demasiado.
- (corrección) **D5** · El borrón no desaparece; el flanco lateral sigue sin la transición correcta.

En B4 la lectura x1202/y354 pasa de 140,5 a 164,6 (referencia 163,8), pero no compensa la pérdida de continuidad. No repetir el reemplazo por ventanas rectas: el comienzo y fin de esas ventanas aparecen como bordes nuevos. Antes de otra salida hay que trazar el contorno completo de las superficies, comprobarlo con puntos reservados y componer los planos siguiendo ese contorno, no por filas aisladas. 992 estudio retenido, 982 base de pintura y máster 452 intacto. Archivo: 8/100.

## 18 dic., 06:00 Madrid · Contornos continuos antes de volver a pintar

Dejé de ajustar puntos aislados. Seguí una transición con el mismo signo, penalizando saltos entre cortes, y reservé cortes alternos: el suavizado se hizo solo en la dirección normal, sin usar el corte reservado para ajustar la trayectoria. Luego comprobé las tres escalas. El recorrido describe una transición visible, no el ancho de la correa.

- **C4 (corrección candidata):** entre y209/213/217/221/225, la salida del original pasa por x1278/1278/1276/1273/1273. La 1015 pasa por x1274/1280/1279/1274/1268: se acerca en el centro y vuelve de golpe a la frontera antigua. Preparar una sola curva unida al retorno, con sus extremos fuera de la ventana fallida.
- **D1 (corrección candidata):** el original sigue x1279/1281/1282/1281/1281 en y238/242/246/250/254. La trayectoria continua de 1015 sigue la de 992 (1275/1275/1275/1276/1280 a σ1,2), pero pierde fuerza: mediana en los cortes reservados de 21,2 a 8,0 (referencia 15,2). Reconstruir la salida exterior desde el cabo y su enlace inferior, no debilitar otra vez el borde interior. En la franja x1279–1284, el gradiente vertical medio de y243 subió de 0,7 a 12,7 frente a 5,3 del original: el extremo de la ventana se ve.
- **A1 (corrección candidata):** la entrada del contacto es casi horizontal en el original, y289–291 entre x990–1022. 1015 alcanza y289 en x994–1006, pero regresa a y296/298/299 en x1014/1018/1022. El fallo es de unión a los lados de la sombra. Extender la trayectoria de forma continua antes de decidir cuánta oscuridad necesita; conservar el pliegue inferior.

[Script de trazado y cortes reservados](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/trazar_contornos_1015.py). Mediana del desacuerdo entre traza completa y cortes alternos: 0–0,5 px para el original a σ1,2. Tres candidatos de contorno, no repintados. 1015 último cotejo, 992 retenida, máster intacto, archivo 8/100.

## 18 dic., 06:30 Madrid · separar perfil y plano de apoyo

Diagnóstico desde 992, sin dibujo nuevo. Coordenadas de la comparativa registrada. Picos de derivada firmada a σ=1,2, comprobados también a 0,85 y 1,65; son transiciones tonales, no anchuras físicas.

- (corrección) **A3:** a y=346, las dos transiciones de la referencia están en x1064/1068, con fuerzas 23,4/17,6. La 1015 se acerca (1065/1071), pero ambas se debilitan (11,0/10,2). Mantener dos caras desiguales (en la referencia, medias 222,2 y 154,8 a ambos lados); no añadir otra raya oscura.
- (corrección) **B4:** a x1208, el plano receptor y366–369 conserva la media 212,7 en 992 y en 1015, frente a 126,0 en el original. En 1015 el borde anterior ya coincide en y347. Separar el plano receptor del borde y conservar ese anclaje; no prolongar la correa ni mover la suela.
- **D4:** a x1264, el límite anterior de 1015 vuelve a y328, pero el segundo sigue en y347 frente a y338 en la referencia; el sector y350–353 sigue en 217,2 frente a 147,2. No desplazar el contorno de la suela siguiendo ese pico. Falta delimitar dónde termina el plano de apoyo.
- (corrección) **C2:** a x1220/1224 el repintado elevó la fuerza del rebote a 16,2/16,8 frente a 6,3/5,5 en el original. El rebote del original es suave; la caída precedente domina. No extrapolar el tramo más allá de x1228: en x1230 cambia la forma del perfil.

Se añaden A3, B4 y C2 a los candidatos de geometría C4, D1 y A1. D4 sigue en diagnóstico. 992 retenida, 1015 último cotejo, máster intacto; archivo 8/100.
