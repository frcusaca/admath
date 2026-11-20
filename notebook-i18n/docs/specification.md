<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-i18n: specification (2026-11-20)

The software requirements for `notebook-i18n`, the planned tool that keeps
translated copies of Jupyter notebooks in step with an English source of truth.
Nothing is built yet. This document says *what* the tool must do; `design.md`
says how, `usecases.md` walks through who uses it and how, and
`execution-plan.md` says in which order it gets built. The background is in
`research-2026-11-20-options.md` and `translating-math-and-code.md`, and the
decisions so far are items (82) to (98) of `docs/todo/scratch.todo.md`.

Every requirement has a number (R-AREA-n) so that the other documents, the
tests and the commit messages can refer to it. "Must" is a requirement; "should"
is wanted but can wait for a later phase; "may" is allowed. The phase in which a
requirement is first needed is given in brackets, for example [P1]. Points that
need the user's decision are marked **OPEN** and collected in
`execution-plan.md`, section "Decisions".

## 1. Scope

The tool reads English notebooks, splits the reader-facing text into small
segments, stores translations of those segments in a database, and writes
translated notebooks. It tells the author which translations went stale after
an English edit and helps a person fix them in a browser.

- **R-SCOPE-1** [P1] The tool translates the *source* layer only: `.ipynb`
  files. It never translates rendered HTML, the LaTeX that Quarto writes for
  PDFs, or executed outputs. Outputs come from executing the translated
  notebook (`translating-math-and-code.md`, section 1).
- **R-SCOPE-2** [P1] English is the only source of truth. Nobody edits a
  generated notebook by hand; a check fails if one differs from what the tool
  would write (R-CHK-3).
- **R-SCOPE-3** [P1] The tool is generic. Nothing in its code names this course,
  its folders, its markers or its languages; all of that comes from a
  configuration file supplied by the project (section 9).
- **R-SCOPE-4** [P1] It handles notebook format 4 (nbformat 4.5 and later, which
  has cell ids). It refuses older notebooks and notebooks with missing or
  duplicate cell ids, with a message naming the notebook.
- **R-SCOPE-5** [P1] The first test languages are Chinese (`zh-Hans` or
  `zh-Hant`, **OPEN**, scratch item (92)), brain-rot (a Gen-Alpha register of
  English) and Arabic (right to left). Nothing in the tool may assume that a
  language is a "real" language, has a two-letter code, or runs left to right.
- **R-SCOPE-6** [P1] Which notebooks are in scope comes from configuration
  (globs). For this course, student notebooks first; teacher guides are
  **OPEN** (scratch item (89)). The segment model must work for both.

### Non-goals

- **R-NONGOAL-1** Retellings with new characters and scenes (option D of the
  research report). The tool translates segment by segment; a retelling is a
  different, human or LLM, project. The alt registers may change voice and
  swap terms, within one segment at a time.
- **R-NONGOAL-2** Machine translation built into the tool. A translator may use
  any tool to draft text, but the tool only stores, checks and builds. (Whether
  machine or LLM drafts are allowed at all, and how they are marked, is
  **OPEN**, decision D-12.)
- **R-NONGOAL-3** Translating identifiers (variable and function names) before
  phase 5, and only if the user decides to (D-18).
- **R-NONGOAL-4** Hosting a public translation service. The review server is
  local (R-UI-1).
- **R-NONGOAL-5** Editing English. The tool never writes to the English
  notebooks.

## 2. Inputs and outputs

- **R-IO-1** [P1] Inputs: the English notebooks matched by the configuration;
  the configuration file; the translation database of each language; the
  glossary of each language (R-GLOSS).
- **R-IO-2** [P1] Outputs: (a) the database files, updated by `extract`/`merge`;
  (b) template files of all English segments (`.pot`), if the database format
  is PO; (c) one generated notebook per English notebook and language, in that
  language's output folder; (d) reports (counts of new, fuzzy, translated and
  obsolete segments; check failures).
- **R-IO-3** [P1] A generated notebook has exactly the same cells as its English
  source: same number, order, cell types and cell ids. Only the text of
  markdown cells (and, from phase 2, comments and allowed strings in code cells)
  differs.
- **R-IO-4** [P1] A generated notebook has no outputs and no execution counts,
  like every committed notebook (AGENTS.md rule 3).
- **R-IO-5** [P1] A generated notebook records, in its notebook-level metadata
  under one key (`notebook_i18n`), the language tag, the English source path,
  and the tool version. It stores nothing that changes between two runs on the
  same inputs (no dates), so that rebuilding is byte-for-byte reproducible.
- **R-IO-6** [P1] All files are written in Jupyter's own JSON layout (indent 1,
  UTF-8, `ensure_ascii=False`, final newline), exactly as `tools/nbutil.py`'s
  `save()` does, so diffs stay small.
- **R-IO-7** [P1] Output is deterministic: the same inputs give the same bytes,
  on any machine, in any order of processing.

## 3. Segments

A **segment** is one unit of translation: the smallest piece of text a translator
sees and translates as a whole.

- **R-SEG-1** [P1] A markdown cell is split into block segments: each
  paragraph, each heading, each list item (its own text, not its nested
  children), each block-quote paragraph, and each table row. A table's
  delimiter row (`| --- | --- |`) is not a segment.
- **R-SEG-2** [P1] Not segments, copied through unchanged: blank lines,
  horizontal rules (`---`), fenced and indented code blocks inside markdown,
  HTML comments that stand alone on their line, display math that stands alone
  as its own block (`$$...$$` on its own lines), and any block the
  configuration skips (R-CFG-5).
- **R-SEG-3** [P1] A segment that, once masked, has no translatable words left
  (for example a block that is only `$$\langle \mathbf{a}, \mathbf{a} \rangle =
  \lVert \mathbf{a} \rVert^2$$`, or a coin heading `#### M 0.4.10`) is not
  stored; it is copied through.
- **R-SEG-4** [P1] The text a translator sees is the *masked* segment
  (section 4): the English with every protected piece replaced by a placeholder.
  Soft line breaks inside a paragraph become single spaces in the masked text.
- **R-SEG-5** [P2] Sub-segments: each `\text{...}` inside math, and each hover
  hint's note (`<span title="...">`), is its own small segment, linked to its
  parent segment for context. [P1 for hover hints, P2 for `\text{}`.]
- **R-SEG-6** [P2] In code cells, comments are segments (section 5).
  [P3] Reader-facing strings are segments (section 5).
- **R-SEG-7** [P1] The splitting must keep enough of the original source that
  the builder can rebuild the English cell exactly from its segments when no
  translation exists (a round-trip property, tested on every notebook: R-TEST-1).

### Keys

- **R-KEY-1** [P1] Every segment has a key made of the notebook's name (its file
  stem), the cell id, and the segment's position in the cell, for example
  `00_vectors_and_inner_product/1cb1c85c/3`. Sub-segments extend the key:
  `.../3/t1` (first `\text{}`), `.../3/h1` (first hover-hint note),
  `.../c2` (third comment of a code cell), `.../s1` (second shown string).
  Positions count from 0, like the course.
- **R-KEY-2** [P1] The key is unique within a language's database.
- **R-KEY-3** [P1] Keys are an *address*, not an identity: when a paragraph is
  inserted, the positions after it shift. The merge (section 6) must therefore
  match by text first and by key second, so that a shift does not throw away
  translations (UC-5).

### Fingerprints

- **R-FP-1** [P1] Every stored translation records the English it was made from:
  the masked English text itself (in PO, the `msgid`), and a short fingerprint
  (the first 12 hex digits of SHA-256 of the normalized masked text).
- **R-FP-2** [P1] Normalizing for the fingerprint collapses runs of white space
  and trims the ends; nothing else. A change in wording, punctuation, emphasis
  (`**`) or placeholder order changes the fingerprint.
- **R-FP-3** [P1] Because math, code and links are masked, a change *inside*
  them does not change the fingerprint (R-MASK-12, UC-4). A change in the
  number, kind or order of placeholders does.
- **R-FP-4** [P1] As information only, each entry also records a fingerprint
  of its placeholder contents (the math, code and URLs behind the
  placeholders). A difference is never staleness; it lets the review UI list
  "segments whose math changed since they were translated" (R-UI-2, UC-4).

### States

- **R-STATE-1** [P1] Each segment, per language, is in exactly one state:
  - **new**: in the English, no translation yet;
  - **translated**: has a translation made from the current English
    (fingerprints match) and is not marked for review;
  - **fuzzy** (also called stale): has a translation, but it was made from
    different English, or a person or the merge marked it for review; the
    English it was made from is kept next to it (R-STATE-3);
  - **obsolete**: in the database, but no longer in the English.
- **R-STATE-2** [P1] Only **translated** segments are used by the builder by
  default. **new** and **fuzzy** segments fall back (R-BUILD-3).
- **R-STATE-3** [P1] A fuzzy segment keeps its previous English (in PO, the
  `#| msgid` "previous" field, as `msgmerge --previous` writes it) so that a
  reviewer can see exactly what changed (UC-3).
- **R-STATE-4** [P1] Obsolete segments are kept, not deleted, so that a
  translation can come back if the English comes back (an undo, or a cell that
  moved to another notebook). The tool has a command to purge them.
- **R-STATE-5** [P2] A translation may also be marked **draft** (made by a
  machine, or not yet reviewed by a second person) if the user decides to allow
  drafts (D-12). Drafts behave like fuzzy at build time.

## 4. Masking: what is never translated

Masking replaces each protected piece of a segment with a **placeholder** before
the translator sees it, and puts the original piece back at build time. The
course's style rules (AGENTS.md, "Style") and its checks decide what must be
protected.

- **R-MASK-1** [P1] Placeholder tokens have a kind letter and a number, are
  numbered from 1 in each segment in order of appearance, and use delimiters that
  never occur in the English source (default `⟦m1⟧`; **OPEN**, D-3). Paired
  placeholders wrap translatable text: `⟦a1⟧the table above⟦/a1⟧`.
  The tool fails if the English source already contains the delimiters.
- **R-MASK-2** [P1] Kinds (default letters):

  | Kind | Letter | Example in English | Placeholder |
  | --- | --- | --- | --- |
  | inline math | `m` | `$[3, 4]$` | `⟦m1⟧` |
  | display math inside a paragraph | `m` | `$$...$$` | `⟦m2⟧` |
  | code span | `c` | `` `np.dot(a, b)` `` | `⟦c1⟧` |
  | link | `a` (paired) | `[CC BY-NC-SA 4.0](https://...)` | `⟦a1⟧CC BY-NC-SA 4.0⟦/a1⟧` |
  | image | `i` (paired, alt text inside) | `![a red arrow](arrow.png)` | `⟦i1⟧a red arrow⟦/i1⟧` |
  | hover hint | `h` (paired) | `<span title="note" style="...">words</span>` | `⟦h1⟧words⟦/h1⟧`, note as sub-segment |
  | other inline HTML | `x` | `<br>`, `<small>`, `&emsp;` | `⟦x1⟧` |
  | marker | `k` | `**Your turn.**`, `M 0.4.10` | `⟦k1⟧` |
  | table cell boundary | `t` | the `|` between cells | `⟦t⟧` (not numbered) |

- **R-MASK-3** [P1] Math is masked whole: everything between `$...$` or
  `$$...$$` delimiters, with the delimiters. The rules for finding math are the
  same as `tools/check_latex.mjs` (code spans first, then `$$...$$`, then
  `$...$` on one line), so the two tools never disagree about what is math.
- **R-MASK-4** [P2] Inside masked math, each `\text{...}` whose content has
  letters is lifted out as a sub-segment (R-SEG-5). The math around it stays
  fixed; the build puts the translated words back inside `\text{}`. Units with
  one or two letters (`\text{ m}`, `\text{ s}`) are sub-segments too, so that a
  language can write its own unit. `\mathbf{red}`-style word names are *not*
  lifted (they are names; see D-19 for a lint that keeps words out of math).
- **R-MASK-5** [P1] Code spans are masked whole, whatever their content.
- **R-MASK-6** [P1] Links: the URL (and title) is masked; the link text stays
  translatable inside a paired placeholder. Autolinks (`<https://...>`) and bare
  URLs are masked whole.
- **R-MASK-7** [P1] HTML comments are masked whole, inline or as their own
  line, including the course's `<!-- check-latex: product signs shown on
  purpose -->`. When such a comment is the first line of a cell in English, it
  must be the first line of the generated cell (check-latex reads only the first
  line).
- **R-MASK-8** [P1] Hover hints in the course's shape
  (`<span title="NOTE" style="...">WORDS</span>`, title first, AGENTS.md
  "Hover hints") become a paired placeholder around WORDS, and NOTE becomes a
  sub-segment. The build writes the span back in the same shape, with the
  translated note HTML-escaped and without `"`, so that `stage_site.py` still
  turns it into a footnote.
- **R-MASK-9** [P1] Cell ids are never part of any text and never change
  (R-IO-3).
- **R-MASK-10** [P1] Configured **markers** are masked or skipped as the
  configuration says (R-CFG-4). For this course:
  - Mastery Coin headings `#### M <module>.<part>.<n>`: the whole heading is
    copied through (R-SEG-3). Coin ids anywhere else (`M 0.4.10` in prose, in
    an answer-key row) are masked.
  - `### Mastery Coins 0.3` and `### Beyond the coins: ...`: the words are
    translatable, the numbers are masked.
  - The phrases the checks parse (`**Your turn.**`, `## Your turn`,
    `**Setup.**`, `Check the key`): masked as markers, written back either
    in English or in the language's fixed form from the marker table (**OPEN**,
    D-4; recommended: a fixed translated form, and the checks learn it from the
    configuration, R-CHK-5).
  - The copyright line `<small>Copyright ...</small>` in the title cell and the
    footer: copied through unchanged (it is a legal notice; `copyright.py`
    checks it). A translator credit line, if wanted, is added by the build
    (D-17), never typed into the English.
- **R-MASK-11** [P1] Placeholders must come back unchanged: a translation is
  valid only if it contains exactly the same placeholders as its masked English,
  each exactly once, paired ones properly nested. Their *order* may change
  (languages order words differently), except where the configuration pins the
  order (markers at the start of a segment, R-CFG-4).
- **R-MASK-12** [P1] The content behind a placeholder is always taken from the
  *current* English at build time, never from the database. So a fix inside
  math or code reaches every language at once, without review (UC-4).
- **R-MASK-13** [P1] Emphasis (`**bold**`, `*italic*`) is not masked; it is
  part of the translatable text. The checker verifies that the translation has
  as many emphasis spans as the English (R-CHK-2) and that they render (R-CJK-3).
- **R-MASK-14** [P1] Escaped characters (`\$`, `\*`) count as text, not as
  delimiters, exactly as in `check_latex.mjs`.

## 5. Text inside code cells

Code is read by ten-year-olds (AGENTS.md rule 4), so its comments and the words
it prints are reader-facing too. Code itself never changes.

- **R-CODE-1** [P1] In phase 1, code cells are copied through byte for byte.
- **R-CODE-2** [P2] Comments are segments. A run of consecutive full-line
  comments at the same indent is one segment; an end-of-line comment is its own
  segment. The `#` and the indentation are kept; only the text after `# ` is
  translated. Comments are found with Python's `tokenize`, never with a regular
  expression.
- **R-CODE-3** [P2] Comments that are markers stay as they are, by
  configuration: for this course, the setup cell's whole code (generated by
  `tools/sync_setup.py`) is copied through in phases 1 to 3.
- **R-CODE-4** [P2] Translating comments must not change what
  `vecdraw._predict.fingerprint()` sees: it ignores comments, so a
  `%%your_turn` cell still counts as unchanged (verified by a test).
- **R-CODE-5** [P3] Strings shown to the reader are segments when they are
  string literals at an allowlisted call site, found with Python's `ast`:
  positional or keyword arguments listed in the configuration, for example
  `print(...)`, `plt.text(x, y, TEXT)`, `ax.set_title(TEXT)`,
  `ax.set_xlabel(TEXT)`, and `label=` of the vecdraw drawing functions. In an
  f-string, each `{...}` field is masked.
- **R-CODE-6** [P3] Strings used as values in logic are never translated:
  everything not on the allowlist, and anything on a denylist even if it sits at
  an allowlisted call (for this course, `label_at="middle"`, and the
  teacher-guide line that prints `All N checks passed.`, which
  `tools/run_notebooks.py` parses).
- **R-CODE-7** [P3] Strings of one or two characters, and strings that match
  a configured "name" pattern (vector names like `"a"`, `"u + v"`, axis letters
  `"x"`), are not segments.
- **R-CODE-8** [P1] Magic lines (`%guess_first ...`, `%%your_turn 0.2.1`,
  `%pip`, `%reload_ext`) are never touched. The code they guard is never
  touched either (it is code).
- **R-CODE-9** [P5] Names stay English in phases 1 to 4. If phase 5 happens,
  renaming uses a per-language rename map applied with `tokenize`/`ast` to code
  and to backticked prose mentions together (never search and replace), and
  every check runs again on the result.
- **R-CODE-10** [P2] Rebuilding a code cell from its English and its translated
  comments and strings must give code that still parses (`ast.parse` after the
  magics are set aside) and whose token stream, comments and string contents
  left out, is identical to the English.

## 6. Merge after English changes

- **R-MERGE-1** [P1] `merge` updates a language's database from the current
  English without losing any translation. It runs after `extract` and is safe to
  run any number of times (idempotent).
- **R-MERGE-2** [P1] Matching, in this order, for each English segment:
  1. same masked text in the same cell (any position): keep the translation and
     its state, update the key;
  2. same key, different text: mark **fuzzy**, keep the translation, store the
     old English as "previous";
  3. same masked text anywhere in the same notebook or another notebook (a moved
     cell or a moved paragraph): copy the translation and its state;
  4. a close match (similarity above a configured threshold, default 0.6, with
     the same placeholder kinds) among this cell's left-over segments: copy as
     **fuzzy** with "previous";
  5. otherwise: **new**.
  Left-over database entries become **obsolete**.
- **R-MERGE-3** [P1] A segment that is identical in English in several places
  (for example "**Bronze (1 coin each)**") is stored once per place (once per
  key), but the merge and the review UI may offer one translation for all of
  them (R-UI-8).
- **R-MERGE-4** [P1] The merge never changes a **translated** segment's
  translation text. It changes only states, keys, previous fields and
  references.
- **R-MERGE-5** [P1] The merge prints a summary per language and notebook: new,
  fuzzy, translated, obsolete.

## 7. Database

- **R-DB-1** [P1] One database per language, split into one file per English
  notebook, committed to the repository, in a folder the configuration names
  (for this course, `i18n/<lang>/<notebook-stem>.po`; folder **OPEN**, D-5).
- **R-DB-2** [P1] The database format is **OPEN** (D-1, scratch item (85)).
  **Recommendation: gettext PO**, read and written with `polib` (MIT). Reasons:
  Poedit, Weblate, Pontoon and Tolgee open PO files with no code of ours;
  the fuzzy flag and the previous-msgid field are part of the format;
  `msgmerge` semantics are well known. YAML would be easier to read in a diff
  with context, but every tool around it would be ours. The adapter layer
  (R-DB-6) keeps the choice changeable.
- **R-DB-3** [P1] If PO: one entry per segment, with
  - `msgctxt`: the key (R-KEY-1);
  - `msgid`: the masked English; `msgstr`: the masked translation;
  - `#,` flags: `fuzzy` when fuzzy; a `notebook-i18n-placeholders` style flag
    for tools that know it;
  - `#|` previous `msgctxt`/`msgid` when fuzzy;
  - `#.` extracted comments: the part heading the segment sits under, the
    meaning of each placeholder (`⟦m1⟧ = $[3, 4]$`), and any
    `<!-- i18n:comment ... -->` the author wrote;
  - `#:` reference: `notebooks/00_vectors_and_inner_product.ipynb:1cb1c85c`;
  - obsolete entries as `#~`.
  The header holds `Language`, `Content-Type: text/plain; charset=UTF-8`, and
  `Plural-Forms` only if ever needed (not in phase 1).
- **R-DB-4** [P1] Each database file starts with the repository's copyright and
  license comment lines (AGENTS.md rule 7). Translations are lesson text, so
  the license line is the lessons' (CC BY-NC-SA 4.0), not the code's.
- **R-DB-5** [P1] Files are written in a stable order (the order of the English)
  and wrapped the same way every time (no line wrapping, `wrapwidth` 0 or a fixed
  width), so that diffs show real changes only.
- **R-DB-6** [P1] All reads and writes go through one adapter interface, so that
  a YAML (or JSON) adapter can be added without touching the other components.
- **R-DB-7** [P1] Templates (`.pot`): if PO is chosen, `extract` writes one
  `.pot` per notebook. Whether they are committed is **OPEN** (D-9;
  recommended: committed, and checked up to date, so external tools such as
  Weblate can add languages and diffs show English changes).

### Glossary

- **R-GLOSS-1** [P1] One glossary per language (scratch items (87), (98)):
  English term, translation, notes, and for the alt registers which stage of the
  vocabulary fade it belongs to. Stored next to the database
  (`i18n/<lang>/glossary.po`, the format Weblate accepts for glossaries, or the
  YAML equivalent if D-1 goes that way).
- **R-GLOSS-2** [P2] The checker warns when a glossary term appears in the
  English segment but its translation does not appear in the translated
  segment, and when one English term is translated two ways. Warnings, not
  failures, at first: word forms change in many languages.
- **R-GLOSS-3** [P1] A glossary entry may say "keep in English" (for example
  `vecdraw`, `NumPy`, `Roblox`).
- **R-GLOSS-4** [P1] Glossaries are course material approved by the user; they
  never quote `inputs/` (AGENTS.md map).

## 8. Build and fallback

- **R-BUILD-1** [P1] `build` writes, for each language, one generated notebook
  per English notebook in scope, into the language's output folder (for this
  course `notebooks-<suffix>/`, for example `notebooks-zh/`, `notebooks-ar/`,
  `notebooks-brainrot/`; **OPEN**, D-5). The folder is outside `notebooks/`,
  so the course's existing globs (`notebooks/[0-9]*_*.ipynb`) never pick it up.
- **R-BUILD-2** [P1] Each segment is rebuilt from its translation with the
  placeholders filled from the current English (R-MASK-12). Line structure,
  list markers, heading levels, block quotes and table layout come from the
  English.
- **R-BUILD-3** [P1] Fallback: a **new** or **fuzzy** segment is written in
  English (the current English, not the old translation) with a visible mark,
  as mdbook-i18n-helpers does with fuzzy entries. The mark is configurable per
  language; it must not be colour alone (AGENTS.md, Colour) and must not use the
  hover-hint shape (it would become a footnote). Default: the English text in
  `<span lang="en" dir="ltr">...</span>` followed by a short tag in the
  language, such as "（英文）" for Chinese. Whether a fuzzy segment may instead
  show its old translation is **OPEN** (D-6).
- **R-BUILD-4** [P1] A `--strict` build fails instead of falling back; the
  release build of a site uses it if the user decides that nothing untranslated
  may be published (D-6).
- **R-BUILD-5** [P1] Generated cells the project produces with its own tools
  are handled by configuration: for this course the navigation strip
  (`nav-top`, `nav-bottom`) is regenerated by the course's hook to link to the
  translated neighbours (R-CFG-7); the setup code cell is copied; the setup
  markdown is translated like any cell, its `**Setup.**` marker kept.
- **R-BUILD-6** [P1] The build sets per-language notebook metadata needed by the
  readers: Colab's `metadata.colab.name`, and the language tag in a place that
  the course's Quarto profile and the RTL handling can read (R-RTL-1).
- **R-BUILD-7** [P1] The build never executes code. Executing is the course's
  job (`run_notebooks.py`, `stage_site.py`), on the generated copies, exactly as
  for English.

## 9. Configuration

The tool is generic; the course supplies a configuration file (TOML, read with
the standard library's `tomllib`). For this course it lives at `i18n/config.toml`
(**OPEN**, D-5).

- **R-CFG-1** [P1] Sources: globs of English notebooks, and globs to exclude.
- **R-CFG-2** [P1] Languages: for each, the tag used in files (`zh-Hans`, `ar`,
  `en-x-brainrot`), the gettext locale name if different (`en@brainrot`), the
  output folder, the database folder, the script direction (`ltr`/`rtl`), the
  fallback mark, and the Quarto `lang` value (for brain-rot, `en`).
  Naming rule used in every document: the **tag** names the language in
  commands (`LANG=zh-Hans`, `--lang zh-Hans`) and in the database folder
  (`i18n/zh-Hans/`); a short **suffix** (`zh`, `ar`, `brainrot`) names
  everything built for it: `notebooks-zh/`, `_quarto-zh.yml` (profile `zh`),
  `.build/site-zh/` and `_site-zh/`.
- **R-CFG-3** [P1] Masking: placeholder delimiters; which inline HTML tags are
  masked; the hover-hint pattern; skip patterns for whole blocks and whole lines
  (the copyright line, coin headings).
- **R-CFG-4** [P1] Markers: for each, a regular expression for the English
  form, whether it is pinned to the start of the segment, and per language
  either "keep English" or a fixed translated form.
- **R-CFG-5** [P1] Skip rules: cell ids to copy through (`nav-top`,
  `nav-bottom`), cells whose first line matches a pattern, and author-placed
  comments `<!-- i18n:skip -->`, `<!-- i18n:skip-start -->` /
  `<!-- i18n:skip-end -->` and `<!-- i18n:comment: ... -->`, borrowed from
  mdbook-i18n-helpers (Apache-2.0). These comments are themselves masked
  (R-MASK-7) and kept in the output.
- **R-CFG-6** [P3] Code: the call-site allowlist, the denylist and the
  name pattern of R-CODE-5 to R-CODE-7.
- **R-CFG-7** [P1] Hooks: the project may name a Python function to run on each
  generated notebook after the build (for this course: write the translated
  navigation strip). The hook gets the notebook, the language and the list of
  generated paths; it may not change cells other than the ones the configuration
  marks as generated.
- **R-CFG-8** [P1] An unknown key in the configuration is an error, with the
  file and key named.

## 10. Checks

- **R-CHK-1** [P1] `check` exits non-zero if anything below fails, and prints
  one line per problem with the notebook, cell id, key and language. It is wired
  into the course as `make check-i18n` (scratch item (84)).
- **R-CHK-2** [P1] Placeholders: every non-empty translation passes R-MASK-11;
  emphasis counts match (R-MASK-13); a translation is not empty when its state
  is translated.
- **R-CHK-3** [P1] Up to date: every generated notebook equals what `build`
  would write now (rebuild in memory and compare bytes, like `check-static`
  does for the explorer); every database file equals what `merge` would write
  (no segment missing, no stale key); templates up to date if committed.
- **R-CHK-4** [P1] Structure: every generated notebook has the same cell ids,
  types and order as its English source (R-IO-3), the same code (phase 1) or the
  same code tokens apart from comments and strings (R-CODE-10), and no outputs
  (R-IO-4).
- **R-CHK-5** [P1] The course's own checks run on the generated copies:
  `check_clean.py`, `check_latex.mjs`, `check_coins.py`, `check_your_turn.py`,
  given the folder (and, for marker phrases, the language's forms from the
  configuration). This needs those tools to accept a folder or a list of files;
  today they read `notebooks/` only.
- **R-CHK-6** [P1] Nothing internal is published: no generated notebook and no
  database entry names `inputs/` or `docs/` (AGENTS.md map).
- **R-CHK-7** [P1] Counts of new and fuzzy segments are reported, and are
  *not* failures by default; a release mode (`check --release`) makes them
  failures for the languages the configuration marks as released (D-6, D-16).
- **R-CHK-8** [P2] Glossary warnings (R-GLOSS-2).
- **R-CHK-9** [P1] The checks run in a few seconds on the whole course (no
  kernel, no browser), so that `check-i18n` can join `make check` (D-16).
  Executing the generated notebooks is a separate, slower target.

## 11. Right to left (Arabic) and CJK (Chinese)

Arabic is in the first set so that right-to-left problems are found early
(scratch item (93)); Chinese tests a script without spaces and with its own
punctuation (scratch item (92)).

- **R-RTL-1** [P1] For a right-to-left language, every generated markdown cell
  reads right to left in Jupyter, Colab and the Quarto site, and math, code,
  numbers and vectors read left to right inside it. The mechanism is chosen in a
  spike (execution plan, step 0.3): candidates are an HTML wrapper
  `<div dir="rtl" lang="ar">` per cell for Jupyter and Colab plus Quarto's
  `dir: rtl` for the site; and Unicode isolates (LRI U+2066 ... PDI U+2069)
  around each restored math and code placeholder.
- **R-RTL-2** [P1] Vectors keep their left-to-right order: `[9, 3, 8, 1, 5]` is
  never reversed, in math or in a table of slot names. Table column order
  follows the page direction on the site (a browser decides), and the slot
  order inside `[...]` stays left to right.
- **R-RTL-3** [P1] The review UI edits right-to-left text with `dir="rtl"` and
  shows placeholders as left-to-right chips (R-UI-5).
- **R-RTL-4** [P1] Digits: Western digits (0-9) in prose, the same as in math,
  unless the user decides otherwise (D-13).
- **R-RTL-5** [P2] Arabic inside `\text{}`: KaTeX 0.19.1 with `strict: "error"`
  (what `check_latex.mjs` uses) **rejects** Arabic letters in `\text{}`
  ("Unrecognized Unicode character", checked 2026-11-20); Chinese passes. So for
  Arabic, `\text{}` sub-segments need a decision (D-13): keep English words in
  math, move the words to prose in the English source (the lint of D-19), or
  check the Arabic copies with a relaxed strictness for that one rule.
- **R-RTL-6** [P3] Plots: Arabic in matplotlib is shaped with arabic-reshaper
  (MIT) and reordered with python-bidi (LGPL-3.0, verified 2026-11-20; a
  dependency, not copied code, and only after the user agrees, rule 10), through
  one small private helper in vecdraw (rule 4: not in `__init__.py`'s drawing
  code).
- **R-RTL-7** [P3] PDFs: Arabic with LuaLaTeX and babel (or polyglossia) and an
  Arabic font with an open license (SIL OFL); verified by building one PDF.
- **R-CJK-1** [P1] Translations of a paragraph are stored and written as one
  line: CommonMark turns a soft line break into a space, which is wrong between
  Chinese characters.
- **R-CJK-2** [P1] Spacing and punctuation around inline math and code in
  Chinese follow a rule the user picks (D-14); the checker can enforce it.
- **R-CJK-3** [P1] Emphasis next to CJK punctuation can fail CommonMark's
  flanking rules (`**“词”**。` may not render bold). The checker renders each
  translated segment (with `markdown-it-py`) and fails when the number of
  emphasis spans differs from the English.
- **R-CJK-4** [P3] Plots: matplotlib needs a CJK font (for example Noto Sans CJK,
  SIL OFL) set in `rcParams`, in Colab too; PDFs need a CJK font with LuaLaTeX
  (`luatexja` or `ctex`).
- **R-CJK-5** [P1] Chinese inside `\text{}` passes KaTeX's strict mode (checked
  2026-11-20, KaTeX 0.19.1); the site needs a font that has the characters.

## 12. Review web UI

The user wants to step through every new and stale segment after a run of
English edits, see what changed, and write or fix the translation in a browser
(scratch items (94) to (97)).

- **R-UI-1** [P1] A local web server, started by one command
  (`make i18n-review LANG=zh-Hans`), listening on 127.0.0.1 only, with a random
  token in the URL it prints, so other users on the machine and other sites in
  the browser cannot write to it.
- **R-UI-2** [P1] A queue: by default every **new** and **fuzzy** segment of the
  chosen language, in notebook and cell order; filters for notebook, state,
  and text search; a count of what is left; and an information-only filter
  for segments whose placeholder contents changed (R-FP-4).
- **R-UI-3** [P1] For a fuzzy segment, the UI shows the previous English, the
  current English and a word-level diff between them, next to the old
  translation.
- **R-UI-4** [P1] The English is shown rendered: Markdown, KaTeX math (the
  same KaTeX version as the course), code spans, and hover-hint notes.
- **R-UI-5** [P1] In the editor, placeholders are read-only chips that show what
  they stand for (the math rendered, the code, the link target); they can be
  moved but not edited or deleted; a missing chip can be put back with one
  click or key.
- **R-UI-6** [P1] Context: the part heading, the segments before and after
  (English and translation), the cell rendered whole, and a link that opens the
  English notebook at that cell (in Jupyter locally, or the Colab link).
- **R-UI-7** [P1] Saving runs the placeholder check (R-CHK-2) first and refuses
  to save a broken translation, saying which placeholder is wrong. Saving clears
  the fuzzy flag; "keep" accepts the old translation for the new English
  without editing it (the common case after a small English fix).
- **R-UI-8** [P1] When the same English occurs in several places, the UI offers
  to apply a translation to all of them.
- **R-UI-9** [P1] Glossary terms in the English are highlighted with their
  approved translation (hint only, never the only place a term is said).
- **R-UI-10** [P1] Right-to-left editing (R-RTL-3); the editor font has the
  language's glyphs.
- **R-UI-11** [P1] Writes go to the same database files through the adapter
  (R-DB-6), keep their layout (R-DB-5), and refuse to overwrite a file that
  changed on disk since it was read (another editor, a `git pull`), saying so.
- **R-UI-12** [P1] Keyboard first: next, previous, save, keep, copy English,
  insert chip, all without the mouse.
- **R-UI-13** [P1] The database stays openable in Poedit, Weblate and other PO
  tools (if D-1 is PO), so the own UI is never the only way to translate.
- **R-UI-14** [P2] A preview of the whole translated cell, built the way the
  builder builds it, including the fallback marks.
- **R-UI-15** [P2] The UI's own text is in English first; it may be translated
  later. It is internal (never published), like `docs/`.

## 13. Anchors across versions

- **R-ANCH-1** [P1] Cell ids are the same in every version (R-IO-3), so a cell
  can be found in each language by its id.
- **R-ANCH-2** [P4] The site build adds an anchor per cell, and links "this
  spot in another version" (scratch item (91)), in every language's site.

## 14. Licensing and borrowing

- **R-LIC-1** [P1] The tool's code is under Prosperity 3.0.0, like the rest of the
  repository's code. The databases, glossaries and generated notebooks are lesson
  text under CC BY-NC-SA 4.0.
- **R-LIC-2** [P1] Ideas and permissively licensed code (MIT, BSD, Apache-2.0)
  may be copied in, with their notice in a `THIRD_PARTY_NOTICES.md` in
  `notebook-i18n/` and in the commit message (AGENTS.md rule 10). Copyleft code
  (GPL, LGPL) is never copied in without asking; running a GPL program as a
  separate service (Weblate) or depending on an LGPL library (python-bidi) is
  asked about first too.
- **R-LIC-3** [P1] Every new dependency is pinned in the package's
  `pyproject.toml` (and, if the course needs it at run time, in
  `requirements.txt`), and its license is recorded before it is added.
- **R-LIC-4** [P1] Every new file carries the copyright notice and license line
  (AGENTS.md rule 7); `tools/copyright.py` learns the new file types (`.po`,
  `.pot`) and folders.
- **R-LIC-5** [P1] How translators are credited, and under which terms outside
  translators contribute, is **OPEN** (D-17).

## 15. Quality

- **R-TEST-1** [P1] Round trip: for every English notebook, extracting and then
  building with an empty database gives the English notebook back exactly
  (apart from the fallback marks, which a test option turns off).
- **R-TEST-2** [P1] Every check fails when it should (the course's rule for
  `tools/tests/`): one failing fixture per check.
- **R-TEST-3** [P1] The masker is tested on every construct in section 4, on
  every notebook of the course, and on the tricky cases listed in `design.md`.
- **R-TEST-4** [P1] The tool runs with the repository's Python
  (`.venv/bin/python`) and needs no network.
- **R-ERR-1** [P1] Errors name the file, the cell id and the key, say what is
  wrong in one sentence, and say what to do. The tool never writes a partial
  file: it writes to a temporary file and renames it.
- **R-SEC-1** [P1] The review server is a new local attack surface: it is
  recorded in `SECURITY.md` as a finding with its mitigations (R-UI-1) when it
  is built.
