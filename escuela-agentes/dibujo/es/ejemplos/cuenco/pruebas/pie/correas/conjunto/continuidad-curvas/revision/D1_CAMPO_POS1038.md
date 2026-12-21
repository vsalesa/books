# D1 · No basta con preservar los píxeles de la subida vieja

Preparé un campo numérico para bajar el valle y devolver el tono donde el original vuelve a subir. Deja x≥1274 intacto y no recorta RGB. Aun así, el empalme refuerza la subida vieja al medir a escala del conjunto.

En las filas no usadas para ajustar, a σ1,4 mejora el error del valle de 5,80 a 5,14, pero la subida vieja crece de 22,75 a 24,88 y empeora el retorno. El efecto se repite a σ1,65. **Descartado:** fijar esos píxeles no fija cómo se ve la pendiente vecina. Para retomar D1, reconstruir el valle y desplazar o reducir la subida vieja conjuntamente, antes de la silueta exterior. No intensificar este campo.

Sin dibujo ni cambio en 992. B4 y C3 siguen preparados; archivado 31/100.
