# C2a · pasar del disco a la cara del canto

En el original hay un canto vertical reconocible: el plano alto termina en un borde claro quebrado y el canto se oscurece hacia la cuerda. En el estudio sepia ambos se funden. Ensayo de valores (no de silueta): recuperar la transición manteniendo el disco, la cuerda y el cuerpo fijos. En la primera vuelta la máscara empezaba demasiado arriba y añadía un segundo borde. Se corrigió siguiendo el canto existente y se protegió la cuerda con su máscara.

[Comparativa original/antes/A/B](../imagenes/CUENCO_CANTO_C2A_COMPARATIVA.jpg). A, más marcada, cambia 3.650 píxeles (x559–722/y208–264); B, más suave, 3.556 (x559–722/y209–264). Ambas conservan alfa y el resto de la escena. El canto se distingue mejor y no oscurece la cuerda. Falta aún la lectura del espesor: el disco original es menos regular, y su parte delantera no tiene un brillo continuo. **C2a se conserva en 2/4; no incorporar todavía.** No se puntuó el perfil del disco porque no se modificó.

[Script](../scripts/prueba_canto_c2a.py). Base sepia `3c08de5f1df80d54031f039529b3152bcd3b2790`; ejecutar con `python prueba_canto_c2a.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`. El original solo se usa en la hoja de comparación.
