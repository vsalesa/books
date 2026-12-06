# Manta: las puntas no brillan y el grano se teje sobre el relieve

**Observación previa.** En el recorte original bajo la cuerda, los relieves del hilo son pequeños óvalos y cruces rugosos, visibles en varios grupos; hay marcas finas dentro de los hilos. En el ensayo anterior las marcas se funden en un gris blando y parecen una trama impresa sobre el paño. Los extremos del pliegue tienen una transición de luz discreta: un claro corto y una caída, no un brillo aislado.

1. De [plan de técnicas](PLAN_TECNICAS.md) y [valores de la manta](PLAN_MANTA_VALORES_Y_TRAMA.md), traer separación de amplitud tonal y detalle de alta frecuencia. Reducir la diferencia local de luz en la punta alta y en los extremos del lomo bajo la cuerda, dejando idénticos el perfil y la transparencia.
2. De [trama bajo la suela](PLAN_TRAMA_SUELA.md), traer deformación de las dos familias con el pliegue. Sustituir en la lazada la marca difusa por cruces con trazo corto, cuerpo, poros y fibras dibujadas a una segunda escala. No aplicar el mismo patrón fuera de la zona probada.
3. Verificar A y B por separado: primero la luz en el conjunto, luego el grano en recorte igualado, sin guías. Cuerda, flecos, cuenco, gravilla y suela fijos. Ninguna referencia se usa como textura.

**Resultado:** A deja más suaves las transiciones en cuatro zonas (35.899 píxeles visibles, P95 de 6/255); no cambia la silueta. En B se descartó una primera trama demasiado redonda y uniforme; se alargaron los lomos de un grupo de hebras y se reforzó el grano fino direccional. 40.898 píxeles visibles cambian frente a A, P95 de 19/255. La medida del detalle fino en el recorte de la lazada sube de 8,4 a 9,7 (RMS de la diferencia local en escala de 8 bits). Eso confirma una intervención de trama visible, no su fidelidad: la referencia todavía tiene fibras más definidas y grupos que giran con mayor claridad. El montaje y la ilustración permanecen intactos.

Regenerar desde la base `30e1717b7d28f7c264270852b6bb8d246e3332ad` y la capa `MANTA_VALORES_Y_TRAMA_CAPA.png` de `a73bfb5efe1b3d5555a2c3b626e36280022ff3b8`: `python estudio_manta_puntas_grano.py base.ora --prior manta-previa.png --reference original.png --out prueba`.
