# Política de ejecución y presupuesto
## Descubrimiento
Perfil local a sesión y encargo; no confundir documentación pública con disponibilidad real. Evidencia por capacidad y fecha cuando conocida. Unknown no habilita ejecución. No sondear datos privados de cuenta, lanzar tareas de pago para comprobar disponibilidad ni publicar credenciales o telemetría privada. Si no hay lectura de archivos, pedir solo artefactos imprescindibles. Sin escritura Git, devolver parche o archivo y declarar que no se ha guardado.
## Modos
- shared_chat: default, roles sucesivos, historial compartido, revisión interna.
- isolated_chat: conversaciones realmente separadas creadas por el usuario, con transferencia de contexto verificable; no simular su creación.
- native_subagents: herramienta real, aislamiento e instrucciones confirmados y uso autorizado.
- external_tasks: herramienta real y autorización explícita de alcance y gasto o incertidumbre aceptada.
- hybrid: selección por tarea de modos autorizados y registro individual.
Elegir el modo de menor consumo que satisfaga la calidad requerida. No relajar revisiones, derechos o gates por presupuesto.
## Presupuesto
Por defecto cero delegaciones a Work/Codex/API de pago y no usar subagentes sin autorización; el chat puede consumir límites propios. No inventar créditos restantes, precios ni costes. Si el director declara un techo, registrar unidad, alcance, conteo de delegaciones y fuente. Comparar solo unidades equivalentes. Sin telemetría no garantizar coste monetario; limitar conteo y alcance. Agrupar tareas, reutilizar artefactos validados, reducir contexto irrelevante. Escalar solo si falta capacidad esencial o si el valor de independencia supera el coste; presentar alternativa gratuita o de menor consumo cuando exista. Si se agota autorización, continuar en chat cuando sea viable, o bloquear la tarea afectada. Nunca lanzar servicios de pago sin permiso.
## Reanudación y portabilidad
Reconocer estado real y versiones; no transferir secretos. Handoffs con executor_id, modo y referencias, sin afirmar aislamiento inexistente. No exigir RAG, SDK, servidor, scripts ni API. Un script opcional futuro solo puede validar perfil/rutas; no descubrir mágicamente herramientas del host.
