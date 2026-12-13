# Revisión del canto frontal de la suela

## Espesor y fibras 491–493

**13 dic., tanda 14:00 Madrid.** [Original encima al 50 %, control y pie entero](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_ESPESOR_FIBRAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_suela_espesor_fibras.py). Ejecutar `python ruta/al/estudio_suela_espesor_fibras.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` desde el directorio preparado con `pie-correas` en `4f57b0b1adb2705c058fe21d83fca9f68dc51c63`.

El RAG recuperó dos ensayos anteriores, donde el mismo brillo recorría todo el canto. El recorte del control 452 confirma dos bandas de espesor regular y una costura blanca dominante. En el original se alternan zonas comprimidas, muescas y fibras largas; la línea clara se pierde en varios tramos. Esta tanda solo toca la cara bajo el pespunte. No incorpora píxeles de la referencia.

- [x] **Zonas no intervenidas:** cero píxeles cambiados fuera de la máscara. Costura, dedos, correas y perfil exterior conservados.
- [ ] **491, planos de distinto espesor:** separa valores localmente, pero mantiene una banda paralela al pespunte a escala del pie. L5c (0,59 nominal).
- [ ] **492, desgaste intermitente:** se insinúan variaciones en el recorte, sin cambiar la geometría aparente del canto. M4a (0,50 nominal).
- [ ] **493, fibras agrupadas:** aparecen algunos filamentos en el recorte, pero el ribete blanco se impone al reducir. M1c (0,80 nominal).
- [ ] **Siguiente:** probar primero dos interrupciones bien ancladas en el brillo de la costura, alternando raíz y punto visible. Mantener el número de puntadas y no añadir más fibras hasta que el relieve se lea a tamaño del pie.

Pesos efectivos sin determinar. Conservar 452; notas, máster y correas sin cambios.
