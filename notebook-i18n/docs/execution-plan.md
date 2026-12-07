<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-i18n: execution plan (2026-11-20)

In which order `notebook-i18n` gets built, in small steps that can each be
tested and committed on their own (AGENTS.md rule 8). Each step names the
requirements it satisfies (`specification.md`, R-...) and the use cases it
makes work (`usecases.md`, UC-...); the components are described in
`design.md`. Efforts are rough, in focused working days (d) for one agent or
person, and do not include translating, which is the bulk: about 10,000 words
for Module 0 and about 1,100 for each of Modules 1 to 4, per language.

The phases follow `translating-math-and-code.md`, section 6, with a phase 0
for decisions and spikes in front, and the review UI as part C of phase 1
(the user asked for it, scratch item (94)).

| Phase | What | Rough effort (tool work) |
| --- | --- | --- |
| 0 | Decisions and spikes | 1.5 d |
| 1 | Markdown prose, math masked whole; database, build, checks; course wiring; review UI | 18 to 22 d (A: 11.5, B: 4.5, C: 4.75) |
| 2 | `\text{}` sub-segments; code comments; glossary checks | 5 to 6 d |
| 3 | Reader-facing strings in code; fonts; Arabic text helper; PDFs | 5 to 7 d |
| 4 | Tables outside notebooks; site pages; anchors across versions | 5 to 6 d |
| 5 (maybe) | Names, from a glossary, brain-rot first | 4 to 6 d |

## Decisions

The user decides these; each phase lists which ones it needs before it starts.
"Recommended" is this plan's suggestion, not a decision.

| Id | Decision | Recommended | Scratch item |
| --- | --- | --- | --- |
| D-1 | Database format: PO or YAML | PO, through `polib` | (85), (97) |
| D-2 | Python package name (`notebook_i18n`?), and later whether it becomes its own repository (publishing needs approval) | `notebook-i18n` / `notebook_i18n`; stay in this repository for now | (83) |
| D-3 | Placeholder syntax | `⟦m1⟧` (never in English; shown as chips in the UI); the ASCII alternative `{m1}` is easier to type in Poedit but can clash with prose | |
| D-4 | Marker phrases (`**Your turn.**`, `**Setup.**`, `Check the key`): keep English, or a fixed translated form per language that the checks learn | a fixed translated form per language; brain-rot keeps English | |
| D-5 | Language tags and folders: `zh-Hans` or `zh-Hant`; `en-x-brainrot`; copies in `notebooks-zh/` etc. or under `i18n/<lang>/notebooks/`; data in `i18n/` | `zh-Hans`; `en-x-brainrot` (gettext `en@brainrot`); `notebooks-zh/`, `notebooks-ar/`, `notebooks-brainrot/`; `i18n/` | (84), (92) |
| D-6 | Fallback: a fuzzy segment shows English (with a mark) or its old translation (with a mark); may a site be published with untranslated segments | English with a mark; release builds of a published site are `--strict` | |
| D-7 | Scope: student notebooks only, or teacher guides too | student notebooks first; teacher guides once a language's Module 0 is done | (89) |
| D-8 | Delivery: a site per language, links from the English site, Colab links | a site per language (`_site-zh/` ...), linked from the English home page in phase 4; publishing only after approval | (88) |
| D-9 | Commit the `.pot` templates | yes, checked up to date | |
| D-10 | Review UI: our own small server, or Weblate / Pontoon / Tolgee | our own, over PO files (design.md section 7) | (95), (96) |
| D-11 | Brain-rot: translation or retelling; term rules (nicknames instead of or next to the terms); the approved glossary | translation segment by segment, nicknames next to the terms, glossary approved before translating | (86), (87) |
| D-12 | Machine or LLM drafts: allowed? marked how? | allowed as **draft** (behaves like fuzzy) until a person reviews it | |
| D-13 | Arabic: digits; English words in math, given that KaTeX's strict mode rejects Arabic in `\text{}` | Western digits; for words in math, first try D-19 (move words to prose in English), else keep those words English in Arabic | (93) |
| D-14 | Chinese: spaces around inline math and code; punctuation; terms (向量, 内积, 分量) | a space on both sides of inline math and code; full-width punctuation in prose; terms in the glossary | (92) |
| D-15 | Dependencies: `polib` (MIT), `markdown-it-py` (MIT) now; `arabic-reshaper` (MIT), `python-bidi` (LGPL-3.0), Noto fonts (SIL OFL) in phase 3 | yes to the first two; ask again in phase 3 for the LGPL one | rule 10 |
| D-16 | Does `check-i18n` join `make check` from phase 1 | yes, as soon as the first database is committed; new and fuzzy counts are not failures | (84) |
| D-17 | Translator credit and terms: a credit line per language; terms for outside translators (CC BY-NC-SA contributions) | a credit line added by the build to the title cell; outside contributors only after the user sets terms | |
| D-18 | Phase 5: translate names at all | decide after phase 3; try brain-rot only | (98) |
| D-19 | A style lint that keeps words out of math (`\text{weights}`, `\mathbf{red}`) in the English lessons; it changes how lessons are written, so the user must ask for it | yes, as a warning first | (98) |
| D-20 | Site pages (`index.qmd`, `angle-explorer.qmd`), the explorer's UI text, the setup cell's text and vecdraw messages: translated in phase 4, or earlier | phase 4 | |

## Phase 0: decisions and spikes

Before any code: short experiments whose results decide details of phase 1.
Each spike writes a dated note in `notebook-i18n/docs/` (internal) and nothing
else.

| Step | What | Requirements | Effort |
| --- | --- | --- | --- |
| 0.1 | The user makes the phase 1 decisions (D-1 to D-7, D-9, D-15 first part, D-16, D-17). | | |
| 0.2 | Masking census: run a throwaway script over all notebooks that counts every construct of R-MASK-2 and lists anything unexpected (raw HTML, nested links, `$` oddities). Sets the masker's test list. | R-MASK-1..14 | 0.25 d |
| 0.3 | RTL spike: one Arabic markdown cell (with inline math, a code span, a vector, a table) in three forms (HTML `div dir="rtl"`; Unicode isolates only; both), opened in JupyterLab, in Colab and in a Quarto page with `dir: rtl`. Pick the form for R-RTL-1. | R-RTL-1, R-RTL-2 | 0.5 d |
| 0.4 | Quarto spike: does `--profile student,zh` let the overlay's `output-dir`, `lang` and `dir` override the student profile? Does `lang: zh-Hans` / `ar` change Quarto's own captions? | R-BUILD-6, design 6.4 | 0.25 d |
| 0.5 | CJK emphasis spike: which `**...**` placements next to Chinese punctuation fail in markdown-it-py, Jupyter and Quarto (Pandoc). Sets R-CJK-3's check and a hint for translators. | R-CJK-3 | 0.25 d |
| 0.6 | Poedit spike: open a hand-written PO file with fuzzy entries, previous msgids and `⟦m1⟧` placeholders; see what a translator sees. Informs D-3 and D-10. | R-UI-13 | 0.25 d |

**Risks.** Colab's Markdown renderer may ignore `dir` on HTML wrappers (then
paragraphs stay left-aligned in Colab, with only isolates helping). Quarto
profile merging may not override scalars as hoped (then `stage_site.py` writes
the merged profile).

**Exit criteria.** The phase 1 decisions are recorded in AGENTS.md "Other
versions of the lessons (i18n)" (or the scratch list); the spike notes exist;
the RTL form and the profile approach are chosen.

## Phase 1: Markdown prose, math masked whole

Code cells are copied byte for byte; `\text{}` inside math stays English (it is
inside a masked placeholder). Three parts: A, the tool; B, the course wiring;
C, the review UI. A and B are usable without C (translators can use Poedit).

### 1A. The generic tool

| Step | What | Requirements | Use cases | Effort |
| --- | --- | --- | --- | --- |
| 1A.1 | Package skeleton in `notebook-i18n/`: `pyproject.toml` (pinned `polib`, `markdown-it-py`), `src/notebook_i18n/`, `tests/`, `THIRD_PARTY_NOTICES.md`; `-e notebook-i18n` in `requirements-dev.txt`; `make test-i18n` joining `make test`; copyright and gitignore rules; AGENTS.md map. | R-LIC-1..4, R-TEST-4 | | 0.5 d |
| 1A.2 | Configuration loader with strict keys, and a fixture configuration. | R-CFG-1..5, R-CFG-8 | UC-1 | 0.5 d |
| 1A.3 | Notebook I/O (load, save in Jupyter's layout, id checks). | R-IO-6, R-SCOPE-4 | UC-1 | 0.25 d |
| 1A.4 | Masker: passes 1 to 8, unmask, round-trip guard; tests for every construct from spike 0.2. | R-MASK-1..3, 5..14 | UC-9 | 2 d |
| 1A.5 | Segmenter: blocks, prefixes, skips, `i18n:` comments, context headings, cell templates; round trip of every course notebook. | R-SEG-1..4, R-SEG-7, R-TEST-1 | UC-1 | 1.5 d |
| 1A.6 | Hover-hint notes as sub-segments (the only sub-segments in phase 1). | R-SEG-5 (hints), R-MASK-8 | UC-2 | 0.5 d |
| 1A.7 | Keys and fingerprints. | R-KEY-1..2, R-FP-1..4 | UC-4 | 0.25 d |
| 1A.8 | PO adapter: entries, flags, previous fields, comments, references, header, stable layout, atomic writes. | R-DB-1..7, R-ERR-1 | UC-1 | 1 d |
| 1A.9 | Extract and merge: the five passes, obsolete entries, summary, idempotence; edit-scenario fixtures for UC-3 to UC-7. | R-MERGE-1..5, R-STATE-1..4, R-KEY-3 | UC-3..7 | 1.5 d |
| 1A.10 | Builder: fill templates, fallback with mark, `--strict`, metadata, RTL treatment from spike 0.3, hook call. | R-BUILD-1..7, R-IO-3..5, R-RTL-1..2, R-CJK-1 | UC-2, UC-8, UC-10 | 1.5 d |
| 1A.11 | Checker: placeholders, emphasis, up to date, structure, internal paths, counts, `--release`; a failing fixture per check. | R-CHK-1..4, R-CHK-6, R-CHK-7, R-CHK-9, R-CJK-3, R-TEST-2 | UC-9, UC-13 | 1.5 d |
| 1A.12 | Command line, `stats` and `purge`; the generic-ness test on a non-course fixture project. | R-SCOPE-3, R-STATE-4 | UC-5 | 0.5 d |

### 1B. Course wiring

| Step | What | Requirements | Use cases | Effort |
| --- | --- | --- | --- | --- |
| 1B.1 | `i18n/config.toml` for the course (the three languages, markers from D-4, skips); `tools/i18n.py`. | R-CFG-*, R-MASK-10 | UC-1 | 0.5 d |
| 1B.2 | `tools/nbutil.py` folder helpers; `check_clean.py`, `check_coins.py`, `check_your_turn.py` accept a folder and (D-4) marker forms; tests in `tools/tests/`. One commit per tool. | R-CHK-5 | UC-7, UC-13 | 1 d |
| 1B.3 | `tools/i18n_hooks.py` (navigation strip for the copies) with `sync_setup.py`'s helpers taking a folder. | R-BUILD-5, R-CFG-7 | UC-8 | 0.5 d |
| 1B.4 | Make targets `i18n-extract`, `i18n-build`, `i18n-purge`, `i18n-stats`, `check-i18n`; AGENTS.md "Commands". First extraction of the three languages; commit the empty databases and the English-with-marks copies. | R-CHK-1 | UC-1 | 0.5 d |
| 1B.5 | `check-i18n` in `make check` (if D-16). | R-CHK-9 | UC-13 | 0.1 d |
| 1B.6 | `run_notebooks.py` runs each notebook from its own folder; `check-i18n-full`. | R-BUILD-7 | UC-8 | 0.25 d |
| 1B.7 | `stage_site.py --lang`, overlay profiles `_quarto-zh.yml`, `_quarto-ar.yml`, `_quarto-brainrot.yml`, `make site-i18n` (HTML only), site tests per language (no `⟦`, `dir="rtl"`, no `docs/` or `inputs/`). | R-BUILD-6, R-RTL-1, R-CHK-6 | UC-8, UC-10 | 1 d |
| 1B.8 | `bundle_colab.py --lang`; `make colab LANG=`. | | UC-8 | 0.25 d |
| 1B.9 | AGENTS.md ("How the pieces connect", "Where to make common changes": add a language, Gotchas), `maintainer.readme.md` (run a review, add a language), `notebook-i18n/README.md` status. | | UC-10 | 0.25 d |

### 1C. Review UI

| Step | What | Requirements | Use cases | Effort |
| --- | --- | --- | --- | --- |
| 1C.1 | Server: stdlib HTTP, 127.0.0.1, token and origin checks, queue and segment API, stale-write refusal, save through the checker; API tests. `SECURITY.md` finding. | R-UI-1, R-UI-2, R-UI-7, R-UI-11, R-SEC-1 | UC-3, UC-9 | 1.5 d |
| 1C.2 | Client: queue, rendered English with KaTeX, previous English and word diff, context, editor with chips, keep / save / next, keyboard. | R-UI-3..6, R-UI-12 | UC-2, UC-3 | 2 d |
| 1C.3 | RTL editing, glossary hints, "apply to all". | R-UI-8..10, R-RTL-3 | UC-10 | 0.75 d |
| 1C.4 | Playwright test of the client (chips cannot be lost, RTL set); `make i18n-review`. | R-UI-5, R-UI-10 | UC-9 | 0.5 d |

**Risks.**
- The masker meets Markdown it does not handle (a construct the census missed):
  the round-trip guard stops the run, so the risk is delay, not damage.
- Text matching in the merger gives a wrong carry-over when two different
  paragraphs share text after masking (for example two lines that are only
  `⟦m1⟧ and ⟦m2⟧.` plus one word): mitigated by "same cell first" and by
  showing carried-over entries as fuzzy when the context heading differs.
- `contenteditable` editors are finicky (caret around chips, RTL caret
  movement). Fallback: a plain `textarea` with tokens shown as text, colored,
  plus the placeholder check on save.
- The other agent's lesson edits land while this is built: every English change
  makes `check-i18n` ask for `i18n-extract`, which is exactly the workflow; no
  risk to the lessons, but a reminder in AGENTS.md is needed so that agents run
  it.

**Decisions needed before phase 1:** D-1, D-2, D-3, D-4, D-5, D-6, D-7, D-9,
D-15 (`polib`, `markdown-it-py`), D-16, D-17. Before part C: D-10, D-12.
Before translating brain-rot: D-11. Before translating Chinese: D-14 (and the
`zh-Hans`/`zh-Hant` part of D-5). Before translating Arabic: D-13 (digits).

**Exit criteria.**
- `make check` passes with `check-i18n` in it, on a checkout where all three
  languages have committed databases and copies.
- The round trip holds for every course notebook (R-TEST-1).
- One part of Module 0 (say Part 0.0) is translated into Chinese and Arabic and
  brain-rot through the review UI, builds, passes the course's checks on the
  copies, executes, and renders on each language's site (UC-2, UC-8, UC-10,
  UC-11).
- An English edit on that part goes fuzzy, is reviewed in the UI, and comes
  back translated (UC-3); a math-only edit produces no fuzzy entry (UC-4).

## Phase 2: `\text{}` sub-segments, code comments, glossary checks

| Step | What | Requirements | Use cases | Effort |
| --- | --- | --- | --- | --- |
| 2.1 | Masker: `\text{...}` inside math lifted as sub-segments, brace counting, rebuilt into the math; KaTeX check of the rebuilt math per language. | R-MASK-4, R-SEG-5, R-CJK-5 | UC-6 | 1 d |
| 2.2 | Arabic handling of `\text{}` per D-13 (keep English, or a per-file strictness option in `check_latex.mjs`). | R-RTL-5 | UC-6 | 0.5 d |
| 2.3 | Optional lint in `check_latex.mjs` for words in math (warning), if D-19. | | UC-6 | 0.5 d |
| 2.4 | Code comments: tokenize-based extraction and rebuild, skip rules for the setup cell, token-equality check; test that `_predict.fingerprint()` is unchanged by translated comments. | R-CODE-1..4, R-CODE-10, R-CHK-4 | UC-2 | 1.5 d |
| 2.5 | Glossary loading, UI hints from it, warnings for missing or inconsistent terms. | R-GLOSS-1..4, R-CHK-8 | UC-11 | 1 d |
| 2.6 | Drafts state, if D-12 allows drafts. | R-STATE-5 | | 0.25 d |
| 2.7 | Review UI: whole-cell preview with fallback marks; code comments shown inside their code. | R-UI-14 | UC-3 | 0.5 d |

**Risks.** Comment segments are short and many (about 150 in Module 0); the UI
must make them quick. A translated comment that starts with a code-like word
could confuse kids reading code; the glossary lists names that stay English.

**Decisions needed before phase 2:** D-13 (words in math), D-19, D-12 (if not
made in phase 1).

**Exit criteria.** Module 0's `\text{}` words and comments are extractable and
buildable in all three languages; `check-i18n` covers them; the generated
Module 0 still executes and its `%%your_turn` cells still wait for a change.

## Phase 3: reader-facing strings, fonts, the Arabic text helper, PDFs

| Step | What | Requirements | Use cases | Effort |
| --- | --- | --- | --- | --- |
| 3.1 | Shown strings: `ast` call-site matching from the configured allowlist, denylist and name pattern; f-string fields masked; rebuild with the original quote style. | R-CODE-5..7, R-CFG-6 | UC-2 | 1.5 d |
| 3.2 | Course allowlist: `print`, `plt.text`, `set_title`, `set_xlabel`, `set_ylabel`, `label=` of the vecdraw functions; denylist `label_at`, the teacher guide's "All N checks passed." line. | R-CODE-6 | | 0.25 d |
| 3.3 | Fonts in plots: a CJK font (Noto Sans CJK, SIL OFL) for Chinese, set by a private vecdraw module chosen by the notebook's language, locally and in Colab (how the font gets into Colab is part of the step). | R-CJK-4 | UC-8 | 1 d |
| 3.4 | Arabic text helper: a private vecdraw module (rule 4: not in the drawing code kids read) that reshapes and reorders strings before matplotlib draws them, used by `draw_vector`, `draw_point` and the label calls; new dependencies after D-15. | R-RTL-6 | UC-10 | 1.5 d |
| 3.5 | PDFs per language: LuaLaTeX with `luatexja` or `ctex` for Chinese and babel for Arabic, open-licensed fonts in TinyTeX; turn the PDF on in the overlay profiles. | R-RTL-7, R-CJK-4 | UC-8 | 1.5 d |

**Risks.** Colab font installation can be slow or blocked; matplotlib's text
layout for Arabic stays a workaround (an alternative to try is a renderer with
complex text layout, such as mplcairo with libraqm: to be verified). TinyTeX
package sizes grow with CJK fonts.

**Decisions needed before phase 3:** D-15 (arabic-reshaper, python-bidi, fonts),
D-14 (if not already made), D-18 is not needed yet.

**Exit criteria.** Plots in the Chinese and Arabic copies show correct text in
Jupyter, in Colab and on the site; one PDF per language builds and reads
correctly; the code-token equality check still passes.

## Phase 4: tables outside notebooks, site pages, anchors

| Step | What | Requirements | Use cases | Effort |
| --- | --- | --- | --- | --- |
| 4.1 | String tables for text generated outside the notebooks: `sync_setup.py`'s setup markdown and messages, `vecdraw/_predict.py`'s messages (chosen by the notebook's language), vecdraw's error messages; stored as PO catalogs in `i18n/<lang>/` and checked like the rest. | (extends R-IO-2, R-CHK-3) | | 1.5 d |
| 4.2 | The Angle Explorer's interface text: a TypeScript string table chosen by a `lang` option; tests in `explorer/`; `make explorer` and the committed IIFE copy. | | | 1.5 d |
| 4.3 | Site pages (`index.qmd`, `angle-explorer.qmd`) through the same Markdown segmenter; each language's home page lists its own notebooks and Colab links. | R-SEG-1 | UC-8 | 1 d |
| 4.4 | Anchors per cell in every language's site and "this spot in another version" links; a site test per language pair. | R-ANCH-1..2 | UC-12 | 1 d |
| 4.5 | Teacher guides, if D-7 brings them in (the answer-key tables are table-row segments with coin ids masked). | R-SCOPE-6 | UC-7 | 0.5 d |

**Risks.** The explorer's strings sit in a pixel-parity baseline
(`explorer/reference/`); translated text must not break the English parity
test. Quarto's `.qmd` pages execute; the segmenter must leave code chunks alone.

**Decisions needed before phase 4:** D-20, D-8 (delivery and links between
sites), D-7 (teacher guides).

**Exit criteria.** A kid can use a language's site without meeting English
outside clearly marked fallbacks; anchors link the same cell across versions.

## Phase 5 (maybe): names

| Step | What | Requirements | Effort |
| --- | --- | --- | --- |
| 5.1 | Per-language rename map in the glossary (English name, new name), applied with `tokenize` to code and to backticked prose mentions; library and Python names never renamed. | R-CODE-9 | 2 d |
| 5.2 | `check_your_turn.py` and `%%your_turn` / `%guess_first` lines on renamed code; teacher-guide keys; every course check on the result. | R-CODE-9, R-CHK-5 | 1.5 d |
| 5.3 | Try brain-rot first (ASCII names), then decide for the others. | | 1 d |

**Risks.** Every mention must change together; error messages kids search for
stay English; Arabic names inside left-to-right code are hard to read.

**Decisions needed before phase 5:** D-18.

**Exit criteria.** The brain-rot copy with renamed variables passes every check
and executes; the user decides whether to go further.

## Order of commits in phase 1 (an example)

Small commits, one concern each, each passing `make check` (rule 8):

1. `notebook-i18n: package skeleton, test target, copyright and gitignore rules`
2. `notebook-i18n: configuration loader`
3. `notebook-i18n: masker for math, code spans, links, comments, hints, markers`
4. `notebook-i18n: segmenter and cell templates; round trip on every notebook`
5. `notebook-i18n: PO adapter`
6. `notebook-i18n: extract and merge`
7. `notebook-i18n: builder with fallback`
8. `notebook-i18n: checker`
9. `tools: nbutil folder helpers; check_clean takes a folder` (then one per tool)
10. `i18n: course configuration, tools/i18n.py, first extraction of zh-Hans, ar, en-x-brainrot`
11. `make check runs check-i18n`
12. `stage_site.py --lang and Quarto overlay profiles`
13. `notebook-i18n: review server` / `review client` / `review UI tests`

Each commit names the model that made it (AGENTS.md rule 9).
