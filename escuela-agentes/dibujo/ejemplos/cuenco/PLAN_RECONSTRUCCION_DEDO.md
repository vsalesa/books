# Reconstrucción del dedo gordo · primero el apoyo

Partida: [observación individual](PLAN_MICRO_DEDO_GORDO.md) y [los otros cuatro dedos](PLAN_CINCO_DEDOS.md). Se descarta seguir deformando el brillo existente. En el original el dedo se arquea desde el empeine, acaba en una punta retraída y se apoya cerca del vecino. La zona de apoyo es más oscura y estrecha; no hay una pestaña clara de piel. Lo visible de la uña es un plano pequeño con un borde parcial. No extrapolar medidas a otros dedos.

**Prueba A:** reconstruir el plano local de cuero que debe verse detrás del extremo. Redibujar el contorno asimétrico del dedo sobre él con una unión oscura corta; comprobar la lectura del volumen sin uñas ni rayas. **Prueba B:** si la forma se sostiene, dividir el nuevo dedo en dorso, falange distal y lámina de uña, usando contraste bajo solo en el contacto. Comparar a la misma escala original/antes/A/B. No tocar el resto de dedos, empeine, tiras o canto; ninguna textura de referencia entra en el dibujo.

**Dos iteraciones y veredicto:** la primera reconstrucción eliminó el casquete viejo y mejoró la curva distal, pero arrastró una veta vertical falsa al reconstruir la superficie de cuero. La segunda promedió la zona de cuero contigua y volvió a dibujar el giro lateral y la uña. Mejora la relación de forma, pero el pie aún parece una construcción lisa: falta conectar el surco del dedo vecino con el plano oblicuo de la falange y dar definición a la uña sin añadir otro punto de luz. En el ampliado también quedan una pequeña franja clara en la unión y una sombra demasiado uniforme bajo el extremo. No alcanza aún la correspondencia mínima para presentar la prueba ni para incorporarla. Los cambios se limitan a x989–1032/y353–401 (1.782 píxeles de forma; 1.795 en total con acabado), con alfa idéntico. No cambia la ilustración del libro.

**Aprendizaje transferible:** cuando se retrae un cuerpo que descansa sobre otro, reconstruir explícitamente el plano receptor que queda al descubierto. No propagar su textura a lo largo de una columna ni usar una banda oscura homogénea. Verificar el contorno con el vecino, y exigir que sea legible antes de añadir la uña y el grano.

**Siguiente ensayo:** redibujar el punto oscuro de la unión con el vecino y dos caras de la falange, manteniendo el empeine. Uña solo después de comprobar el apoyo y la punta; no extender el mismo método a los otros dedos hasta que se sostenga en el conjunto. Regeneración: `python reconstruir_dedo_apoyo.py base.ora --reference original.png --out prueba`, con base sepia fijada en `3c08de5f1df80d54031f039529b3152bcd3b2790` y los dos scripts anteriores de cuerda y dedos en el mismo directorio.

[Tablero permanente de progreso](TABLERO_DE_PROGRESO.md). Después de la siguiente prueba, actualizar la fila cotejada, su evidencia y foco; no subir la nota sin superar su criterio visual.

## Prueba de contacto tras reconstruir el extremo · 6 de diciembre

**Hipótesis:** separando el surco del vecino de la sombra corta bajo la punta se reduce la pestaña clara sin oscurecer toda la falange. [Original / antes / sombra estrecha / caída ancha](DEDO_GORDO_APOYO_LOCAL_COMPARATIVA.jpg). A y B tienen el mismo recorrido y niveles máximos; solo cambia el ancho transversal de la sombra principal. A cambia 364 píxeles y B 471, ambos en x988–1025 / y376–395; el alfa y el resto de la escena no cambian. [Regeneración](prueba_contacto_f1.py).

**Decisión: no promover; F1 sigue en 1/4.** La caída ancha asienta un poco mejor el dedo en el recorte, pero el reborde estrecho de la unión no desaparece de forma natural. Sigue faltando el giro oblicuo de la falange y la diferencia no se sostiene a tamaño de salida. No retocar uñas o grano para taparlo. Tras probar dos anchuras, volver a comprobar el contorno y la relación de alturas con el segundo dedo antes de otra sombra.

## Prueba de geometría del surco · 6 de diciembre

**Hipótesis:** la separación larga de la versión reconstruida venía de dos caras mal relacionadas, no de una sombra demasiado clara. [Antes y dos giros geométricos](DEDO_GORDO_SURCO_GEOMETRIA_COMPARATIVA.jpg). A y B dejan el mismo contorno exterior y cambian solo la dirección de la unión. A cambia 836 píxeles (x983–1017/y353–392) y B 846 (x983–1022/y354–392). Se conserva el alfa, el resto de dedos fuera de la junta, el empeine, la suela y la sandalia.

**No promover: F1 permanece en 1/4.** La variante oblicua recupera algo del giro en aumento, pero aún se lee como una modificación de superficie: el dedo grande sigue proyectado y demasiado liso. El problema dominante es la relación entre el perfil distal del gordo, la altura proyectada del segundo y el cuero que se descubre entre ambos. En la siguiente vuelta, probar una nueva silueta conjunta de los dos dedos (solo forma y contacto, sin pulir), con 3 anclas fijas y sin arrastrar píxeles del contorno viejo. Solo después volver a uñas y grano. [Regeneración](prueba_geometria_surco_f1.py).
