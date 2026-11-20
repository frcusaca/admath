<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-i18n

A tool for keeping translated versions of Jupyter notebooks in step with an
English source of truth. It is being planned for *Linear Algebra Circle* in
this repository, but it is meant to be generic: nothing course-specific goes
into the tool; the course's rules come from a configuration file.

**Status: planned. No code yet.** Decided on 2026-11-20 (see `AGENTS.md`,
"Other versions of the lessons (i18n)", and items (82) to (97) of
`docs/todo/scratch.todo.md`).

## What it will do

1. **Extract.** Split each markdown cell into segments (paragraph, list item,
   heading, table row), keyed by notebook, cell id and position. Mask what must
   never be translated (math, code spans, links, ids, markers) as placeholders.
2. **Store.** Keep the translations in a database (gettext PO files, most
   likely) with a fingerprint of the English each one was made from.
3. **Merge.** When the English changes, mark the affected translations stale
   ("fuzzy") and keep the old English next to them for review.
4. **Build.** Write translated notebooks from the English plus the database.
   Stale or missing segments fall back to English with a visible mark.
5. **Review.** Step through new and stale segments in a web UI (an existing
   PO translation server, or a small one of our own).
6. **Check.** Placeholders intact, nothing stale shipped silently, generated
   copies up to date.

First test languages: Chinese, brain-rot (a Gen-Alpha register of English) and
Arabic (right to left).

## In this folder

| Path | What it is |
| --- | --- |
| `docs/research-2026-11-20-options.md` | How other systems translate content, what our repository already offers, and four designs (A recommended). |
| `docs/translating-math-and-code.md` | What happens to LaTeX math, code comments, plot labels, printed strings and variable names, and how to keep them consistent. |
| `docs/specification.md` | The requirements, numbered (R-SEG-1, R-MASK-4, ...): segments, masking, code text, merge, database, build, configuration, checks, right to left and CJK, the review UI, licensing. |
| `docs/usecases.md` | Actors and numbered use cases (UC-1 to UC-13) with flows, alternatives and acceptance criteria. |
| `docs/design.md` | Components, data flow and data structures; how the tool plugs into the course; the review UI survey and recommendation; testing; what is borrowed from where. |
| `docs/execution-plan.md` | Phases 0 to 5 in small testable steps with efforts, risks and exit criteria, and the decisions (D-1 to D-20) the user makes before each phase. |

Generated documents for this project (research, designs, reports) go in
`docs/`. The tool's code will go here too once it is written.

## Borrowing

Following `AGENTS.md` rule 10, this project copies ideas and permissively
licensed code from open-source i18n tools freely (mdbook-i18n-helpers,
sphinx-intl, gettext's `msgmerge`, `polib`), keeping each source's license and
credit. Copyleft code (GPL, LGPL) is not copied in without asking first.
