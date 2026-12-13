# Retrieval evidence · 13 December 2026

**Test corpus:** commit `512555413a231bb6f1c80f354333ec0e70b1a795`, 75 Drawing School Markdown files. The tests preceded the addition of this search tool and the new synthesis pages.

| Set | FTS5 alone | FTS5 with auditable routes, aliases and links |
|---|---:|---:|
| Development, seven queries and one outside the corpus | 4/8 | 8/8 |
| Secondary, four queries written without seeing the ranking | 4/4 | 4/4 |

A case counts if an expected source appears in the first five results, or the system abstains for the question outside the corpus. It does not measure drawing quality or mean an entire document answers on its own. The first set informed the routing logic and is not independent validation. On the secondary set, both methods passed at document level. On some sandal-status queries, the hybrid ranked historical notes higher. **The decision profile therefore reads current sources explicitly** rather than trusting general search order.

The development search returned at most 5,964 characters per request under a limit of 6,000. The A-strap visual packet found five documentary requirements, four precise rubric rows, and links to source and study. It indicated that the images still needed inspection. Under a 2,400-character limit it flagged context that did not fit and did not authorise a conclusion. Repeating an unchanged commit did not download or reindex its documents.

A long, loosely composed query can make retrieval worse, and a handful of cases does not establish general coverage. Test with areas not used to write the routes, questions from other families, and Spanish/English searches before adopting embeddings. Compare coverage, citation quality and whether decisive evidence was missing, not just the number of results.
