---
name: runtime-discovery
description: "Detectar capacidades reales del entorno, seleccionar modo de ejecución y aplicar límites de presupuesto antes de iniciar o reanudar pipelines editoriales portables."
---
# Runtime Discovery v0.1.0
Subskill transversal y obligatoria antes de ejecutar o reanudar cualquier pipeline de producción. No es una aplicación ni un servicio. Su salida es un perfil de capacidades y política de ejecución para el coordinador editorial.
## Entradas
Petición del director, herramientas realmente expuestas, restricciones conocidas, autorización vigente y estado del proyecto. Leer ../../runtime/PROFILE.yaml, ../../runtime/POLICY.md y ../../runtime/ADAPTERS.md. Resolver rutas desde la raíz book-production-engine.
## Procedimiento
1. Identificar entorno si hay evidencia; de lo contrario unknown. No deducir herramientas o presupuesto a partir del nombre del modelo, proveedor o plan.
2. Clasificar capacidades yes/no/unknown con evidencia (herramienta expuesta, metadato fiable, declaración del usuario o prueba inocua de lectura). No probar delegación mediante una llamada de pago ni solicitar credenciales.
3. Aplicar política conservadora de presupuesto. Unknown no equivale a permiso. Por defecto usar chat y cero delegaciones pagadas o subagentes externos; no afirmar que el chat es gratuito. Mantener autorización explícita por alcance y entorno.
4. Seleccionar modo por tarea, no por proveedor: shared_chat, isolated_chat, native_subagents, external_tasks o hybrid. Confirmar aislamiento y capacidad de instrucciones independientes antes de declararlos. Un cambio de rol en chat no modifica el system prompt del producto.
5. Cargar solo skills y referencias necesarias. Entregar perfil de ejecución al router, indicando modo, capacidades, evidencias, restricciones, fallback y bloqueos. Registrar modo y ejecutor real en handoffs. Si falta una capacidad esencial, proponer alternativa viable o escalar al director.
6. Reconciliar al reanudar, cambiar de entorno, detectar un fallo de herramientas o cambiar autorización. No repetir preguntas ya resueltas ni consultar al director por decisiones rutinarias.
## Aceptación
Se conocen las capacidades necesarias para el encargo o se documenta su incertidumbre; ningún gasto no autorizado; revisiones y gates intactos; no se inventan instancias, cuotas, ejecución en segundo plano ni persistencia. El pipeline editorial conserva su contrato en cualquier proveedor. Tests: ../../tests/RUNTIME_DISCOVERY.md.
