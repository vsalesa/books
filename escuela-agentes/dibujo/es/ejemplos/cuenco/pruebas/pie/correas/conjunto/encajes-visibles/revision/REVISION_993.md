# Contraste de planos receptores 993

Se revisaron los 18 puntos antes de intervenir. Una salida con tres correcciones de gradiente relativo A3/B4/D4 (737 píxeles frente a 992). Mejoran lecturas locales, pero no se aprecia un mejor encaje en el pie entero. No adoptar 993. Se conservan 992 como selección de estudios, 982 como base general y máster 452 intacto. D5 y los largos no se tocaron.

[Pie entero/rojo](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/encajes-visibles/imagenes/RECEPTORES_993_PIE.jpg) · [A3](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/encajes-visibles/imagenes/RECEPTORES_993_A.jpg) · [B4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/encajes-visibles/imagenes/RECEPTORES_993_B.jpg) · [D4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/encajes-visibles/imagenes/RECEPTORES_993_D.jpg) · [Lecturas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/encajes-visibles/datos/medidas_993.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/encajes-visibles/scripts/gradientes_receptores_993.py)

[Mapa numerado A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg)

Campo de ajuste suave entre anclas: derivado del contraste relativo entre ventana receptora y ventana de control, con intensidad limitada. Rojo = diferencias frente a 992, turquesa = campo de luminancia aplicado. No se copian píxeles del original ni se modifican los perfiles.

## Antes de dibujar

- **A1 · protegido**: Conservar arco de 989; falta sombra de las yemas, no otro movimiento.
- **A2 · pendiente**: Cresta y veta no separables con anclas.
- **A3 · ensayo**: Restituir la pendiente amplia de piel respecto a cuero, sin añadir raya ni tocar silueta.
- **A4 · protegido**: Conservar giro exterior ensayado en 989.
- **A5 · protegido**: Conservar sombra de contacto como control.
- **B1 · protegido**: Proteger la entrada que mejoró localmente en 991.
- **B2 · protegido**: Conservar la curva superior de 987.
- **B3 · protegido**: Proteger la diagonal existente y su tramo inferior.
- **B4 · ensayo**: Crear gradiente continuo del plano receptor, sin tomar la franja oscura como muestra de plantilla.
- **C1 · protegido**: Conservar la curva superior 989.
- **C2 · protegido**: Proteger transición a nudo.
- **C3 · pendiente**: Cuero y cabo se ocultan entre sí.
- **C4 · protegido**: Conservar las dos caras ensayadas en 991.
- **D1 · pendiente**: El cabo oculta el arranque.
- **D2 · protegido**: Proteger arco exterior de 989.
- **D3 · protegido**: Proteger giro interior 988.
- **D4 · ensayo**: Modelar el gradiente de la plantilla de talón antes del canto; preservar el contacto oscuro.
- **D5 · pendiente**: Sin un ancla superior nueva; conservar 990, sin otro aclarado local.

## Resultado en una salida

- [ ] (corrección) **A3**. No aceptar: el contraste a y350 se acerca (22→35; referencia 53), pero sigue invertido en y358 (−27→−8; referencia +69). El dedo aún no se separa bien de la correa.
- [ ] (corrección) **B4**. No aceptar: en x1203 aumenta la diferencia entre plantilla y cuero (45→55; referencia 71), pero el remate parece pegado al pie entero.
- [ ] (corrección) **D4**. No aceptar: en x1263 aumenta la diferencia de planos (7→30; referencia 50), pero la franja sigue sin dar un apoyo natural.

No repetir retoques de valor o muestras locales en A3/B4/D4. Antes de otro dibujo, probar el encaje en un esquema de masas separadas sin sombreado (cuero, piel, plantilla, canto) y validar que las uniones se entienden a tamaño final. Si no se ven dos límites, dejar el punto pendiente. Mantener el repaso completo A1–D5.

Rúbrica: L5c (0,59 nominal) para A3 y P5a (0,40) para apoyos B4/D4. Sin nota ni casillas cerradas. Las sondas son contrastes relativos, no medidas de anchura. Reproducir con el script, original sin recortar y exportación 992.
