# Bodegón de escritorio: prueba de transferencia

[Guía en español](../../es/ejemplos/README.md#escritorio-materiales-distintos-bajo-una-sola-luz) · [English guide](../../en/ejemplos/README.md#desk-different-materials-under-one-light)

![Libro de cuero, vela apagada y tintero de cerámica](BODEGON_ESCRITORIO.jpg)

Composición original hecha con un script que pinta formas, sombras, capas y marcas sobre un lienzo vacío. No usa el generador ni importa píxeles de las referencias. No es una prueba ciega ni una aprobación de calidad. No incluye objetos del bodegón de frutas.

## Referencias visuales y ficha de observación

Se buscaron y miraron las imágenes antes de dibujar. Se usaron para entender decisiones, no como una escena que reproducir. El punto de vista y el foco de luz alto a la derecha son propios.

| Región | Qué se observa y dónde | Qué se dibuja y qué se comprueba |
|---|---|---|
| Candelero | [Latón, The Met](https://www.metmuseum.org/art/collection/search/1293): fuste con cambios de diámetro, bandeja elíptica intermedia y pie ensanchado; brillo corto y luz menos regular sobre la base. | Fuste, bandeja y pie como volúmenes separados. Se orientan los brillos en el lado derecho sin lavar la pátina. La base no debe verse como madera ni apoyarse solo en una línea. |
| Cera y pabilo | [Vanitas, NGA](https://www.nga.gov/artworks/164870-vanitas-still-life): usar la vela apagada como referencia de escala, no como fuente de luz. Perfil y goterones inventados para esta composición. | Receso en la boca, mecha más oscura y goterones con cara y sombra. Sin halo. Que la vela no parezca papel enrollado. |
| Tintero | [Loza azul, The Met](https://www.metmuseum.org/art/collection/search/4424): cara superior, orificio central, pozos secundarios, pie bajo y pigmento bajo el vidriado. | Se inventan un facetado y motivos simples distintos, incluyendo labios con luz parcial y pozos oscuros. Que las caras se distingan en gris y que los pies toquen la mesa. |
| Libro | [Estudio y volúmenes impresos, NGA](https://www.nga.gov/research/publications/online-editions/dutch-paintings-seventeenth-century-vanitas-still-life-c-1650): el canto de las páginas es más claro que la encuadernación; el desgaste se concentra en bordes y lomo. | Tapas, bloque y lomo separados. El rayado sigue dos aristas en perspectiva. La sombra toca el bloque inferior, aun sin color. |
| Paño, mesa y pared | [Pliegues de paño, The Met](https://www.metmuseum.org/art/collection/search/437989): ver cambios de inclinación y pérdida de luz en valles. La geometría concreta del soporte y el telón se infiere para esta escena. | Tres valores primero; después trama leve en el paño y veta horizontal irregular en la mesa. Pared más apagada. El paño oculta el canto de madera donde cae. |

## Resultado y límites

- Se comparó el bloqueo con el render de apoyo y materiales. La revisión cerró el hueco oscuro que hacía flotar el libro, añadió apoyo físico y sombra de contacto al tintero y redujo el moteado del latón mientras marcó reflejos de borde.
- **Lo que sí transfiere:** el libro, el candelero y el tintero mantienen sus volúmenes en escala de grises; hay lecturas separadas de cuero, cera, metal y esmalte. La grana de la mesa no se reutiliza para el metal.
- **Lo que no doy por superado:** el tintero conserva aristas demasiado regulares; en el candelero algunas transiciones todavía son demasiado suaves para latón. Los pliegues se leen de lejos, pero la trama del paño es escasa. No implica que otro agente llegue al mismo nivel por seguir la skill.
- [Control visual: bloqueo, valores y recortes de materiales](BODEGON_ESCRITORIO_COTEJO.jpg). El ejemplo y su evidencia viven aquí, separados del núcleo de la skill.

Reproducción de la revisión actual (Python con Pillow, NumPy y SciPy): `python pintar_escritorio.py BODEGON_ESCRITORIO.jpg valores.jpg --pluma`. Las observaciones de la sección anterior describen el render de partida.

[Auditoría ponderada, calibración y correcciones prioritarias](AUDITORIA_RUBRICA.md).

[Revisión actual: cambios, comprobaciones y comparativo](REVISION_RUBRICA.md).
