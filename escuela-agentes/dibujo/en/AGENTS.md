# Organising the Drawing School

These rules apply within escuela-agentes/dibujo; they do not change the organisation of manuscripts or other projects.

- The skill holds transferable instructions, templates and generic tools. An exercise and its layers, images, crops and dashboard belong under its own example folder.
- Keep only entry points at an example's root: README, study index, dashboard, chart and master checklist. Place composites under montajes/, data and notes under documentacion/, and shared utilities under herramientas/. If an old recipe requires flat file names, use a temporary workspace prepared with a manifest. Do not copy those dependencies into the root.
- Put new studies under `pruebas/<element>/<subpart>/`, using a distinct folder per subpart, for example `pruebas/pie/correas/a/`, `pruebas/pie/correas/c/`, or `pruebas/pie/dedos/f1/`. Do not mix identifiable parts in a general folder. If a subpart accumulates variants, split it by series or problem (e.g. `correas/a/costuras/` and `correas/a/material-y-luz/`). File names describe a specific variant, not its classification.
- Within each subpart, place code under `scripts/`, photos, crops and raster layers under `imagenes/`, and notes and checklists under `revision/`. Document the command, working directory and dependencies. Older scripts may require running from the example root; verify before moving them.
- Make the review checklist before editing and update it afterward, with a tick box, status and concrete criterion per feature. Tick `[x]` only when comparison and evidence have been verified. Pending, in progress, blocked and candidate stay `[ ]`. Do not mark a subpart, element or scene complete while applicable checks remain open, even if a limited session is over. Outside the session's scope does not mean complete.
- Keep stable names for studies; version through commits or tags, not date-stamped duplicates. The dashboard links to artefacts in their own subfolder and to evidence pinned to a commit when shared outside the repository. Before moving a resource, find its consumers (Markdown, scripts, composites or automations), fix paths and verify that it still opens. Do not move a master, an active dependency or a shared entry without checking.

## Spanish–English parity

Update both editions in the same commit when changing reusable guidance. Paths beneath each language root are identical. Preserve steps, exceptions, examples, references, outputs, IDs, weights, thresholds and tooling limits. Do not mix two languages in one explanation or replace a procedure with a translated summary. Scripts, layers and images are shared; each exercise retains one authoritative evidence record. Verify paths and anchors in both editions and run the rubric checker when criteria change. Numeric parity alone is not proof of a faithful translation.

Before creating a file, find the authoritative guide or record. Consolidate scattered knowledge where it is used and link to it from other routes. At delivery, check duplicate content and links, retain evidence, and use Git for history. Open a file only for a distinct purpose that does not fit the existing record.

Example documentation also comes in pairs with identical relative paths under `es/ejemplos/` and `en/ejemplos/`. Follow text links within the current language; both editions point to the shared images, layers and scripts under `common/ejemplos/`. Update both languages together when changing a dashboard or review and keep one copy of each resource.
