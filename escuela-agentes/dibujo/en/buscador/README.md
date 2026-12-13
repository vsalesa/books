# Markdown evidence search · Drawing School

Local agent retrieval: SQLite FTS5, complete paragraphs under their headings, auditable aliases, priority for relevant paths, and **one hop through explicit Markdown links**. It needs no Obsidian, graph service, paid API, or Python package installation. GitHub is authoritative; SQLite is a rebuildable cache. Only versioned Markdown under escuela-agentes/dibujo is indexed, not chats, images, credentials or other projects.

## Use

From [the directory holding the shared executable](../../common/herramientas/buscador/), with Python 3 and SQLite FTS5:

```bash
python rag_md.py --db /tmp/escuela.sqlite sync --remote vsalesa/books --ref SHA_COMPLETO
python rag_md.py --db /tmp/escuela.sqlite search 'hilo cosido del canto' --expect-commit SHA_COMPLETO --limit 5 --chars 6000
python rag_md.py --db /tmp/escuela.sqlite decision 'giro y brillo del cuero antes de volver al hilo de la correa A' --profile correa-a --expect-commit SHA_COMPLETO
```

With a clone, use `sync --clone /path/to/books --ref HEAD`. Only files committed in the selected commit count, not working copy edits; each remotely downloaded file is checked against its Git blob hash. Resync when the SHA changes: only new and changed documents are reindexed, and removed paths disappear. Do not commit the SQLite file. JSON returns a path, a link pinned to a commit and line range, class (rule, history or current), a quoted status cue, direct or linked retrieval, and the excerpt. A status inferred from text is **not** a score or approval.

## Decisions have requirements, not just a budget

- **Search** has a limit of six results and an 18,000-character hard ceiling for the entire JSON response, usually 6,000. It returns complete paragraphs with the heading and line range, preserving tables and technical recipes as units too. If a necessary unit does not fit, it returns the link rather than fabricating a substitute. Use `--mode fts` to compare plain text retrieval; `--scope` and `--kind` filter by path and source class.
- **Decision** requires an explicit profile. **correa-a** retrieves the current case and baseline, the focus checklist, a summary of untouched neighbouring parts, the material rule, exact rubric rows, and the original and study links. **transferencia** retrieves the unassisted protocol, transfer test and context check. If a source is missing, the SHA differs, or the budget cannot hold a required section in full, do not decide. Retrieve the missing evidence or use a larger packet.
- `requires_visual_review` means the index has **not seen** source or study. Open them separately and compare before judging. In nonvisual cases, `requires_review` says the sources were found, not that the answer is approved. Do not infer facts outside the corpus. The canonical checklist controls current state, not an old match.

## Decision cascade

Start with FTS5. Open the required sources in the same language with `decision --lang es` or `decision --lang en`; both trees point to the same images and scripts. For general retrieval, use `cascade --require-path PATH` if you know which document is required, or `--semantic-fallback` if you need to test a paraphrase. QMD is optional, local only and secondary: it proposes documents but cannot replace a required source or an uninspected original. A QMD index at a different commit is rejected; the output says so and the direct paths remain available.

If retrieval does not bring back the full text or evidence is missing, use the commit-pinned link or `source --expect-commit SHA_COMPLETO --path PATH` to open the original Markdown. Use `--from-line` and `--to-line` to see the context around a citation. Failure to retrieve something does not prove it is absent. For code, a local graph such as the one we use with Graphify can also lead to the relevant file; verify by reading the source itself.

To prepare QMD when needed, export the verified corpus with `qmd-export --clone CLONE --expect-commit SHA_COMPLETO --directory CORPUS`, index the local collection and calculate its vectors. To enable it for that snapshot, pass `--qmd-bin`, `--qmd-db`, `--qmd-model` and `--qmd-commit` to `cascade` or `decision`. Without a verified QMD index, continue with FTS5 and direct reading. Do not send the corpus to a remote service.

## Wiki over the sources, not another source of truth

The [synthesis index](../wiki/INDEX.md) applies part of [Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): versioned primary sources and short linked pages containing rules, evidence and limits. It does not duplicate live status or copy conversations. FTS5 and explicit links also cover these summaries; retrieve the required sources separately for a decision. Wiki curation is not automatic, and indexing a synthesis does not validate it.

## Tests and alternatives

`python -m unittest -q test_rag` checks incremental changes, deletion, stale state, scope, link-assisted evidence, abstention and the output cap. `python evaluar.py --db /tmp/escuela.sqlite --ref SHA_COMPLETO` and `python holdout.py --db /tmp/escuela.sqlite --ref SHA_COMPLETO` compare retrieval approaches. See [results and limitations](EVALUACION.md).

- **FTS5 alone:** simple and good for exact identifiers; misses synonyms and cross-language matches.
- **FTS5 with sections, aliases and links:** the approach selected for this corpus. Explicit relationships make it possible to audit why evidence was returned.
- **Obsidian:** an optional view over the same files. Its desktop CLI requires the application; the work-session search does not.
- **Local multilingual embeddings:** a reasonable alternative if paraphrases or cross-language tests miss important evidence. Measure improvement without hiding current state or adding unjustified maintenance. No embeddings were installed or given documents for the baseline described here.
- **Static web index or separate GraphDB:** useful for a public built site or to explore complex graphs, respectively. A file index and one explicit hop suffice for this first verified version.

The wiki mirrors the same internal paths. To search just one language, use `search "consulta" --scope escuela-agentes/dibujo/es/wiki/ --lang es-or-shared` or `search "query" --scope escuela-agentes/dibujo/en/wiki/ --lang en`. Decision packets still read their required evidence.

## Graphify for code relationships

Use the [native graph](../../common/herramientas/graphify-out/graph.json) when you need to trace calls or dependencies between scripts. It was generated with [Graphify](https://github.com/Graphify-Labs/graphify) 0.9.129, without an external model, from nine verified Python files at commit `ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c`: the search and observation tools and the two bowl reproduction scripts. It excludes historical studies and documentation.

From the Drawing School root: `graphify callers parse --graph common/herramientas/graphify-out/graph.json`. The test found `draw()` and `draw_checklist()` as callers; the command itself flagged top-level calls outside the graph. Verify relationships in the source. For text and decisions keep FTS5 → QMD when needed → original source; the graph is not inserted into SQLite.

## Downloadable indexes

[FTS5 SQLite](../../common/indices/escuela.sqlite) · [QMD semantic SQLite](../../common/indices/qmd.sqlite) · [QMD configuration](../../common/indices/cfg/index.yml). Both are pinned to the 147 Markdown files at `ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c`, not the artifact branch HEAD. FTS5 works on its own. QMD 2.9.0 needs the [official GGUF](https://huggingface.co/ggml-org/embeddinggemma-300M-GGUF/resolve/main/embeddinggemma-300M-Q8_0.gguf), which is not committed.

From the Drawing School root on this branch, place that GGUF at path `M` below. The adapter verifies its SHA‑256 and the content commit before accepting candidates. Work on a copy when syncing an index. Omit `--semantic-fallback` for normal use; it is only forced here to test the second layer. If context is missing, open the exact source before deciding.

```bash
D="$(pwd)/common/indices"
M="$D/cache/qmd/models/hf_ggml-org_embeddinggemma-300M-Q8_0.gguf"
python common/herramientas/buscador/rag_md.py --db "$D/escuela.sqlite" cascade \
  "estado de todo el conjunto" --expect-commit ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c \
  --qmd-bin "$(command -v qmd)" --qmd-db "$D/qmd.sqlite" --qmd-model "$M" \
  --qmd-commit ea513f2deb4bc8d3b1e7e68b20f7b6f0c766306c --semantic-fallback
```
