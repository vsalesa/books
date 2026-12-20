# 20 dic., 09:00 Madrid · Diez planos de volumen 1036 · 34 cotejos desde la 1002 mostrada a las 19:45 (83 desde la lámina 953).

B2 y C2 recuperan volumen local sin mover sus bordes. A1 y D5 dejan manchas claras que no pertenecen a la forma. No se adopta: 992 retenida, máster intacto.

[A1–D5](PLAN_1036.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/volumen_1036.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1036.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_volumen_1036.py)

Una ejecución, 1900 píxeles, diez huellas disjuntas, 0/42 cierres; archivado 29/100. Verificador estricto 0, ocho controles sin alertas. B2/x1186: −3,29→−21,14 (referencia −27,46); C2/y237: +1,23→−14,78 (referencia −21,93). D5/y259: +1,20→+19,35, pero la lectura global no mejora.

- (corrección) A1: aparece el lomo, pero aislado como mancha.
- (corrección) A3: cuero algo más convexo; piel no retocada.
- (corrección) A5: baja el rebote, aún no forma la concavidad.
- (corrección) B2: valle más legible sin trasladar la rampa.
- (corrección) B4: aparece un hombro, pero el contacto se separa.
- (corrección) C1: el plano superior gana luz; aún demasiado uniforme.
- (corrección) C2: vuelve el valle anterior sin desplazar el cordón.
- (corrección) C3: sube el relieve local; protección C4 intacta.
- (corrección) C4: pliegue interior más oscuro sin mover el contorno, aún lejos en y187.
- (corrección) D5: aumenta la convexidad medida, aparece una mancha clara.

Siguiente: conservar B2/C2 como evidencia local. No repetir el realce centrado en D5: la piel necesita una transición conectada a sus valores vecinos, no una cresta aislada.

## 20 dic., 09:30 Madrid · Continuidad tonal (sin nuevo dibujo)

24 diferencias consecutivas por estación, medianas de tres líneas y dos suavizados (σ 0,8 y 1,4). Una inversión nueva requiere pendientes opuestas de original y candidata de magnitud ≥3 niveles/píxel, no presentes con ese umbral en 992. No son muestras independientes ni medidas de anchura.

- **A1**: 4 inversiones nuevas a σ 0,8 y 1 a σ 1,4. En x1000, y286→287, la original sube +4,55 y el retoque pasa de −2,67 a −4,20. El brillo no continúa en el sentido de la cara.
- **D5**: sin inversiones nuevas al umbral, pero el descenso se adelanta y se concentra. En y259, a σ 0,8, el mayor descenso de x1257 a x1263 está en x1259→1260 (−8,48) en 1036, frente a x1261→1262 (−18,67) en el original. En x1262→1263, 1036 ya cae solo −1,38 frente a −11,19. No acercar el pico de claridad: el problema es el enlace hacia la sombra del cuero, que sigue protegida.
- **B2/C2**: B2 no añade inversiones a ninguna escala. C2 añade una a σ 0,8 en y237, ninguna a 1,4; conservar ambas como pistas locales, no como aceptación.

Método reproducible: desde scripts/, ejecutar `python diagnostico_continuidad_pos1036.py ORIGINAL RETENIDA CANDI../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_pos1036.csv SALIDA.csv`. Control 992 contra sí misma: cero inversiones nuevas. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_continuidad_pos1036.py). No sumar esta medición como prueba; 29/100, 992 retenida, máster intacto.

## 20 dic., 10:00 Madrid · C4: separar el giro del contorno

Cotejo a igual escala, 20 alturas, dos escalas de suavizado (σ 0,8 y 1,4). Se mide la caída piel→pliegue por separado de la subida cuero→fondo. Los máximos de pendiente no definen por sí solos la anchura: se descartan si tocan el límite de búsqueda o saltan a otra estructura.

- **y187:** giro interior x1262,5 en original, x1259,5 en 992 y 1036 a ambas escalas. El exterior está en x1267,5 frente a x1273,5; 1036 no lo mueve. La separación de las dos señales es 5 frente a 14 px: oscurecer el centro no cierra el desfase del giro.
- **y191:** giro interior aún 2–3 px hacia la piel en 1036. En y199 queda 2–3 px desfasado sin retoque. En la parte alta, la dirección coherente para el pliegue interior es hacia la derecha (hacia el cuero), sin perseguir el contorno externo.
- **y207–217:** la referencia toca el límite interior en y207 y cambia de pico entre escalas en y217. No prolongar la misma corrección hacia abajo ni retirar el control de C3; ahí la línea de contacto aún no está resuelta.

Siguiente: trazar el giro alto con dos anclas y limitarlo antes de la unión. Mantener el contorno exterior fijo también en la zona alta durante esta prueba, no solo en y207–224. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_c4_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_bordes_c4_pos1036.py). Desde scripts/, ejecutar `python diagnostico_bordes_c4_pos1036.py ORIGINAL RETENIDA CANDI../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_c4_pos1036.csv SALIDA.csv`. Sin nuevo dibujo; 992 retenida, 29/100.

## 20 dic., 10:30 Madrid · Criba de aportes aislables

[Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/aportes_pos1036.jpg) · [Huellas](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/aportes_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejo_aportes_pos1036.py). Son recortes de las pruebas existentes, nunca un dibujo nuevo. 11 huellas completas comprobadas contra 992: sin solape ni contacto con otros retoques del mismo estudio a un radio de 2 px (distancia Manhattan). Separación técnica no implica mejora visual.

- A1: fuera; excluir la mancha de luz.
- A2: fuera; el cruce debe leerse, no solo aclararse.
- A3: fuera; el relieve no recupera el borde.
- A4: fuera; queda un escalón.
- A5: fuera; sigue la banda separada del apoyo.
- B1: fuera; el grupo de píxeles de 1035 toca otro retoque, aislar primero.
- B2: conservar como candidato local; valle de 1036 sin nuevas inversiones medidas.
- B3: fuera; misma necesidad de separar su huella.
- B4: fuera; el hombro no recupera la unión.
- C1: conservar como candidato local; transición 1032, sin subir el brillo de toda la cara.
- C2: conservar como candidato local; 1036 actúa antes del cordón sin desplazarlo.
- C3: fuera; no alcanza el relieve del original y deja una marca oscura.
- C4: fuera de la recombinación; preparar el giro alto con las anclas ya medidas.
- D1: fuera; falta candidato aislado en esta selección.
- D2: protegido; señales de borde ambiguas.
- D3: fuera; transición más suave en 1032, pero el giro se aplana.
- D4: conservar como candidato local; 1035 reduce contraste sin añadir una segunda suela.
- D5: fuera; no incorporar aclarados centrados.

Cuatro aportes reutilizables para cotejo, **no aprobados en conjunto**. No basta para ejecutar. Combinar solo cuando haya al menos diez cambios distintos defendibles, incluidos tratamientos nuevos de los fallos sin aporte, y comprobar en pie entero. Reproducir junto a los PNG limpios de 1031, 1032, 1035 y 1036: `python cotejo_aportes_pos1036.py ORIGINAL RETENIDA BASE_DE_SALIDA`. 992 retenida, 29/100.

## 20 dic., 11:00 Madrid · B1 y B3: separar campos, no recortar el resultado

Las huellas se tocan al dilatarlas (B1: 9 píxeles vecinos; B3: 7), pero los campos originales no se superponen. La suma de los 11 campos reproduce **exactamente** la 1035 archivada. No se recompuso una candidata ni se copiaron píxeles del original. La lámina muestra la 1035 sin cambios en su panel limpio; solo el rojo selecciona una huella.

- **B1 entra como aporte local recuperable:** 176 píxeles. En 24 estaciones el error RMS del pico de pendiente baja de 2,29 a 1,87 px; en x1143–1153, de 3,19 a 2,39 px. No aumenta el salto máximo de segunda diferencia (1 px). No equivale a anchura ni aceptación; cotejar la unión a escala final.
- **B3 queda fuera:** 210 píxeles. Los cuatro contrastes ajustados se acercan, pero la franja clara sobre el material vecino sigue visible. Antes de rehacerla, separar el apoyo de la luz de cara, no recortar la misma franja.

B1 se suma a B2, C1, C2 y D4 como quinto aporte aislable. No se alcanza el mínimo de diez. [Lámina](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/anclas_aisladas_pos1036.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_aisladas_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/aislar_anclas_pos1036.py). Ejecutar desde scripts/: `python aislar_anclas_pos1036.py ORIGINAL RETENIDA PNG_1035 BASE_DE_SALIDA`. 992 retenida, máster y contador 29/100 intactos.

## 20 dic., 11:30 Madrid · Anclas para reconstruir perfiles

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_reconstruccion_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_reconstruccion_pos1036.py). Medianas de tres líneas, dos escalas; se anotan máximos con signo, sin confundirlos con anchura. Se rechazan picos de ventana extrema, débiles o que cambian de estructura. El indicador de CSV solo filtra borde de ventana y amplitud; no sustituye el cotejo.

- **A1**: x1018–1028, la transición inferior cae 2–6 px más arriba en el original. En x1022 la 992 tiene un salto +49,09 frente a +21,64. Construir un solo borde menos duro; reemplazar el antiguo, sin volver a añadir luz sobre el lomo.
- **A2**: en y302 el original sube en x1103,5 (+21,90) y cae en x1106,5 (−17,88). En 992 no hay par fiable. No trasladar un borde que no se detecta: reconstruir la estrecha franja visible entre cuero y hueco, sin extrapolar la oclusión.
- **A4**: y337–346, la subida está 4–8 px a la derecha. Levantar una curva continua y rematarla por columna; no repetir la terminación horizontal que dejaba escalón.
- **C4**: y185–199, el giro interior pide 2–4 px hacia el cuero. Empalmar antes de la unión y mantener fijo el contorno externo alto y bajo.
- **D3**: y287–291, caída 3–5 px a la derecha a las dos escalas. En y285 compiten dos señales: no interpolar a través de esa fila. Considerar solo el tramo inferior continuo sin invadir D5.
- **D1/D5**: no listos. D1 salta entre señales de signo/dirección incompatibles; D5 no tiene caída homologable en 992 a ambas escalas. Proteger sombra del Aquiles y volver a separar planos.

Estos cinco objetivos preparan correcciones nuevas; los cinco aportes aislados de pruebas previas no se cuentan como cambios nuevos para alcanzar el mínimo. No se generó prueba 1037. Reproducir desde scripts/: `python anclas_reconstruccion_pos1036.py ORIGINAL RETENIDA SALIDA.csv`. 992 retenida, 29/100.

## 20 dic., 12:00 Madrid · Plan 1037: reconstrucción por caras

[Original y 992, cinco recortes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/pares_material_pos1036.jpg) · [Pares tonales](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/pares_material_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/pares_material_pos1036.py). Son señales de valor, no anchuras. Dos escalas y medianas de tres líneas. Para los cinco primeros diagnósticos, véase la sección anterior. Diez intervenciones nuevas acotadas para **una sola salida**; aún no ejecutadas.

- A1 (corrección): sustituir transición inferior dura por una sola rampa anclada; proteger el lomo.
- A2 (corrección): reconstruir subida y bajada de la tira visible, sin trasladar la oclusión.
- A3 (corrección): reconstruir el giro cuero–piel como par, no arrastrar piel. En y346 el original cae en x1064,5 y sube en x1068,5; 992 no conserva la subida a las dos escalas.
- A4 (corrección): reconstruir el perfil y cerrar por columna, sin apagado horizontal.
- A5 (corrección): seguir el hombro claro oblicuo de y365–375 (x1141,5→1125,5 a σ 1,4). Atenuar gradualmente la caída hacia y373, donde pierde fuerza. No trazar una línea fija.
- B1: no rehacer la tangente; guardar el aporte de 1035 por separado.
- B2: no mover la rampa; guardar el valle de 1036 por separado.
- B3 (corrección): amortiguar el falso borde de apoyo interior, desde la cara de cuero. En x1158 la 992 cae −12,69 en y338,5, con caída homóloga no demostrada allí; el próximo mínimo del original toca el límite y352,5. No desplazar la suela ni rellenar el hueco.
- B4 (corrección): modelar el hombro y su caída cercana juntos (x1209, y347,5→353,5 a σ 1,4); no arrastrar la subida distal de la suela.
- C1: no aclarar toda la cara; aporte 1032 por separado.
- C2: cordón protegido; aporte tonal 1036 por separado.
- C3: fuera; el relieve sigue siendo ambiguo junto al tramo vecino.
- C4 (corrección): recuperar giro interior alto y empalmar antes de la unión; contorno exterior fijo.
- D1 (corrección): reconstruir solo la caída interna x1268,5→1271,5 en y243–253, con menor confianza en y249; la subida salta 7 px entre filas, no usarla para mover perfil.
- D2: protegido; señales de borde contradictorias.
- D3 (corrección): recuperar curva inferior solo y287–291, sin los picos competidores de y285.
- D4: contacto y fondo protegidos; aporte 1035 por separado.
- D5: protegido donde falta caída homóloga, sin aclarado ni traslado de sombra.

Antes de dibujar: anclas medidas, máscaras disjuntas, cordón y sombras protegidos; si una de las diez intervenciones no tiene soporte tras delimitarla, volver a planificar, no completar con relleno. No se cuenta ningún aporte antiguo para el mínimo. Reproducir: `python pares_material_pos1036.py ORIGINAL RETENIDA BASE_DE_SALIDA`. 992 retenida, 29/100.
