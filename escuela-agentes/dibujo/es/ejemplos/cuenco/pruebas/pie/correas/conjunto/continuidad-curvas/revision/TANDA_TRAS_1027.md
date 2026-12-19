# Tras 1027 · Diez correcciones previstas

Sin ejecución todavía. Usar la 992, diez correcciones juntas, sin hilos. Verificar zonas sin cambios, empalmes al 50 % y el pie completo antes de adoptar. Los picos tonales no miden anchura.

[Mapa A–D](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [1027](REVISION_1027.md) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cuatro_zonas_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_cuatro_zonas_pos1027.py)

- **A1:** (corrección) Reconstruir la salida larga x1016–1034 y fundir a x1040; en x1028 la caída y la salida de 992 llegan 10 y 6 px más abajo. Incluir la caída anterior y quitar el borde duro, no repetir el parche corto x1040–1051.
- **A2:** (corrección) Recuperar el canto de A en y289–304; mantener borde de B y dejar fuera y286.
- **A3:** Fuera: el retorno de 1027 mejoró localmente; no hay otro ajuste demostrado.
- **A4:** Fuera: mantener el empalme inferior previamente medido; el superior no tiene anclaje inequívoco.
- **A5:** (corrección) Restituir la salida suave del contacto hacia la cara de suela en x1117–1123, sin mover el pie de A.
- **B1:** (corrección) Recuperar cara, valle y salida en x1116–1146; anclar el valle en x1146 y no cerrar en x1130.
- **B2:** (corrección) Recuperar la entrada a B en x1192–1204 sin desplazar su curva: en x1196 la caída nace en y305,5 en ambos, pero es −24,85 frente a −6,64. No repetir el valle final de x1207–1213.
- **B3:** Fuera: a partir de x1151 el valle inferior se divide; no cruzar el límite de B1.
- **B4:** (corrección) Integrar el doble borde en x1199–1202 en una sola salida hacia la suela; anclar en x1190.
- **C1:** Fuera: la mejora local de 1027 no justifica volver a ejecutar el mismo ajuste.
- **C2:** (corrección) Recuperar el valle previo al borde entre x1194 y x1206. En x1194 la salida ya cae en y228,5, pero falta la bajada anterior de y224,5. Mantener el anclaje y no repetir el extremo x1216–1222.
- **C3:** Fuera: no repetir el resalte de 1027 ni tocar el nudo por ahora.
- **C4:** (corrección) Recuperar el giro interior entre y203 e y221, sin mover la silueta.
- **D1:** Fuera: el encuentro alto todavía no tiene anclaje; no repetir la traslación.
- **D2:** Fuera: el borde superior ya coincide y el inferior se confunde con D4.
- **D3:** Fuera: conservar el hombro interior; no mezclar con D4.
- **D4:** (corrección) Recuperar una transición única en x1254–1270, sin otra suela; no invadir D2/D3.
- **D5:** (corrección) Compensar solo la depresión difusa respecto a la piel superior: mediana del centro 205,28/190,91 y control superior 193,74/188,91. Proteger x1264–1272: la mediana coincide aproximadamente, pero su sombra y su luz verdaderas no. No repetir el aclarado de toda la zona.
