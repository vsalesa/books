# Flujo mínimo ejecutable

[English version](../../../en/skills/copiar-por-observacion/PORTABLE_WORKFLOW.md)

<a id="es"></a>


La [revisión autónoma](REVISION_AUTONOMA.md#protocolo-en-español) se ejecuta en cada encargo: inventario por relaciones, registro anterior a pistas y salida con evidencia. Carga un [paquete de contexto acotado](GESTION_CONTEXTO.md#paquete-de-trabajo) y conserva el [registro de toda la escena](CONTROL_COBERTURA.md#arrastre-de-pendientes) aunque trabajes una sola zona.

**0 · Verifica capacidades.** Abre una referencia, crea una prueba pequeña con el medio autorizado, expórtala y vuelve a verla. Consulta [Krita/GIMP](EDITORES_Y_PRESION.md) o [dibujo por script, ajustes y diagnóstico](HERRAMIENTAS_Y_CALIDAD.md). Poder generar no equivale a poder corregir una zona del mismo dibujo. Una plataforma de solo texto entrega un análisis, no una pintura. Da a otro agente toda la carpeta a un mismo commit: si su instalador solo descubre SKILL.md, elige en la instalación el árbol del idioma de trabajo. Si no puede seguir enlaces, pásale la carpeta completa. No se presupone ningún editor ni servicio de pago.

**1 · Abre las rutas aplicables antes del primer trazo.**

| Tarea o síntoma | Abre | Qué debe quedar antes de pintar |
|---|---|---|
| Cualquier escena | [Observación](subskills/observacion/SKILL.md), [plan de técnicas](PLAN_TECNICAS.md), [rúbrica](RUBRICA_CORRESPONDENCIA_VISUAL.md), [cobertura](CONTROL_COBERTURA.md) | Encuadre, cámara, luz, anclas e inventario de zonas, incluyendo fondo y apoyos. Una prueba por riesgo crítico. |
| Composición nueva o imagen insuficiente | [Autodescripción por objeto](subskills/observacion/AUTODESCRIPCION.md), [búsqueda y síntesis](REFERENCIAS_WEB.md) | Buscar referencias autorizadas, en conjunto para la forma y en macro para el material si hace falta. Asignar qué resuelve cada una. Si no hay acceso, usar las aportadas y declarar lo incierto. |
| Forma, solapes o geometría artificial | [Boceto y superposición](BOCETO_Y_SUPERPOSICION.md), [reglas por síntoma](REGLAS_TRANSFERIBLES.md) | Contorno relleno, 2+ anclas fijas, apoyo y orden de las piezas. Identificar dónde la irregularidad tiene causa y dónde la forma sí es regular. |
| Luz plana, sombras o gradientes | [Diagnóstico tonal](RUBRICA_CORRESPONDENCIA_VISUAL.md#luz-y-valores--22-puntos), [técnicas pictóricas](TECNICAS_PICTORICAS.md) | Mapa de masas y de contacto. Tres perfiles de la transición difícil: principio/fin, salto de valor, anchura, pendiente y cambio en los flancos. Separar contraste global, extensión, oscuridad y borde de la sombra. |
| Tela, mantel, tapete o ropa | [Método de tela](MATERIAL_TELA.md), [perfil de tela](RUBRICA_CORRESPONDENCIA_VISUAL.md#variante-de-material-para-tela) | Mapa de fuerzas y apoyos; cresta, valle y salida de cada pliegue dominante. Prueba con la trama apagada, aunque la tela sea secundaria. |
| Textura o material dudoso | [Identificar texturas](IDENTIFICAR_TEXTURAS.md) | Cara, giro y canto del original solo. Dos hipótesis que se puedan refutar; estructura y acabado por separado del nombre del material. |
| Fibra basta, cordaje o borde deshilachado | [Trama, haces y flecos](MATERIAL_TELA.md#fibra-basta-cordaje-y-bordes-deshilachados) | Dos hipótesis de material comparadas en cara, giro y canto; identificar la construcción antes de elegir textura. |
| Materiales, color y realismo | [Perfiles por familia](RUBRICA_CORRESPONDENCIA_VISUAL.md#perfiles-por-familia-qué-activar-y-qué-buscar), [realismo](RUBRICA_CORRESPONDENCIA_VISUAL.md#perfil-transversal-de-realismo), [microdetalle y entorno](BUCLE_REVISION_VISUAL.md#microdetalle-verificable-y-referencias-complementarias) | Color local y mezcla, temperatura, acabado, rebote de vecinos, rugosidad y desgaste. Distinguir mancha, relieve y reflejo. Un metal mate puede reflejar colores con bordes difusos. |
| Probar con otro agente | [Prueba de transferencia](PRUEBA_TRANSFERENCIA.md) | Commit, fuentes, herramientas y límites; sin historial ni activos de prácticas antiguas, salvo prueba declarada asistida. |

Antes de pintar, rellena [uso de la skill y análisis de carencias](PLAN_TECNICAS.md#uso-de-la-skill-y-análisis-de-carencias): regla extraída, descartada o pendiente, prueba y primera brecha que impide avanzar. Al final actualiza el estado con evidencia.

**2 · Pinta y corta los bucles que no aportan.**

1. Sigue el [bucle de revisión](BUCLE_REVISION_VISUAL.md). Una ficha por rasgo: **objeto/parte · fuente/recorte y anclas · fallo · causa observada o hipótesis · capa/ajuste · qué se mantiene fijo · ID y peso nominal/efectivo o pendiente · prueba en recorte y a tamaño final · decisión y siguiente acción**.
2. **Una zona completa por candidato.** Aplica la [reconstrucción integral por zona](BUCLE_REVISION_VISUAL.md#reconstrucción-integral-por-zona): del conjunto al detalle y de vuelta, ampliando el encuadre si se pierde una relación. Encaje, sombras y apoyos, gradientes, color, material y microdetalle se pueden trabajar en capas, pero se prueban juntos en la misma versión. Preserva lo que funciona; no difieras una señal crítica a otra ronda.
3. **Si vuelve a fallar el mismo criterio, cambia de mecanismo.** Cambiar solo el porcentaje de ruido o contraste no prueba otra causa. Guarda un control por zona. Ejemplo: en cuero liso, modela primero el canto y la unión; en cerámica, prueba la anchura y el borde del reflejo antes de aumentar la pátina.
4. Si las vistas son homólogas, compara lado a lado y con superposición diagnóstica al 50 %, anclada fuera de la zona corregida, sin deformar la fuente. En una escena nueva compara por rasgo con su fuente, no el encuadre entero. No traslades píxeles. Coteja recorte nativo, objeto entero, escala final y miniatura sin guías. Lo que solo luce en un zoom no aprueba un rasgo que debe verse en la lámina.

**3 · Registra y entrega.** Antes de cerrar cada casilla, ejecuta la [prueba de calidad multinivel por cambio](BUCLE_REVISION_VISUAL.md#prueba-de-calidad-multinivel-por-cambio) y registra [la ficha de cierre](CONTROL_COBERTURA.md#ficha-de-cierre-por-cambio). Genera y actualiza la [lista por revisión](CONTROL_COBERTURA.md#lista-de-cada-revisión); no se cierra el total mientras quede una comprobación aplicable abierta. Rellena [la plantilla](../../../common/herramientas/observacion/COBERTURA_PLANTILLA.json) y ejecuta [el validador de cobertura](../../../common/herramientas/observacion/verificar_cobertura.py) si tienes Python; sin él, comprueba los mismos campos a mano. Cobertura no equivale a calidad. Entrega la exportación reabierta, el editable o receta, la comparación y limitaciones. Registra aprendizajes como **síntoma → causa → acción → prueba → límites → evidencia**, y enlázalos desde la ruta que los necesita. Los casos y tableros no van en la skill. Guarda cada prueba bajo el ejemplo en pruebas/elemento/subparte/, añade una serie si crece y separa scripts/, imagenes/ y revision/. Mantén un nombre descriptivo para cada dibujo o script: los nombres no sustituyen la clasificación por carpetas. Una hipótesis no se convierte en regla transferida hasta funcionar en una escena nueva.

<a id="en"></a>
