# Manta: pliegues alrededor del cuenco · ficha previa

**Objetivo:** comprobar si las crestas y sus valles organizan el volumen del paño alrededor del cuenco, sin redibujar el resto. Prueba de aprendizaje; no sustituye la ilustración del libro.

## Qué traer de la skill antes de dibujar

| Orden | Fuente interna | Qué aplicar y dónde | Control |
|---|---|---|---|
| 1 | PLAN_TECNICAS.md y ANALISIS_PREVIO_CUENCO.md | Leer primero la escena completa, luego los recortes al mismo ancho. Fijar anclajes en el borde del cuenco y la manta. | No retocar silueta ni posición en este ensayo. |
| 2 | TECNICAS_PICTORICAS.md, masas de valor y veladura | Una cresta clara y la media tinta contigua, con un valle más oscuro a un lado. Ensanchar las transiciones hacia la base, no dibujar líneas. | Debe leerse también en la escena entera; no bastan un mapa o un zoom. |
| 3 | Ensayo de la punta superior: 41b87c9 | Conservar el tratamiento previo de esa punta, sin clonarlo en todos los pliegues. | En su zona no puede cambiar un píxel entre el antes y el después. |

## Mapa observado en el original

- **Delante del cuenco:** un lomo oblicuo se abre al acercarse al borde inferior. A su derecha aparece una hondonada larga; el claro se disuelve en el plano bajo, no se cierra con un borde.
- **Izquierda, dentro del arco del cordel:** dos lomos más bajos, oblicuos y escalonados; no son paralelos perfectos. El cordel pasa por delante y oculta parte del relieve.
- **Detrás, hacia la derecha del cuello del cuenco:** un lomo más ancho y más suave, con un claro corto y una caída larga hacia la sombra. No compite con el relieve delantero.
- Se prueban las **masas de luz y sombra** como una sola variable; quedan fijos el grano, el perfil, la punta anterior y el resto de objetos. La zona de trama bajo la suela queda fuera. No se calcan píxeles de la referencia.

## Qué se comprobó después

El primer ensayo marcaba las crestas con franjas demasiado estrechas y brillantes. Se ensancharon las caras y se bajaron los máximos; el lomo delantero y el valle a su derecha se leen mejor sin subrayarlos. Los pliegues cercanos al cordel aún salen más lisos y regulares que en el original; no se da por terminada ni se incorpora al montaje base. En el resultado hay 51.975 píxeles distintos, confinados al paño en la zona de trabajo; el recorte de la punta anterior y el canal alfa se comprobaron idénticos.

**Regla portable:** cuando hay un grupo de pliegues, asignar primero un lomo dominante, los secundarios y sus valles. Dibujar caras de anchura, contraste y caída diferentes. Si la cresta brilla como una raya, ampliar el plano de media tinta y reducir el blanco: no compensar con más trama. Comprobar el resultado reducido sin guías y junto a la referencia.

## Segunda pasada · profundidad de los valles

**Antes de pintar:** usar la receta de masas/veladura de `TECNICAS_PICTORICAS.md`, no la de textura. En el original el valle que nace delante del cuenco es más oscuro que el plano de tela a su derecha; el de dentro del cordel es más corto y menos profundo. En la primera prueba el lado oscuro se apaga demasiado pronto y el claro domina. Mantener el dibujo de las crestas y su luz; probar únicamente la intensidad de la parte profunda de las sombras. Comparar a igual ancho y en el conjunto. Si se parecen a cortes negros, bajar el fondo del valle sin mover su caída.

**Resultado:** con un refuerzo de 1,8 en el centro del valle, sin ampliar su anchura nominal, se distinguen mejor el lomo bajo el cuenco y la caída a su derecha. La prueba conserva la textura existente y no añade luces. Comparación con la capa de la primera pasada: base anterior idéntica; 31.228 píxeles visibles se oscurecen en la composición, con delta absoluto medio RGB en el percentil 95 de 18/255. La punta y la transparencia permanecen intactas. En el recorte aún falta que las sombras tengan las ondulaciones y quiebros que tiene el tejido original; no se promueve al montaje base. Para comparar, leer el fondo y el borde del valle por separado: refuerza el fondo primero y conserva una salida gradual hacia la media tinta.
