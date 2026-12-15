# Control de cobertura visual

[English version](../../../en/skills/copiar-por-observacion/CONTROL_COBERTURA.md)

1. **Antes de editar:** recorrer la escena completa, inventariar zonas visibles y separar cada material en sus regiones con comportamiento distinto: en un paño, cada cara del pliegue importante, zona comprimida y borde; en madera, cuerpo, reborde y cuello si son visibles. Incluir objetos secundarios, apoyos y fondo; no usar «manta» como única fila si tiene cara alta, valle y franja baja.
2. **Después de cada ensayo:** comparar original y versión vigente en la escena entera y a igual ancho por zona. Para cada región escribir recorte, material/dirección, iluminación/contacto, evidencia, veredicto y la siguiente acción. Comunicar las zonas sin resolver aunque nadie las haya mencionado. Si una zona no requiere cambios, marcarla `preservar` con motivo; si no toca en esta vuelta, `fuera_de_alcance` con motivo, no «resuelta».
3. **Puerta automática.** Valida los campos de [la ficha de trabajo](#validar-la-ficha): zonas visibles y conjunto en `whole_view`. Si falta alguno, no cierres la revisión. El agente, no el usuario ni el script, inspecciona el original.

4. Si el mismo patrón tapa materiales distintos, volver a sus rasgos observables: lana = dos familias entrecruzadas que cambian de dirección; madera = vetas orientadas que siguen la curva. No dar por resuelto un material por haberlo probado en una sola zona.


## Validar la ficha

**Archivos de trabajo:** copia [COBERTURA_PLANTILLA.json](../../../common/herramientas/observacion/COBERTURA_PLANTILLA.json), completa todas las zonas y `whole_view`, y ejecuta `python verificar_cobertura.py ruta/revision.json` desde el directorio del [validador compartido](../../../common/herramientas/observacion/verificar_cobertura.py). El código cero indica que todas las zonas están documentadas, no que todos los defectos se hayan resuelto. Si no tienes Python, verifica los mismos campos a mano y no declares una comprobación automática.

## Comprobación para un ensayo autónomo


Usa la [revisión por rasgos y relaciones](REVISION_AUTONOMA.md). Añade inspection_before_feedback al objeto raíz con referencia a la revisión inicial guardada. En cada fila aplicable añade checks, objeto indexado por rasgo. Cada entrada lleva detection, reference, criterion, before_after, output_check, origin (autonomo / usuario / fuente_externa) y decision (corregido / preservado / pendiente / pendiente_critico). El veredicto fuera_de_alcance mantiene su justificación habitual; no se cuenta como aprobado.

Ejecuta `python verificar_cobertura.py revision.json --autonomo` para el cierre documental de un ensayo sin ayuda. Debe señalar datos ausentes, detecciones asistidas y pendientes. El modo sin la opción conserva las revisiones ordinarias. Si una referencia externa se usa para contrastar por iniciativa propia un fallo ya detectado, sigue siendo autónoma la **detección**; si la fuente señala por primera vez el defecto, indica fuente_externa. No marques un rasgo como detectado antes del feedback si no quedó registrado. La herramienta comprueba campos y declaraciones, no su verdad, la granularidad real ni la calidad de la imagen.


## Lista de cada revisión

Antes de editar, genera una lista específica con una casilla por parte, relación o efecto comprobable; inicializa su estado. Después de cada intento actualiza el estado, la prueba y el enlace. Cada fila debe identificar **objeto/subparte · criterio · estado · evidencia · siguiente acción**. Se marca la casilla solo cuando el criterio aplicable pasa y la evidencia se puede inspeccionar. Las decisiones provisionales, pendientes, bloqueadas o fuera del alcance de la tanda no cierran el total. La parte explícitamente no aplicable se documenta con motivo antes de evaluar y no suma una aprobación. El total solo está completo cuando pasan todas las filas aplicables y la comprobación conjunta a tamaño de salida. Si cambia un ajuste del que dependía una casilla verificada, vuelve a abrirla.

- [ ] **[Subparte]** · [Criterio] · **Pendiente** · [Evidencia] · [Siguiente acción].

## Ficha de cierre por cambio

Cada casilla de la revisión apunta a su [prueba de calidad multinivel por cambio](BUCLE_REVISION_VISUAL.md#prueba-de-calidad-multinivel-por-cambio). Reutiliza el registro de la zona; no crees otro fichero por acción. La evidencia puede compartirse entre varias acciones si cada una indica qué panel o región inspeccionar.

```text
[ ] ID · acción · región y vecindad · versión A → B · fuente/recorte
    Criterio y peso · qué se preserva · comprobaciones dependientes
    1 Rasgo: condición/tolerancia · evidencia B · resultado · estado
    2 Unión: condición/tolerancia · evidencia B · resultado · estado
    3 Elemento: condición/tolerancia · evidencia B · resultado · estado
    4 Salida: condición/tolerancia · evidencia B · resultado · estado
    Desviación → causa probable → corrección → niveles y vecinos a reabrir
    Nuevo cotejo · decisión: verificado / pendiente / bloqueado / descartado
```

**Ejemplo de cierre rechazado:** un pliegue tiene cresta y valle al 100 % (1 pasa), pero su sombra termina de golpe al cruzar el recorte (2 falla). El paño aún parece pegado al soporte a tamaño del objeto (3 falla), aunque no tape el motivo principal (4 pasa provisionalmente). Conserva A, abre la vista hasta el soporte, corrige el contacto y la continuidad del color y la trama. Vuelve a verificar 1–4 sobre el mismo B corregido. Un 2/4 de comprobaciones no habilita una casilla de aprobación.

### Bitácora de ejecución y medición frente al plan

Cada acción del plan tiene un ID estable. Cada candidato registra una fila por acción, incluso si queda pendiente o se decide preservar. No cambies la meta a posteriori para aprobar un resultado débil; si cambia el alcance, registra la revisión del plan y el motivo, sin borrar el resultado previo. Enlaza la fila a los cuatro niveles de su ficha, con observación o valor inicial, meta y resultado medido en la misma escala. Si aún no se midió, indica «no medido» y qué prueba falta. No inventes un porcentaje para rellenar el campo.

| ID del plan y versión | Qué se planteó y criterio de éxito | Qué se hizo realmente | Evidencia y medida: antes → meta → resultado (por nivel) | Estado | Pendiente y próxima acción |
|---|---|---|---|---|---|
| [ID] · [A → B] | [Objetivo y tolerancia previos] | [Cambios reales o ninguno] | [1–4: fuente, escala, valor o juicio y desviación] | [Abierta / en prueba / verificada / descartada] | [Qué falta, qué repetir y en qué orden] |

Cierra la iteración con el resumen **hecho / pendiente / siguiente comprobación**, sin confundir «ensayo realizado» con «objetivo alcanzado». Vuelve siempre al ID del plan para saber qué queda. Si el director pide el avance aquí, muestra este resumen con la evidencia pertinente y no solo el tablero.

## Arrastre de pendientes

Distingue dos listas: **registro maestro de toda la escena**, con IDs estables, y **foco de esta revisión**, un subconjunto. Antes de empezar, compara el registro actual con el anterior. Toda zona pendiente sigue **[ ]**, incluso fuera del foco; conserva evidencia anterior, motivo y siguiente acción. No vuelvas a puntuar lo que no se observó. Solo cambia el estado de una zona intervenida, de una dependencia invalidada por el cambio o de una comprobación independiente con nueva evidencia. Un “fuera de foco” no se convierte en “no aplicable”; este último solo se admite por alcance explícito y con motivo documentado. Antes de cerrar, comprueba que no desapareció ningún ID pendiente y que una parte aprobada no se tomó por aprobación del objeto entero.
