![books — Create books with AI](books-heading-montage-v2.png)

# books

Create books with AI — in various genres, with skills for AI-assisted book creation inside this repo.

**Campaign site:** [vsalesa.github.io/books](https://vsalesa.github.io/books/)

## Repository map

The repo grows in lines of work: the books themselves, the skills that produce them, a drawing school for the illustrations, and the promotion and publishing around them.

### The books

- **Cuanto mejor, peor** — an illustrated satirical novel, in editorial revision and pre-press, not yet published. Latest literary revision: V4.06.1 REV03, 134 A5 pages. Everything lives in `cuanto-mejor-peor/`: edition candidates for KDP in `ediciones/`, version log in `versiones/`, editorial notes in `editorial/`, character sheets in `personajes/` and marketing material in `marketing/`.
- **El pequeño gran vendedor** — a discovery and learning novel (NDI) for 11-year-olds, inspired by Og Mandino's *The Greatest Salesman in the World*, in advanced editorial revision. Everything lives in `ndi-mandino-11/`: the chapter manuscript in `manuscrito/`, reading PDFs in `lectura/`, illustrations in `ilustraciones/`, the audiobook in `audiolibro/`, an activity notebook in `cuaderno/`, cover art in `cubierta/` and editorial audits in `editorial/`.
- **`catalogo-editorial/`** — what could come next: the pedagogical brief for the first NDI book (Mandino for 11-year-olds; an initial specification, rights scope still to clarify) and a portfolio of 10 unapproved social-satire book ideas, led by *Usted no figura en el sistema*. Ideas only — nothing here is in production yet.
- Each book folder also carries a `sudowrite/` import package with its editorial references, for working on the text in Sudowrite.

### The skills

- **`skills/book-production-engine/`** — the production engine: an orchestrating skill that takes a book from author brief to print-ready artefacts, with child skills, specialist roles, human quality gates, templates and tests. Start at `skills/book-production-engine/SKILL.md`.
- **`skills/immersive-learning-fiction/`** — the genre skill for discovery and learning fiction (NDI): how to write and edit a novel that teaches through narrative, with its editorial standard and review cases. Start at `skills/immersive-learning-fiction/SKILL.md`.

### Drawing school

- **`escuela-agentes/dibujo/`** — an agent school for drawing: it teaches a drawing agent to copy from observation with progressive scaffolding — examples, corrections and written rules as aids that are withdrawn one by one — so book illustrations can be produced without spending image-generation credits. The school is bilingual (`es/` and `en/`, shared material in `common/`); the skill itself is at `escuela-agentes/dibujo/es/skills/copiar-por-observacion/`, and the practice studies (bowl, jug, still lifes) live in `ejemplos/`. Exercises are independent of the books.

### Promotion and publishing

- **`ndi-mandino-11/video/`** — promotional reels and shorts for *El pequeño gran vendedor*, chapter by chapter (C01–C08 so far; the 1080p masters live in the `elian-video-masters` pre-release).
- **`docs/`** — the static site published with GitHub Pages: the KDP launch campaign centre for *Cuanto mejor, peor* (a 28-step, 8-phase guided checklist; progress is stored locally in the browser) and an audiobook player in `docs/audiolibros/`.
- **`.github/workflows/`** — production automation: regenerating the video masters, compiling the REV03 reading PDF and deploying the campaign site.

## How it works

Each book lives in its own folder, with its manuscript, revisions and editorial notes backed up in GitHub. The skills in `skills/` capture the editorial standard so a new book can start from the same process instead of from scratch.

## Status

Active project — see the profile at https://github.com/vsalesa and the landing page at https://vsalesa.github.io/.
