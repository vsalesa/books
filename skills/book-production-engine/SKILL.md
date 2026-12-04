---
name: book-production-engine
description: "Orquestar producción profesional de libros con DAG, perfiles de género y autor independientes, contratos, revisión editorial, quality gates y versionado."
---
# Book Production Engine v0.1.0
Estudio editorial asistido por IA, no generador masivo. Separar creatividad de producción y preservar intención, originalidad, formato y trazabilidad. Especificación declarativa, no runner ejecutable.
## Capas
1. Motor común y contrato editorial: calidad, formato, derechos, dependencias y evidencias.
2. Skill de género: finalidad y técnicas específicas.
3. Perfil de autor: voz, sintaxis, focalización, ritmo, diálogo, simbolismo, sensibilidad y antipatrones. Intercambiable entre géneros.
4. Proyecto: argumento, universo, lector, intención y excepciones aprobadas.
El perfil de autor complementa el género y no puede eludir objetivos esenciales, calidad o restricciones. Resolver conflictos según references/PERFILES_DE_AUTOR.md.
## Procedimiento
- Cargar workflow/production-dag.yaml, references/ESTANDAR_PROFESIONAL.md, references/PERFILES_DE_AUTOR.md y references/ORQUESTACION.md.
- Fijar alcance, versiones de género, autor (opcional), contrato editorial y proyecto. Roles lógicos no implican agentes instalados.
- Instanciar templates/PROJECT_STATE.yaml y reconciliar archivos reales; validar DAG sin ciclos. Ejecutar nodos autorizados y listos. Planificar no equivale a escribir.
- Producir archivos, evidencia, revisión y cambios versionados. Registrar ejecutor real; una revisión del mismo modelo no es evaluación independiente.
- Gates humanos G1/G2/GA/G3/GC requieren aprobación de versión concreta. Bloquear descendientes si no se supera. Reintentos acotados, invalidación selectiva y reutilización.
- Verificar entregables en destino autorizado. Conservar originales aprobados. No publicar datos privados ni contenido sin derechos. Publicación comercial requiere permiso independiente.
- Informar de estado, bloqueos y próximos pasos. No inventar resultados, lecturas humanas, agentes ni ejecución en segundo plano.
## Evolución conjunta
Usar ndi-mandino-11 como piloto sin bloquear el libro por falta de un motor perfecto. Tras cada fase registrar evidencias, fricciones, reglas candidatas y pruebas. Generalizar solo patrones reutilizables; mantener decisiones del libro locales. Versionar cambios de arquitectura por separado; no invalidar trabajo aprobado salvo impacto demostrado. No cambiar perfiles ni contrato sin autorización.

## Taxonomía abierta de diseño y análisis
En P03/P04 consultar references/CATALOGO_NARRATIVO.md, templates/NARRATIVE_CONFIG.yaml y examples/APERTURAS_COMPARADAS.md. Usar perfiles multivalor, alcance local y extensiones libres; describir, no encorsetar. Evaluar rupturas deliberadas por función narrativa y no por conformidad con un canon. No cambiar contrato editorial ni objetivos esenciales. Aprobar configuración con G1.

## Jerarquía conversacional y alcance
Entrada única: children/editorial-router/SKILL.md y routing/ROUTES.yaml. Resolver intención y cargar solo child skills y referencias necesarias, añadiendo género y perfil autoral opcional. Child skills son instrucciones locales, no agentes autónomos instalados. Consultar knowledge/INDEX.md. No aplicación, servidor, base vectorial ni RAG por ahora; script determinista de rutas opcional. No inventar fichas ausentes. Mantener dos líneas de trabajo coordinadas: producción del libro como camino crítico, biblioteca y arquitectura como backlog independiente. Solo bloquear un libro por gates, derechos, defectos críticos o dependencias reales del propio libro, nunca por completar el catálogo general. El piloto alimenta el conocimiento mediante evidencias revisables; no convertir borradores en reglas probadas.

Regla de coordinación aprobada: mantener ambas líneas activas y diferir solo las tareas arquitectónicas que interfieran con el libro; consultar references/PLAN_EVOLUCION_EN_PARALELO.md. No invalidar trabajo aprobado sin impacto demostrado.

## Dirección editorial y calidad continua
El usuario dirige; resolver tareas ordinarias internamente. Aplicar references/DIRECCION_Y_REVISION_CONTINUA.md, knowledge/PROCEDIMIENTOS_REVISION.md y templates/DIRECTOR_DECISION.md. Antes de continuar escritura comprobar revisiones vencidas. Elevar solo decisiones materiales con opciones previamente comparadas y evidencia, o gates/permiso. No simular aprobación ni validación externa.

## Roles profesionales
Consultar roles/README.md, roles/REGISTRY.yaml y roles/HANDOFF.md. Cada rol tiene SYSTEM_PROMPT.md y una skill asociada. En este chat ejecutar perfiles de forma sucesiva y registrar shared_chat; solo declarar instancia aislada si el entorno permite lanzarla realmente. No modificar system prompts del producto ni confundir cambio de rol con evaluación externa. Componer prompt base y perfil específico en futuros entornos compatibles. Activar roles por encargo y riesgo; respetar dirección humana y revisión continua.

## Preflight portable y presupuesto
Antes de cualquier pipeline o reanudación, activar children/runtime-discovery/SKILL.md. Usar runtime/PROFILE.yaml y runtime/POLICY.md. El router consume el perfil real y elige modo por tarea. Por defecto shared_chat, cero delegaciones externas o de pago sin autorización. No introducir aplicación ni RAG. Mantener requisitos, controles y prioridad del libro.
