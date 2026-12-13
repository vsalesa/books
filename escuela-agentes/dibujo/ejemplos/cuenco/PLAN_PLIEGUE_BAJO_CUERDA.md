# Pliegue bajo la cuerda · forma antes del tejido

**Antes de dibujar.** En el tramo izquierdo del original la cuerda cruza por delante de un lomo del paño. Dentro de la lazada se distingue un hombro que sube al codo, después el claro se ensancha y gira hacia el cuenco; la cara que se aleja cae a un valle oblicuo. La cresta no copia el arco de la cuerda, ni tiene el mismo ancho de extremo a extremo. En nuestra versión (véase la [pasada central](PLAN_PLIEGUES_CENTRO.md)) se perciben manchas de luz aisladas; falta una dirección continua que las explique.

**Qué traer del [plan de técnicas](../../skills/copiar-por-observacion/PLAN_TECNICAS.md):** primero fijar el eje y el giro interno; después, el claro ancho y la caída asimétrica de valor ([veladura y bordes](../../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md)). No redibujar el hilo ni la forma externa de la manta. Usar un control de valores sobre una misma forma para comprobar que el claro no parezca una línea. Trama existente, flecos, cuenco, pie y gravilla quedan congelados. Comparar a igual ancho, no estirar, original a la izquierda; ninguna fuente entra en la capa dibujada.

**Resultado:** el primer lomo empezaba dentro de la lazada y parecía aislado. En la segunda vuelta se trazó su continuación al otro lado de la cuerda, estrechando el hombro en el giro y ensanchando la caída. Con la cuerda inmóvil, la sombra ya ayuda a leer que cruza por delante, pero el relieve del original es más abrupto y su anchura más variable. No se integra. Visualmente cambian 36.234 píxeles en x117–426/y276–489, P95 de 34/255. Alfa idéntico: solo se recompone la capa de manta.

**Regla de trabajo:** si un objeto tapa un pliegue, reconstruir primero el eje en ambos lados del cruce. Una luz junto a la cuerda no basta: comprobar que la cresta reaparece del otro lado en una dirección y con un ancho coherentes.
  
Regenerar con la base del montaje fijada en `30e1717b7d28f7c264270852b6bb8d246e3332ad` y la capa `MANTA_PLIEGUES_CENTRO_CAPA.png` de `10019f1ddeffc6dcff62c0f2eb09dff6bd9cb261`: `python pruebas/manta/estudio_pliegue_bajo_cuerda.py base.ora --prior manta-previa.png --reference original.png --out prueba`.
