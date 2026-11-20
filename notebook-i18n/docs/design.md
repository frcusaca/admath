<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-i18n: design (2026-11-20)

How `notebook-i18n` is built to meet `specification.md` (requirements R-...)
and the use cases in `usecases.md` (UC-...). The order of work is in
`execution-plan.md`. Decisions still open are named D-n, as listed there.

## 1. Shape of the solution

Two parts, kept apart on purpose (R-SCOPE-3):

1. **The generic tool**, a Python package in `notebook-i18n/` (distribution
   name `notebook-i18n`, import name `notebook_i18n`; the name is **OPEN**, D-2).
   It knows notebooks, Markdown, math delimiters, Python code, PO files and a
   configuration format. It knows nothing about Mastery Coins, `vecdraw`,
   Quarto or this repository's folders.
2. **The course's wiring**: a configuration file and translation data in a
   top-level `i18n/` folder, a thin course script `tools/i18n.py`, a hook for the
   navigation strip, `make` targets, Quarto overlay profiles per language, and
   small changes to existing tools so they accept other folders.

```
                      +--------------------------- notebook-i18n (generic) ---------------------------+
 notebooks/*.ipynb -->| extractor --> masker --> segmenter --> segments --+                            |
 (English, truth)     |                                                    |                           |
 i18n/config.toml --->| config                                             v                           |
                      |                                  database adapter (PO via polib) <--> i18n/<lang>/*.po
                      |                                        ^      |                                |
                      |                       merger ----------+      +--> builder --> generated notebooks
                      |                                                |               notebooks-<suffix>/
                      |                       checker <----------------+-- review server <--> browser client
                      +------------------------------------------------------------------------------+
                                 ^                                   |
 tools/i18n.py (course) ---------+   hooks: nav strip                 v
 Makefile targets                    course checks on copies     stage_site.py --lang --> Quarto overlay profile
                                                                     --> _site-<suffix>/
```

## 2. Components

### 2.1 Configuration (`config.py`)

Reads the TOML file (standard library `tomllib`) into frozen dataclasses and
rejects unknown keys (R-CFG-8). For this course, `i18n/config.toml`
(location **OPEN**, D-5). A sketch:

```toml
[sources]
include = ["notebooks/[0-9]*_*.ipynb"]
exclude = ["notebooks/*teacher*.ipynb"]          # D-7: teacher guides later?

[database]
format = "po"                                     # D-1
folder = "i18n/{lang}"
templates = "i18n/templates"                      # D-9: committed
header = ["Copyright © 2026-present CAehi.us", "SPDX-License-Identifier: CC-BY-NC-SA-4.0"]

[placeholders]
open = "⟦"                                        # D-3
close = "⟧"

[mask]
inline_html = ["br", "small", "sup", "sub", "b", "i"]
hover_hint = '<span title="([^"]*)"([^>]*)>(.*?)</span>'
skip_lines = ['^<small>Copyright .*</small>$', '^#### M \d+\.\d+\.\d+\s*$']
skip_cell_ids = ["nav-top", "nav-bottom"]

[[marker]]
name = "your-turn"
english = '\*\*Your turn[.!:]?\*\*'
pinned = "start"
[[marker]]
name = "coin-id"
english = 'M \d+\.\d+\.\d+'
[[marker]]
name = "setup"
english = '\*\*Setup\.\*\*'
pinned = "start"

[code]                                            # phases 2 and 3
comments = true
skip_cells_starting = ["# Setup: this cell gets the vecdraw library."]
shown_calls = ["print:*", "plt.text:2", "*.set_title:0", "*.set_xlabel:0", "*.set_ylabel:0", "draw_*:label", "draw_path:labels"]
never = ["label_at", 'print:"All \d+ checks passed\."']
name_pattern = '^[a-z](\s*[-+]\s*[a-z])*$'

[hooks]
after_build = "tools/i18n_hooks.py:write_navigation"

[languages.zh-Hans]
output = "notebooks-zh"
direction = "ltr"
quarto_lang = "zh-Hans"
fallback_mark = "（英文）"
markers = { your-turn = "**轮到你了。**", setup = "**准备。**" }   # D-4

[languages.ar]
output = "notebooks-ar"
direction = "rtl"
quarto_lang = "ar"
fallback_mark = "(بالإنجليزية)"

[languages.en-x-brainrot]
locale = "en@brainrot"
output = "notebooks-brainrot"
direction = "ltr"
quarto_lang = "en"
markers = { your-turn = "keep", setup = "keep" }
```

The Arabic and Chinese strings above are placeholders for the translator to set,
not approved text.

### 2.2 Notebook I/O (`notebook.py`)

Loads and saves notebooks exactly like `tools/nbutil.py` (indent 1,
`ensure_ascii=False`, final newline; R-IO-6), checks nbformat 4.5+ and unique
cell ids (R-SCOPE-4). It copies these few lines rather than importing `nbutil`,
because the package must not depend on the course.

### 2.3 Masker (`mask.py`)

Turns a piece of Markdown into a `Masked` value: text with placeholders, and the
list of what each placeholder stands for. Order of passes (R-MASK-3):

1. code spans (backtick runs, as `check_latex.mjs`);
2. `$$...$$`, then `$...$` on one line, skipping `\$` (R-MASK-14);
3. HTML comments (R-MASK-7);
4. hover hints (the configured pattern, the same one `stage_site.py` uses):
   paired placeholder around the words, the note set aside as a sub-segment
   (R-MASK-8);
5. other inline HTML tags and entities (`&emsp;`) from the configured list;
6. links and images (`[text](url "title")`, `![alt](src)`, autolinks), with a
   small CommonMark-compatible scanner (balanced brackets, no space between `]`
   and `(`); the text stays inside a paired placeholder (R-MASK-6);
7. configured markers (R-MASK-10);
8. table cell boundaries in a table-row segment (`⟦t⟧`).

Unmasking is the reverse, taking every placeholder's content from the *current*
English (R-MASK-12). In phase 2 the math pass also parses `\text{...}` with
brace counting and turns each into a nested sub-segment (R-MASK-4).

**Guard.** For every English segment, the masker checks that unmasking its own
masked text gives the original back, and the segmenter checks that
markdown-it-py renders the original cell and the rebuilt cell to the same HTML.
A failure is a bug report with the cell id, never a silent change (R-TEST-1).

Tricky cases with their own tests: `$` inside a code span; a code span inside a
link's text; `[strength, stealth, ...]` followed by `(` (a link by accident, see
AGENTS.md); `\$5`; a `|` inside table-row math (check-latex already forbids it);
`**Your turn.**` followed by a code span; an HTML comment as the first line;
a hover hint whose words contain math; nested emphasis around math.

### 2.4 Segmenter (`segment.py`)

Splits a markdown cell into block segments with markdown-it-py (MIT; tables
enabled), using each block token's line map (R-SEG-1, R-SEG-2):

- Before parsing, multi-line display math and code spans are replaced by
  one-line tokens so that a `-` or `#` inside math cannot start a list or a
  heading; a line-offset table maps positions back.
- Each paragraph, heading, list item's own paragraph, block-quote paragraph and
  table row becomes a segment; everything else, and every line between them,
  becomes literal text in a **cell template** (below).
- For each segment the segmenter records the container prefix of each line
  (`- `, `1. `, `> `, `#### `, indentation) so that the builder can write the
  translation back with the first line's prefix, as one line (R-CJK-1).
- Author comments `<!-- i18n:skip -->`, `<!-- i18n:skip-start -->`,
  `<!-- i18n:skip-end -->` and `<!-- i18n:comment: ... -->` are honoured as in
  mdbook-i18n-helpers (R-CFG-5).
- A segment with no letters left after masking is literal (R-SEG-3).
- Each segment gets context: the nearest heading above it (in the cell, or in
  an earlier cell), for the review UI and the PO comments.

### 2.5 Code text (`code_text.py`, phases 2 and 3)

- Comments: `tokenize.generate_tokens` on the cell with its magic lines
  (`%...`, `%%...`, `!...`) set aside; runs of full-line comments at the same
  indent become one segment; end-of-line comments their own (R-CODE-2). The
  template keeps `#`, the spaces before it, and the code around it.
- Shown strings (phase 3): `ast.parse`, then a visitor that matches `Call`
  nodes against the configured call-site patterns; for each matching string
  `Constant` or `JoinedStr`, the source span (`lineno`, `col_offset`,
  `end_col_offset`) and the quote style are recorded; f-string fields are masked
  (R-CODE-5 to R-CODE-7).
- Rebuild check (R-CODE-10): the rebuilt cell's token stream, without comments
  and string contents, equals the English one; the cell still parses.

### 2.6 Keys and fingerprints (`keys.py`)

`key = f"{stem}/{cell_id}/{index}"`, with sub-segment suffixes `t<n>`, `h<n>`,
`c<n>`, `s<n>` (R-KEY-1). `fp = sha256(normalize(masked))[:12]` (R-FP-1, R-FP-2);
`ph_fp` is the same over the placeholder contents (R-FP-4).

### 2.7 Database adapter (`db/`)

One small interface, so that PO and YAML can both exist (R-DB-6):

```python
class Store:
    def load(self, lang, stem) -> Catalog: ...
    def save(self, lang, stem, catalog) -> None: ...     # atomic: temp file, then rename
    def mtime_token(self, lang, stem) -> str: ...        # for the review server (R-UI-11)
```

`db/po.py` maps an `Entry` to a `polib.POEntry` (R-DB-3):

```
#. Part 0.0: What is a vector?
#. ⟦m1⟧ = $[9, 3, 8, 1, 5]$
#. fp 3fa2c19e07bd  ph 91c0aa1e5d42
#: notebooks/00_vectors_and_inner_product.ipynb:1cb1c85c
#, fuzzy
#| msgctxt "00_vectors_and_inner_product/1cb1c85c/4"
#| msgid "The five slots mean [strength, stealth, armor, magic, luck], in that order."
msgctxt "00_vectors_and_inner_product/1cb1c85c/4"
msgid "The five slots mean [strength, stealth, armor, magic, luck], in that order. Now you know ..."
msgstr "这五个位置依次表示 [力量, 潜行, 护甲, 魔法, 运气]。……"
```

(The Chinese is an illustration, not an approved translation.) Files are written
with `wrapwidth` set so that no line is wrapped (R-DB-5), entries in English
order, obsolete entries last. The header comment lines carry the copyright and
license (R-DB-4). A YAML adapter, if D-1 goes that way, stores the same fields
under the same keys.

### 2.8 Merger (`merge.py`)

Implements R-MERGE-2 in passes over one notebook's catalog, in the spirit of
`msgmerge` (whose code is GPL and is *not* copied; only the documented
behaviour):

```
for each English segment s (in order):
    1. exact: an entry with the same masked text in the same cell      -> keep state, rekey
    2. same key, different text                                          -> fuzzy, previous = old
    3. exact text in another cell or notebook (moved)                    -> copy entry, rekey
    4. similar (difflib ratio >= threshold, same placeholder kinds),
       among this cell's left-overs                                      -> fuzzy, previous = old
    5. none                                                              -> new
left-over entries                                                        -> obsolete (#~)
```

Pass 3 looks across every notebook of the language, so a cell moved between
modules keeps its translation (UC-5). The merger never edits `msgstr` (R-MERGE-4)
and prints a per-notebook summary (R-MERGE-5).

### 2.9 Builder (`build.py`)

For each English notebook and language:

1. deep-copy the English notebook; clear outputs and counts (R-IO-4);
2. for each markdown cell, fill its template: a translated segment is unmasked
   with the current English placeholder contents; a new, fuzzy, draft or broken
   one falls back to the English with the language's mark (R-BUILD-3) or, with
   `--strict`, stops (R-BUILD-4);
3. for a right-to-left language, apply the direction treatment chosen in
   spike 0.3 (R-RTL-1): a `<div dir="rtl" lang="ar">` wrapper with blank lines
   inside, and/or LRI/PDI isolates around restored math and code;
4. phases 2 and 3: rebuild code cells from their code templates;
5. set metadata: `notebook_i18n = {lang, source, tool_version}`,
   `colab.name` (R-IO-5, R-BUILD-6);
6. run the configured `after_build` hook (for this course, write the
   navigation strip pointing at the neighbouring copies, R-BUILD-5, R-CFG-7);
7. save atomically (R-ERR-1).

The builder never executes code (R-BUILD-7).

### 2.10 Checker (`check.py`)

The tool's own checks (R-CHK-2 to R-CHK-4, R-CHK-6 to R-CHK-8), all without a
kernel or a browser (R-CHK-9):

| Check | How |
| --- | --- |
| placeholders | parse every `msgstr`, compare the multiset of placeholders and the nesting of pairs with `msgid`; pinned markers first |
| emphasis | render English and translation with markdown-it-py, count `strong`/`em` tokens |
| database up to date | run extract and merge in memory, compare with the files |
| copies up to date | run the builder in memory, compare bytes with the committed copies |
| structure | cell ids, types and order; code equal (P1) or token-equal (P2+) |
| internal paths | no `inputs/` or `docs/` in any generated text or `msgstr` |
| counts | new, fuzzy, draft per language; failures only with `--release` |
| glossary (P2) | warnings |

The course's own checks are run by the course wrapper (section 6), not by the
tool, because they are course code.

### 2.11 Review server and browser client (`review/`)

A small local web application (R-UI-1 to R-UI-15). Section 7 explains why it is
our own and not Weblate.

```
browser (127.0.0.1:PORT/?token=...)               review server (Python stdlib)
+-----------------------------------+             +------------------------------------+
| queue: 37 left  [new] [fuzzy] ... |  GET /api/queue?lang=ar&state=fuzzy             |
| English (rendered, KaTeX)         | <---------- | Store.load -> merge view -> list    |
| previous English  + word diff     |  GET /api/segment/<key>                          |
| context: part heading, neighbours |             | masked text, placeholders rendered, |
| editor (dir=rtl), chips (ltr)     |             | previous, difflib word diff, context|
| [save] [keep] [next]  glossary    |  POST /api/segment/<key> {text, action, token}   |
+-----------------------------------+ ----------> | placeholder check -> Store.save     |
                                                  | (refuse if mtime token changed)      |
                                                  +------------------------------------+
```

- **Server:** Python standard library only (`http.server.ThreadingHTTPServer`,
  `json`, `difflib`), so it adds no dependency. It binds to 127.0.0.1, prints a
  URL with a random token, and refuses requests without it or with a foreign
  `Origin` (R-UI-1, R-SEC-1). It reads and writes through the same `Store` and
  runs the same placeholder check as the checker (R-UI-7, R-UI-11), so the UI
  can never save what `check-i18n` would reject.
- **Client:** one HTML page and one plain ES-module JavaScript file, no
  framework and no build step. KaTeX (MIT) comes from the project's
  `node_modules` (path in the configuration), served read-only. The editor is a
  `contenteditable` element whose placeholders are
  `<span contenteditable="false" dir="ltr" data-ph="m1">` chips with the math
  rendered inside; the client serializes the editor back to text with tokens.
  Keyboard shortcuts for next, previous, save, keep, copy English, insert chip
  (R-UI-12). For an RTL language the editor has `dir="rtl"` and `lang` set
  (R-UI-10).
- **"Apply to all":** the server finds other entries with the same `msgid` and
  offers them (R-UI-8).
- A browser test (Playwright, with the installed Chrome the repository already
  uses) checks that chips cannot be edited or lost and that RTL is set.

### 2.12 Glossary (`glossary.py`)

Loads `i18n/<lang>/glossary.po` (msgid term, msgstr translation, `#.` notes,
flags `keep` and, for alt registers, `stage-1`, `stage-2`, ...). Used by the
review UI's hints and by the glossary warnings (R-GLOSS-1 to R-GLOSS-4).

### 2.13 Command line (`__main__.py`)

```
python -m notebook_i18n --config i18n/config.toml extract [--lang L]
python -m notebook_i18n ... build [--lang L] [--strict]
python -m notebook_i18n ... check [--lang L] [--release]
python -m notebook_i18n ... review --lang L [--port N]
python -m notebook_i18n ... stats [--lang L]
python -m notebook_i18n ... purge --lang L        # drop obsolete entries
```

## 3. Key data structures

```python
@dataclass(frozen=True)
class Placeholder:
    kind: str            # "m", "c", "a", "i", "h", "x", "k", "t"
    n: int               # 1, 2, ... in order of appearance (0 for "t")
    original: str        # the English text it stands for
    paired: bool         # a, i, h wrap translatable text

@dataclass(frozen=True)
class Segment:
    key: str             # "00_vectors_and_inner_product/1cb1c85c/4"
    notebook: str        # file stem
    cell_id: str
    index: int           # position in the cell, from 0
    block: str           # "paragraph", "heading", "list_item", "quote", "table_row", "comment", "string", "text", "hint"
    masked: str          # what the translator sees
    placeholders: tuple[Placeholder, ...]
    fp: str
    ph_fp: str
    context: str         # nearest heading, for the UI and #. comments
    parent: str | None   # for sub-segments

@dataclass
class CellTemplate:
    cell_id: str
    pieces: list[str | Slot]    # literal English text, and slots to fill

@dataclass(frozen=True)
class Slot:
    key: str
    first_prefix: str     # "- ", "#### ", "> ", "" ...
    trailing: str         # the line end and anything after the block

@dataclass
class Entry:              # one database entry
    key: str
    source: str           # masked English it was made from
    translation: str
    state: str            # "new" | "translated" | "fuzzy" | "draft" | "obsolete"
    previous_source: str | None
    previous_key: str | None
    comments: list[str]
    refs: list[str]
    fp: str
    ph_fp: str
```

## 4. Data flow per command

**extract** (UC-1, UC-3 to UC-7):
`config -> English notebooks -> notebook I/O -> segmenter (+ masker) ->
Segments -> templates (.pot) -> for each language: Store.load -> merger ->
Store.save -> summary`.

**build** (UC-2, UC-8):
`English notebooks -> segmenter -> CellTemplates; Store.load -> Entries ->
builder (fill slots, unmask with current English, fallback, RTL) -> hook ->
notebooks-<suffix>/*.ipynb`.

**check** (UC-9, UC-13):
`extract and build in memory -> compare with files; placeholder, emphasis,
structure and path checks over the Entries and the copies -> report`.

**review** (UC-3, UC-9): `Store <-> server <-> client`, as in 2.11.

## 5. Handling edits: what changes when

| English change | Effect on database | Effect on copies | Use case |
| --- | --- | --- | --- |
| math or code inside a segment | none (fingerprint unchanged); `ph_fp` differs, shown as information | new math everywhere at next build | UC-4 |
| wording of a paragraph | that entry fuzzy, with previous | English with mark until reviewed | UC-3 |
| a paragraph inserted | new entry; keys after it shift, translations kept by text match | the new paragraph in English | UC-5 |
| a cell moved or split | entries matched by text, rekeyed | same translations in the new place | UC-5 |
| a cell deleted | entries obsolete | cell gone | UC-5 |
| a coin added or renumbered | problem text new; ids masked, headings copied | new coin in place | UC-7 |
| `\text{}` word changed (P2) | only that sub-segment fuzzy | | UC-6 |
| a comment in code changed (P2) | that comment fuzzy | | |

## 6. How it plugs into the course

### 6.1 Files and folders

| Path | What | License line |
| --- | --- | --- |
| `notebook-i18n/` | the generic package: `pyproject.toml`, `src/notebook_i18n/`, `tests/`, `THIRD_PARTY_NOTICES.md`, `README.md`, `docs/` | Prosperity 3.0.0 |
| `i18n/config.toml` | the course's configuration | Prosperity 3.0.0 |
| `i18n/templates/*.pot` | English segments (if committed, D-9) | CC BY-NC-SA 4.0 |
| `i18n/<lang>/*.po`, `i18n/<lang>/glossary.po` | translations and glossaries | CC BY-NC-SA 4.0 |
| `notebooks-zh/`, `notebooks-ar/`, `notebooks-brainrot/` | generated, committed copies (D-5) | CC BY-NC-SA 4.0, like `notebooks/` |
| `tools/i18n.py` | the course wrapper: runs the tool with `i18n/config.toml`, then the course's checks on each generated folder | Prosperity 3.0.0 |
| `tools/i18n_hooks.py` | `write_navigation()`: the translated `<<` / `>>` strip, built with `sync_setup.nav_html` | Prosperity 3.0.0 |
| `_quarto-zh.yml`, `_quarto-ar.yml`, `_quarto-brainrot.yml` | Quarto overlay profiles | Prosperity 3.0.0 (as the other profiles) |

An alternative that keeps the top level smaller is to put the copies under
`i18n/<lang>/notebooks/`. Colab links get longer but still work. Part of D-5.

### 6.2 Make targets

| Target | Does | In `make check`? |
| --- | --- | --- |
| `i18n-extract` | extract and merge every language | no (it writes) |
| `i18n-build` | write every generated copy (`LANG=` for one) | no (it writes) |
| `i18n-review` | start the review server; needs `LANG=` | no |
| `i18n-purge` | drop obsolete entries; needs `LANG=` | no |
| `i18n-stats` | counts per language and notebook | no |
| `check-i18n` | the tool's checks, then `check_clean`, `check_latex`, `check_coins`, `check_your_turn` on each generated folder | yes, after `check-your-turn` (D-16) |
| `check-i18n-full` | execute every generated notebook with `run_notebooks.py` | later, once P1 is stable |
| `site-i18n` | stage and render each language's site (`LANG=` for one) | later (`make site` stays English only) |

`make colab` gains an optional `LANG=`. Every new target is listed in AGENTS.md
"Commands" (`check-agents` fails otherwise).

### 6.3 Changes to existing tools

All small, and each in its own commit (rule 8):

- `tools/nbutil.py`: `notebooks_in(folder)` and student/teacher variants that
  take a folder; the existing functions keep their behaviour.
- `tools/check_clean.py`, `tools/check_coins.py`, `tools/check_your_turn.py`:
  accept a folder (default `notebooks/`). `check_your_turn.py` and
  `check_coins.py` accept the marker forms of a language (from
  `i18n/config.toml`, passed by `tools/i18n.py`) if D-4 translates markers.
  `check_latex.mjs` already takes file arguments; for Arabic it may need a
  per-file strictness option (D-13).
- `tools/sync_setup.py`: `chapter_neighbours(folder)` and a Colab link builder
  that takes the folder, so the hook can reuse `nav_html` for the copies.
  `--check` stays English-only; the copies are covered by `check-i18n`.
- `tools/run_notebooks.py`: run each notebook from its own folder (today it uses
  `notebooks/` as the working directory for all).
- `tools/stage_site.py`: `--lang L` stages into `.build/site-<suffix>/`, copying
  `notebooks-<suffix>/*.ipynb` into the stage's `notebooks/` so that every
  profile glob and relative path works unchanged; the nav rewrite and hover
  footnotes run as today. The English path is untouched.
- `tools/bundle_colab.py`: `--lang L`.
- `tools/copyright.py`: new kinds `.po`/`.pot` (`#` comment lines) and rules:
  `notebooks-*/` like `notebooks/`, `i18n/**/*.po` with the lessons' license,
  `i18n/config.toml` with the code license.
- `tools/check_gitignore.py`: junk `_site-zh/`, `.build/site-zh/`; source
  `i18n/zh-Hans/00_x.po`, `notebooks-zh/00_x.ipynb`,
  `notebook-i18n/src/notebook_i18n/x.py`. `.gitignore` gets `_site-*/` only if
  that does not hide a source path (the check decides).
- `explorer/e2e-site/site.spec.ts`: the guard that nothing from `docs/` or
  `inputs/` is published runs on each language's site, plus: no `⟦` on any page,
  `dir="rtl"` on Arabic pages.
- `requirements-dev.txt`: `-e notebook-i18n` (editable install), and its pinned
  dependencies (`polib`, `markdown-it-py`) in `notebook-i18n/pyproject.toml`.
  The kids' `requirements.txt` does not change in phases 1 and 2.
- `AGENTS.md`: map rows for `i18n/`, `notebooks-*/`, `tools/i18n.py`,
  `tools/i18n_hooks.py`, the overlay profiles; "Commands"; "How the pieces
  connect" (English -> database -> copies -> sites); the status line in "Other
  versions of the lessons (i18n)"; "Where to make common changes" (add a
  language); Gotchas as they are learned. `maintainer.readme.md`: how to add a
  language and run a review.
- `SECURITY.md`: a finding for the local review server (R-SEC-1).

### 6.4 Quarto, per language

Each language gets an overlay profile, used together with the student profile:
`quarto render --profile student,zh --to html` in `.build/site-zh/`. The
overlay sets `project.output-dir: _site-zh`, `lang`, the site title, and for
Arabic `dir: rtl` (Quarto documents `dir` as "the base script direction for the
document (rtl or ltr)", https://quarto.org/docs/reference/formats/html.html).
Lists append across profiles, as AGENTS.md notes, so the overlay holds no file
lists. Whether a later profile's scalar (`output-dir`) overrides an earlier
one's is to be verified in spike 0.4; if not, `stage_site.py --lang` writes the
merged profile into the stage instead. PDFs stay off for a language (`--to
html`) until its fonts work (phase 3). The home page (`index.qmd`) and the
explorer page stay English until phase 4.

babelquarto (MIT) builds one multilingual site with a language switcher from
files named `index.es.qmd`; it is an R package and expects `.qmd`, so we borrow
the idea (a switcher, one output folder per language) but not the tool.

### 6.5 Execution and magics

The generated notebooks run exactly like the English ones: the setup cell is
copied byte for byte, so Colab installs `vecdraw` from `course.toml`'s
repository and locally the cell finds `python/src` from any folder below the
repository root. `%guess_first` and `%%your_turn` are copied (R-CODE-8), and
their messages stay English until phase 4 (a string table in
`vecdraw/_predict.py`, chosen by the notebook's language). Translating
comments does not affect `%%your_turn`'s fingerprint, which ignores comments
(R-CODE-4).

## 7. The review UI: adopt or build?

The survey asked for in scratch item (95), with what each offers for the needs
of item (96):

| Tool | License (checked 2026-11-20) | Runs as | Fuzzy with previous English | Our needs (KaTeX, chips, cell context, RTL, placeholder check) |
| --- | --- | --- | --- | --- |
| Weblate | GPL-3.0 | Django service with PostgreSQL, Redis, Celery; usually Docker | Yes: shows the previous source string and a diff for strings needing editing, from `#|` lines (Weblate docs, gettext format) | Placeholder check configurable by flags; RTL editing; no rendered math, no notebook context; heavy to run for one or two translators |
| Pontoon | BSD-3-Clause | Django service with PostgreSQL, syncs with a VCS repository | Fuzzy is a filter, not a state; its docs show no diff against the previous source (translation workspace docs) | Built around Mozilla's Fluent; same gaps as Weblate |
| Tolgee | Apache-2.0, except `ee/` folders under a separate enterprise license | Kotlin/Spring service with PostgreSQL | PO import and export; built for app strings | Same gaps; the license split needs care before borrowing |
| Pootle | unmaintained | | | not an option |
| Poedit | MIT | desktop editor | Shows fuzzy entries; whether it shows the previous source is to be verified | Good offline fallback for a translator who prefers it; no rendered math |

**Recommendation: build the small review server of 2.11, and keep the database
in PO so that Poedit (and Weblate, if outside translators ever join) still work
without our code (R-UI-13).** Reasons:

1. The things that matter most here are ours: math rendered with the course's
   KaTeX, placeholders as chips that cannot be broken, the part and cell around a
   segment, the vocabulary-fade stage for brain-rot, and the course's
   placeholder rule enforced at save time. None of the servers does all of
   these; adding them means writing Weblate add-ons (GPL) or forking.
2. The translators are few (the user, and one reader per language). Running
   PostgreSQL, Redis and a task queue for that is more to maintain than a
   stdlib server of a few hundred lines.
3. Everything stays local and offline, matching the rest of the build.
4. The PO files stay the interface, so the decision can be revisited: Weblate can
   be pointed at `i18n/` later, as a separate service (which does not put its
   license on our code; ask first, rule 10).

The decision is the user's (D-10).

## 8. Error handling

- Every error is one line: file, cell id, key, language, what is wrong, what to
  run (R-ERR-1). The process exits 1 for check failures, 2 for usage or
  configuration errors.
- Files are written atomically (temp file in the same folder, then
  `os.replace`), so an interrupted run never leaves half a PO file or notebook.
- The builder never writes broken math: a translation that fails the
  placeholder check is treated as fuzzy, with a warning (UC-9).
- The masker's round-trip guard stops the run on a construct it cannot handle,
  naming the cell, instead of guessing (2.3).
- The review server answers errors as JSON with the same messages; it refuses
  stale writes (R-UI-11) and logs to the terminal it was started from.
- Unknown configuration keys, unknown languages, missing output folders and a
  database for a language not in the configuration are errors (R-CFG-8).

## 9. Testing strategy

Tests live in `notebook-i18n/tests/` (pytest), run by a new `make test-i18n`
that joins `make test`. The course's wiring is tested in `tools/tests/`, like
the other tools.

1. **Unit tests** per component: masker (every row of R-MASK-2, every tricky
   case of 2.3), segmenter (each block kind, prefixes, skips), keys and
   fingerprints, PO adapter (round trip of every field, stable layout), merger
   (each pass of R-MERGE-2), builder (fallback, strict, RTL wrapper), code text
   (comments, call sites, f-strings, magics).
2. **Golden fixtures:** small notebooks with an expected `.pot`, `.po` after a
   merge, and expected generated notebook; a change shows as a readable diff.
3. **Edit scenarios** (UC-3 to UC-7): pairs of English notebooks (before, after)
   with a database, and the expected states after merge.
4. **Round trip on the real course** (R-TEST-1): every notebook in `notebooks/`
   extracts and rebuilds to itself with an empty database.
5. **Every check fails when it should** (R-TEST-2): one broken fixture per
   check, as `tools/tests/` does for the course's checks.
6. **Generic-ness:** the whole pipeline runs on a fixture project with a
   different configuration (no coins, other markers, a made-up language), which
   proves nothing course-specific leaked in (R-SCOPE-3).
7. **Review server:** API tests with `http.client` against a server on a free
   port (token, origin, stale write, refused broken save); one Playwright test
   for the client (chips, keyboard, RTL).
8. **Course integration:** `make check-i18n` on the committed copies; the site
   tests per language (UC-8).

## 10. What is borrowed, and from where

| Source | License | What we take | How |
| --- | --- | --- | --- |
| mdbook-i18n-helpers (Google), https://github.com/google/mdbook-i18n-helpers | Apache-2.0 | one message per block and per list item; `i18n:skip`, `i18n:skip-start/end`, `i18n:comment` comments; fuzzy entries fall back to the source at build time; extracting comments and literal strings from code, not code | ideas; if any code is ported (it is Rust, so unlikely), its notice goes in `notebook-i18n/THIRD_PARTY_NOTICES.md` |
| GNU gettext `msgmerge` | GPL-3.0 | the merge behaviour: exact match, fuzzy match with `--previous`, obsolete `#~` entries | documented behaviour only; no code |
| polib, https://github.com/izimobil/polib | MIT | reading and writing PO files | dependency, pinned |
| markdown-it-py | MIT | block parsing with line maps; rendering for the emphasis check | dependency, pinned (license to re-check when pinned) |
| sphinx-intl, https://github.com/sphinx-doc/sphinx-intl | BSD-2-Clause | one folder per language; an `update` step that merges templates into every language; a `stat` command | ideas |
| babelquarto, https://docs.ropensci.org/babelquarto/ | MIT | one output per language, a language switcher | ideas (phase 4 anchors and switcher) |
| Weblate, https://docs.weblate.org/en/latest/formats/gettext.html | GPL-3.0 | showing the previous source and a diff for fuzzy entries; placeholder checks configured by flags | ideas only |
| Pontoon, https://pontoon.mozilla.org/docs/localizer/translation-workspace/ | BSD-3-Clause | queue filters (missing, fuzzy, warnings, errors) | ideas |
| translate-toolkit (`pofilter`) | GPL-3.0 | the kinds of checks a PO linter runs | ideas only, no code |
| KaTeX | MIT | math in the review UI | served from the course's `node_modules` |
| arabic-reshaper, python-bidi | MIT; LGPL-3.0 | Arabic in plots (phase 3) | dependencies, only after the user agrees (D-15) |

Every row that becomes a dependency or copied code is recorded in
`notebook-i18n/THIRD_PARTY_NOTICES.md` and named in the commit message
(AGENTS.md rule 10, R-LIC-2).
