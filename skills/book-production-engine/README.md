# Book Production Engine
Skill superior v0.1.0, [entrada](SKILL.md), [DAG](workflow/production-dag.yaml), [perfil de autor](references/PERFILES_DE_AUTOR.md).
Uso: Aplica book-production-engine a mi libro con el género y perfil autoral seleccionados. Reconcilia los artefactos y ejecuta el siguiente nodo autorizado.
Copiar carpeta íntegra a un agente compatible con SKILL.md, preservando rutas. Es especificación declarativa, no scheduler. IDs y dependencias comprobados al generar; ejecución e instalación externa pendientes. Proyecto piloto: ndi-mandino-11. Evolucionar la arquitectura junto con el libro, sin detener la producción por refactorizaciones no esenciales.

Preflight portable: [runtime-discovery](children/runtime-discovery/SKILL.md), [perfil](runtime/PROFILE.yaml), [política](runtime/POLICY.md). Chat por defecto, sin escalado pagado sin autorización. Especificación declarativa, no detección automática del host mediante código.
