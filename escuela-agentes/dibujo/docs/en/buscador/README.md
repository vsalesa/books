# Markdown evidence search · Drawing School

Local agent retrieval: SQLite FTS5, heading-based excerpts, auditable aliases, priority for relevant paths, and **one hop through explicit Markdown links**. It needs no Obsidian, graph service, paid API, or Python package installation. GitHub is authoritative; SQLite is a rebuildable cache. Only versioned Markdown under escuela-agentes/dibujo is indexed, not chats, images, credentials or other projects.

## Use

From [the directory holding the shared executable](../../../herramientas/buscador/), with Python 3 and SQLite FTS5:

```bash
python rag_md.py --db /tmp/escuela.sqlite sync --remote vsalesa/books --ref SHA_COMPLETO
python rag_md.py --db /tmp/escuela.sqlite search 'hilo cosido del canto' --expect-commit SHA_COMPLETO --limit 5 --chars 6000
python rag_md.py --db /tmp/escuela.sqlite decision 'giro y brillo del cuero antes de volver al hilo de la correa A' --profile correa-a --expect-commit SHA_COMPLETO
```

With a clone, use `sync --clone /path/to/books --ref HEAD`. Only files committed in the selected commit count, not working copy edits; each remotely downloaded file is checked against its Git blob hash. Resync when the SHA changes: only new and changed documents are reindexed, and removed paths disappear. Do not commit the SQLite file. JSON returns a path, a link pinned to a commit and line range, class (rule, history or current), a quoted status cue, direct or linked retrieval, and the excerpt. A status inferred from text is **not** a score or approval.

## Decisions have requirements, not just a budget

- **Search** has a limit of six results and an 18,000-character hard ceiling for the entire JSON response, usually 6,000. It selects whole lines around the match without fabricating replacements when the evidence does not fit. Use `--mode fts` to compare plain text retrieval; `--scope` and `--kind` filter by path and source class.
- **Decision** requires an explicit profile. **correa-a** retrieves the current case and baseline, the focus checklist, a summary of untouched neighbouring parts, the material rule, exact rubric rows, and the original and study links. **transferencia** retrieves the unassisted protocol, transfer test and context check. If a source is missing, the SHA differs, or the budget cannot hold a required section in full, do not decide. Retrieve the missing evidence or use a larger packet.
- `requires_visual_review` means the index has **not seen** source or study. Open them separately and compare before judging. In nonvisual cases, `requires_review` says the sources were found, not that the answer is approved. Do not infer facts outside the corpus. The canonical checklist controls current state, not an old match.

## Wiki over the sources, not another source of truth

The [synthesis index](../../../wiki/en/INDEX.md) applies part of [Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): versioned primary sources and short linked pages containing rules, evidence and limits. It does not duplicate live status or copy conversations. FTS5 and explicit links also cover these summaries; retrieve the required sources separately for a decision. Wiki curation is not automatic, and indexing a synthesis does not validate it.

## Tests and alternatives

`python -m unittest -q test_rag` checks incremental changes, deletion, stale state, scope, link-assisted evidence, abstention and the output cap. `python evaluar.py --db /tmp/escuela.sqlite --ref SHA_COMPLETO` and `python holdout.py --db /tmp/escuela.sqlite --ref SHA_COMPLETO` compare retrieval approaches. See [results and limitations](EVALUACION.md).

- **FTS5 alone:** simple and good for exact identifiers; misses synonyms and cross-language matches.
- **FTS5 with sections, aliases and links:** the approach selected for this corpus. Explicit relationships make it possible to audit why evidence was returned.
- **Obsidian:** an optional view over the same files. Its desktop CLI requires the application; the work-session search does not.
- **Local multilingual embeddings:** a reasonable alternative if paraphrases or cross-language tests miss important evidence. Measure improvement without hiding current state or adding unjustified maintenance. No embeddings were installed or given documents for the baseline described here.
- **Static web index or separate GraphDB:** useful for a public built site or to explore complex graphs, respectively. A file index and one explicit hop suffice for this first verified version.

The wiki mirrors the same internal paths. To search just one language, use `search "consulta" --scope escuela-agentes/dibujo/wiki/es/ --lang es-or-shared` or `search "query" --scope escuela-agentes/dibujo/wiki/en/ --lang en`. Decision packets still read their required evidence.
