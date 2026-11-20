<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-i18n: use cases (2026-11-20)

Who uses `notebook-i18n`, for what, and how each use is known to work. The
requirements (R-...) are in `specification.md`; the components named here
(extractor, merger, builder, checker, review server) are in `design.md`; the
phases (P1 to P5) are in `execution-plan.md`. Commands are written as the
course's `make` targets planned in `design.md`, section 6.

## Actors

| Actor | Who | What they want |
| --- | --- | --- |
| **Course author** | Whoever edits the English notebooks in `notebooks/` (the user, or an agent working for the user). | To change the English freely, without breaking or silently staling any translation. |
| **Translator / reviewer** | A person who reads the target language (for brain-rot, the user). May be the same person as the author. | To see only what is new or changed, with enough context to translate well, and never to break math or code. |
| **Maintainer** | The person who keeps the build and the tools working (`maintainer.readme.md`). | Clear targets, clear failures, and a small amount of code to keep. |
| **Build / CI** | `make check`, `make site`, and any later CI job. | Deterministic outputs, fast checks, a non-zero exit on every real problem. |
| **Kid reader** | A fifth grader reading a translated notebook in Colab or on the site. | A notebook that reads naturally in their language, runs, and never shows broken math or a half-translated sentence without saying so. |

## UC-1. First extraction of a language

**Actor:** maintainer. **Phase:** P1.
**Preconditions:** the tool is installed in `.venv`; `i18n/config.toml` lists the
language (say `zh-Hans`, output folder `notebooks-zh/`); no database exists for it.

**Main flow.**
1. The maintainer runs `make i18n-extract`.
2. The extractor reads each English notebook in scope, masks and segments its
   markdown cells, and writes one template per notebook
   (`i18n/templates/<stem>.pot`, if templates are committed, D-9).
3. The merger finds no database for `zh-Hans` and creates
   `i18n/zh-Hans/<stem>.po` per notebook, every entry **new**, each file with the
   copyright and CC BY-NC-SA license comment.
4. The tool prints, per notebook, the number of segments and English words
   (about 10,000 words for Module 0).
5. The maintainer runs `make i18n-build`: `notebooks-zh/` gets one notebook per
   English notebook, every segment in English with the fallback mark.
6. `make check-i18n` passes (nothing translated is broken; untranslated is a
   count, not a failure, R-CHK-7).

**Alternatives.**
- 2a. An English notebook has a missing or duplicate cell id: the tool stops,
  naming the notebook, and suggests opening and saving it in Jupyter (which
  adds ids). Nothing is written (R-SCOPE-4, R-ERR-1).
- 2b. The English contains the placeholder delimiters `⟦` or `⟧`: the tool stops,
  naming the cell (R-MASK-1).
- 3a. The language is not in the configuration: error naming the file and the
  missing key (R-CFG-8).

**Acceptance criteria.**
- Running extract twice gives no diff (R-MERGE-1, R-IO-7).
- Building with the empty database and the fallback marks turned off gives
  notebooks identical to the English ones (R-TEST-1).
- `notebooks-zh/` has the same file names, cell ids and code as `notebooks/`
  (R-CHK-4).

## UC-2. Translating Module 0

**Actor:** translator. **Phase:** P1 (prose), P2 (`\text{}` and comments),
P3 (shown strings).
**Preconditions:** UC-1 done for the language; the glossary for the language is
approved (D-11 for brain-rot, scratch item (87)).

**Main flow.**
1. The translator runs `make i18n-review LANG=zh-Hans` and opens the printed
   URL (127.0.0.1, with a token).
2. The queue shows Module 0's new segments in order: the title, the opening
   paragraphs, Part 0.0, ...
3. For each segment the UI shows the English rendered (math by KaTeX), the part
   heading, the segments around it, and glossary hints ("vector → 向量",
   "inner product → 内积").
4. The translator types the translation. Math and code appear as chips
   (`[3, 4]` rendered) that they move into place.
5. On save, the placeholder check runs; the entry becomes **translated**.
6. The translator works through the segments over several sessions. Between
   sessions, the database files are committed (one concern per commit, rule 8).
7. `make i18n-build` and `make check-i18n`; the maintainer opens
   `notebooks-zh/00_vectors_and_inner_product.ipynb` in Jupyter and in Colab,
   and builds the site for the language (UC-8).

**Alternatives.**
- 3a. The same English text appears many times ("**Bronze (1 coin each)**"):
  the UI offers to apply the translation everywhere (R-UI-8).
- 4a. A segment is too hard to translate without changing the English (an
  English word inside math, a pun): the translator leaves it new and adds a
  note; the author decides whether to change the English (see UC-6 and D-19).
- 4b. The translator prefers Poedit: they open `i18n/zh-Hans/00_*.po` in Poedit,
  translate there, and save. `make check-i18n` catches broken placeholders that
  Poedit did not (UC-9).

**Acceptance criteria.**
- Every coin heading `#### M 0.x.y`, every `%%your_turn` and `%guess_first` line,
  every cell id and every math snippet is unchanged in the generated copy
  (R-MASK-9, R-MASK-10, R-CODE-8).
- `check_latex.mjs`, `check_coins.py`, `check_your_turn.py` and `check_clean.py`
  pass on `notebooks-zh/` (R-CHK-5).
- The generated Module 0 executes from top to bottom (`run_notebooks.py` on the
  copy).
- No paragraph in the generated copy contains a soft line break between Chinese
  characters (R-CJK-1); every bold span renders (R-CJK-3).

## UC-3. An English edit makes segments stale; reviewing them in the web UI

**Actors:** course author, then translator. **Phase:** P1.
**Preconditions:** a language has translated segments; the author edits the
English (for example scratch item (62), rewording the definition of a vector).

**Main flow.**
1. The author edits `notebooks/00_*.ipynb`, runs `make strip` and commits the
   English change as usual.
2. `make check-i18n` now fails with "database out of date: run make i18n-extract"
   (R-CHK-3), so the author runs `make i18n-extract`.
3. The merger marks the changed segment **fuzzy**, keeps its old translation,
   and stores the old English as "previous" (R-STATE-3, R-MERGE-2 step 2). It
   prints: "zh-Hans: 1 fuzzy, 0 new; ar: 1 fuzzy; en-x-brainrot: 1 fuzzy".
4. `make i18n-build`: the generated copies show that paragraph in English with
   the fallback mark (R-BUILD-3). `make check-i18n` passes. The author commits
   the database and the generated copies.
5. Later the translator runs `make i18n-review LANG=zh-Hans`. The queue holds
   the one fuzzy segment, with the previous English, the new English and a
   word-level diff ("each slot always means the same thing" → "each slot is
   always a number about the same thing"), and the old translation.
6. The translator edits the translation and saves; or, if the change does not
   touch the meaning in Chinese, presses "keep" (R-UI-7).
7. `make i18n-build`, `make check-i18n`, commit.

**Alternatives.**
- 2a. The author forgets to extract and commits anyway: `make check` fails at
  `check-i18n` (if it is part of `make check`, D-16), so nothing stale is
  committed silently.
- 5a. The database file changed on disk while the UI was open (a `git pull`):
  the UI refuses to save and asks to reload (R-UI-11).
- 6a. The English change was a typo fix in English only: "keep" in every
  language. The UI offers "keep in all languages" only to someone who reads
  them; by default each language is reviewed separately.

**Acceptance criteria.**
- No translated text is lost or changed by the merge (R-MERGE-4).
- The fuzzy segment is never shown to kids as if current: it is English with the
  mark, or (only if D-6 decides so) the old translation with a mark.
- After review, the segment is **translated** and the generated copy shows the
  new translation.

## UC-4. A math-only English change

**Actor:** course author. **Phase:** P1 (math masked whole), P2 (`\text{}`).
**Preconditions:** translated segments contain the math being changed, for
example the change of written vectors from `(3, 4)` to `[3, 4]` (decided
2026-11-20).

**Main flow.**
1. The author changes `$(3, 4)$` to `$[3, 4]$` in many cells.
2. `make i18n-extract`: the masked text of those segments is unchanged
   (`⟦m1⟧`), so the fingerprints are unchanged and nothing goes fuzzy
   (R-FP-3).
3. `make i18n-build`: every language now shows `$[3, 4]$`, because placeholder
   content comes from the current English (R-MASK-12).
4. `make check-i18n` passes; the author commits English, generated copies (and
   no database change).

**Alternatives.**
- 1a. The change adds or removes a math snippet in a segment (`⟦m1⟧ and ⟦m2⟧`
  becomes `⟦m1⟧`): the masked text changes, so the segment goes **fuzzy**
  (UC-3).
- 1b. The change is inside a `\text{}` (phase 2): only that sub-segment changes;
  it goes fuzzy or new, and the parent segment stays translated.
- 1c. The math change changes the meaning of the prose around it (the prose says
  "the tip is at 4" and the math now ends at 5): the tool cannot know. The author
  changes the prose too, which makes it fuzzy. The review UI's "recent math
  changes" filter (R-UI-2) lets a reviewer look at segments whose math changed
  since the last review, as information, not as staleness.
- 1d. The change is the vector-bracket rule, which touches *prose* too (slot-name
  lists written in square brackets in prose): those prose segments go fuzzy; the
  reviewer usually presses "keep" after fixing the brackets.

**Acceptance criteria.**
- A pure math change produces zero fuzzy segments and a correct build in every
  language.

## UC-5. A cell added, deleted, moved or split

**Actor:** course author. **Phase:** P1.
**Preconditions:** a language has translations for the notebook.

**Main flow (added).**
1. The author adds a markdown cell (Jupyter gives it a new id).
2. `make i18n-extract`: its segments are **new** in every language.
3. Build and check pass; the new cell appears in English with the mark.

**Alternatives.**
- **Deleted:** its segments become **obsolete** (kept as `#~` entries, R-STATE-4);
  the generated copy no longer has the cell. `i18n-purge` removes obsolete
  entries when the maintainer wants a clean file.
- **Moved** (same id, new place; or cut and pasted into another notebook with a
  new id): segments are matched by text (R-MERGE-2 step 1 or 3) and keep their
  translations; only keys and references change.
- **Split** (one cell becomes two; the second gets a new id): the paragraphs
  that moved into the new cell are matched by text in the same notebook (step 3)
  and keep their translations; a paragraph that was cut in two is new or fuzzy
  (step 4).
- **Merged** (two cells become one): the same, the other way round.
- **Paragraph inserted inside a cell:** positions after it shift; text matching
  (step 1) keeps every translation (R-KEY-3).
- **Cell type changed** (markdown to code): the markdown segments become
  obsolete; the code cell is copied (and its comments extracted in P2).

**Acceptance criteria.**
- For each alternative there is a test fixture (pairs of English notebooks
  before and after) with the expected states (R-TEST-2).
- No translation is lost in a move, split or merge where the text of a
  paragraph is unchanged.

## UC-6. An English word inside math

**Actors:** course author, translator. **Phase:** P2.
**Preconditions:** a segment has `$\langle \text{weights}, \text{features} \rangle$`
or `$\text{Knight} = [9, 3, 8, 1, 5]$`.

**Main flow.**
1. The extractor lifts each `\text{...}` out as a sub-segment
   (`.../3/t1` "weights", `.../3/t2` "features"), with the parent segment as
   context (R-MASK-4).
2. The translator translates them like any segment; the UI shows the formula
   with the word highlighted.
3. The build puts `\text{权重}` back inside the math.
4. `check_latex.mjs` passes on the Chinese copy.

**Alternatives.**
- 3a. Arabic: KaTeX's strict mode rejects Arabic letters in `\text{}` (R-RTL-5).
  What happens depends on D-13: the sub-segment stays English for Arabic, or the
  English source moves the word to prose (D-19), or the Arabic copies are
  checked with that one strict rule relaxed.
- 1a. `\mathbf{red}` (a word used as a vector name): not lifted; it stays English
  in every language. The optional lint (D-19) flags it in the English.

**Acceptance criteria.**
- The math around the word is byte-identical to the English.
- The generated math parses with KaTeX (strict) for Chinese and brain-rot.

## UC-7. A Mastery Coin added

**Actor:** course author. **Phase:** P1.
**Preconditions:** a language has translations; the author adds `#### M 0.4.12`
with its problem, and an answer-key row in the teacher guide.

**Main flow.**
1. `make i18n-extract`: the coin heading is copied through (no words to
   translate, R-SEG-3); the problem's paragraphs are **new**; if teacher guides
   are in scope (D-7), the key row is new, with `M 0.4.12` masked.
2. The build writes the heading unchanged, the problem in English with the mark.
3. `check_coins.py` on the generated copies passes: every coin heading is
   present exactly once in the student copy, and (if in scope) once in the
   teacher copy's key.

**Alternatives.**
- 1a. Coins are renumbered (`M 0.4.11` becomes `M 0.4.12`): ids in prose are
  masked, so prose that mentions the coin does not go fuzzy; the headings are
  copied. Every language picks up the new numbers at the next build.
- 1b. Teacher guides are not in scope: `check_coins.py` on a generated student
  copy is run against the English teacher guide (same coins), or the coin check
  for generated copies only checks that the coin headings equal the English ones.

**Acceptance criteria.**
- Coin ids in every generated copy equal the English ones, in the same cells.

## UC-8. Building the site and the Colab copies

**Actors:** maintainer, build. **Phase:** P1 (HTML), P3 (PDF fonts).
**Preconditions:** generated copies are up to date (`make check-i18n` passes).

**Main flow.**
1. `make site-i18n LANG=zh-Hans` (or `make site-i18n` for every configured
   language).
2. `stage_site.py --lang zh-Hans` copies the project into `.build/site-zh/`,
   with `notebooks-zh/*.ipynb` copied into the stage's `notebooks/` so that every
   path and profile works unchanged; it executes the copies with
   `run_notebooks.py`, rewrites the `<<` / `>>` links to the site's pages, and
   turns hover hints into footnotes, exactly as for English.
3. Quarto renders with the student profile plus the language's overlay profile
   (`--profile student,zh`): `lang: zh-Hans`, output folder `_site-zh/`, the
   site title in Chinese. For Arabic, the overlay also sets `dir: rtl`.
4. `make test-site` (extended) smoke-tests each language's site: pages exist,
   figures exist, no raw placeholder (`⟦`) appears, no link to `docs/` or
   `inputs/`.
5. Colab: the generated copies are committed, so `https://colab.research.google.com/github/<repo>/blob/<ref>/notebooks-zh/<name>.ipynb`
   opens them. The navigation strip in each copy links to the neighbouring
   copies in the same folder (R-BUILD-5). `make colab LANG=zh-Hans` zips the
   copies into `dist/colab/`.

**Alternatives.**
- 2a. A generated notebook fails to execute (a translated string broke
  something, P3): the stage fails with the notebook and cell, like English.
- 3a. PDF in Chinese or Arabic before phase 3: the PDF step is off for that
  language (the overlay profile renders HTML only) until the fonts are set up.
- 5a. The repository is not public yet: Colab links do not work for anyone; the
  zip is the way to hand the notebooks out, as for English today.
- Publishing any of these sites, or the Colab links, needs the user's approval
  (AGENTS.md rule 6; D-8).

**Acceptance criteria.**
- `_site-zh/`, `_site-ar/`, `_site-brainrot/` render; the English `_site/` is
  byte-for-byte unaffected by the i18n work.
- The Arabic site's lesson pages have `dir="rtl"` on the page and left-to-right
  math inside (checked by a site test).
- Each language's Colab copy runs its setup cell and draws figures in Colab
  (checked by hand once per phase).

## UC-9. A translator breaks a placeholder

**Actor:** translator. **Phase:** P1.
**Preconditions:** a translation is being edited.

**Main flow (in the review UI).**
1. The translator deletes a math chip by mistake, or the editor would allow
   typing over it.
2. Chips cannot be edited (R-UI-5); deleting one shows it as "missing" in a list
   under the editor, with a button to put it back.
3. Save is refused while a chip is missing or duplicated, with the message
   "⟦m2⟧ ($\lVert \mathbf{a} \rVert$) is missing; put it back where it belongs"
   (R-UI-7).

**Alternative (outside the UI).**
- 1a. In Poedit or a text editor, the translator types `⟦m 2⟧`, `[m2]`, or
  forgets `⟦/a1⟧`.
- 2a. `make check-i18n` fails: "i18n/zh-Hans/00_vectors_and_inner_product.po,
  key 00_vectors_and_inner_product/1cb1c85c/3: placeholder ⟦m2⟧ missing;
  ⟦/a1⟧ not closed" (R-CHK-2, R-ERR-1).
- 3a. Until it is fixed, `make i18n-build` treats the broken entry as fuzzy and
  falls back to English for that segment (never writes broken math), and says
  so.
- 1b. The translator reorders placeholders (`⟦m2⟧ ... ⟦m1⟧`): allowed
  (R-MASK-11), unless a marker is pinned to the start.
- 1c. The translator changes bold into plain text, or a `**` does not render next
  to Chinese punctuation: the emphasis check fails (R-CJK-3).

**Acceptance criteria.**
- No sequence of edits in the UI can save a translation with a broken
  placeholder.
- No build ever writes a notebook whose math differs from the English.

## UC-10. Adding a new language: Arabic, right to left

**Actor:** maintainer, then translator. **Phase:** P1 for text, P3 for plots and
PDF.
**Preconditions:** decisions D-5 (folder and tag) and D-13 (digits, words in
math) are made for Arabic.

**Main flow.**
1. The maintainer adds `ar` to `i18n/config.toml`: output folder
   `notebooks-ar/`, direction `rtl`, Quarto `lang: ar`, fallback mark
   "(بالإنجليزية)".
2. The maintainer adds `_quarto-ar.yml` (overlay: `lang: ar`, `dir: rtl`,
   output folder `_site-ar/`) and the gitignore and copyright rules for the new
   folders (AGENTS.md "Where to make common changes").
3. UC-1 for `ar`.
4. The translator uses the review UI: the editor is right to left, chips are left
   to right (R-RTL-3).
5. The build wraps each markdown cell and isolates math and code as the spike
   chose (R-RTL-1).
6. The maintainer opens a generated notebook in Jupyter, in Colab and on the site
   and checks: paragraphs right-aligned and right to left; `[9, 3, 8, 1, 5]` in
   its normal order; inline math and code spans not jumbled at the start or end
   of a line; tables readable; headings with coin ids readable.

**Alternatives.**
- 5a. Colab does not honour the HTML wrapper inside markdown (to be found in the
  spike): fall back to Unicode isolates only, with left-aligned paragraphs in
  Colab, and record this in AGENTS.md "Gotchas".
- 6a. A plot label in Arabic shows unjoined letters (phase 3 not done): labels
  stay English until the vecdraw text helper exists (R-RTL-6).

**Acceptance criteria.**
- The structural checks and the course's checks pass on `notebooks-ar/`.
- A site test checks `dir="rtl"` on the Arabic pages and finds every KaTeX
  element left to right.
- No change to the English notebooks was needed to add the language (except
  ones the user chose, D-19).

## UC-11. A brain-rot version

**Actors:** user (as translator), author. **Phase:** P1.
**Preconditions:** D-11 decided: brain-rot is a translation of each segment, with
the approved glossary of nicknames and the term rules (do nicknames replace
"inner product" or sit next to it), written in course notation.

**Main flow.** As UC-2, with the tag `en-x-brainrot` (gettext locale
`en@brainrot`), Quarto `lang: en`, output folder `notebooks-brainrot/`.

**Alternatives.**
- The glossary marks a term "keep" in some stages of the vocabulary fade and
  "nickname next to the term" in others; the glossary check (R-GLOSS-2) warns
  where a segment's term does not follow its stage.
- A hover-only stage is not allowed (AGENTS.md "Hover hints"): the checker warns
  when a translated segment drops a glossary term that the English has, if it
  appears only inside a hover hint.

**Acceptance criteria.**
- The brain-rot copy passes every check that the English passes, including
  `check_latex.mjs` (no product signs: the alt-lingo palettes' `\cdot` and
  `\times` cannot come back in, R-MASK-12 and the course's check).

## UC-12. "The same spot in another version" anchors

**Actors:** kid reader, build. **Phase:** P4 (scratch item (91)).
**Preconditions:** two or more language sites exist; cell ids are equal across
versions (R-ANCH-1).

**Main flow.**
1. The site build adds an anchor to each cell (`id="cell-1cb1c85c"`) in every
   language's pages.
2. Each section heading gets small links "English | 中文 | العربية | brain-rot"
   that point to the same anchor in the other sites.
3. A kid reading Part 0.4 in Chinese clicks "English" and lands on the same
   cell in English.

**Alternatives.**
- 2a. The cell does not exist in the other version (it cannot: R-IO-3), but the
  other version's site may be older: the link goes to the page, and the browser
  ignores a missing anchor.
- Colab: a notebook cannot link to a cell of another notebook reliably; the
  links point at the site, not Colab.

**Acceptance criteria.**
- A site test follows one link per language pair and finds the anchor.

## UC-13. Checking everything before a commit

**Actor:** build. **Phase:** P1.

**Main flow.** `make check` runs `check-i18n` (if D-16 says so) after the existing
static checks: database up to date, placeholders intact, generated copies up to
date, structure equal, the course's checks on each generated folder, nothing
internal named. It takes a few seconds (R-CHK-9). Executing the generated
notebooks and rendering their sites happen in `make check-i18n-full`, which
`make check` may call once phase 1 is stable.

**Acceptance criteria.**
- Every failure names file, cell id, key and language, and says what to run.
- `make check` on a clean checkout with all languages up to date passes.

## Traceability

| Use case | Main requirements |
| --- | --- |
| UC-1 | R-SCOPE-4, R-IO-2, R-IO-7, R-DB-1, R-DB-4, R-MERGE-1, R-TEST-1 |
| UC-2 | R-SEG-1..5, R-MASK-*, R-GLOSS-1, R-UI-*, R-CHK-5, R-CJK-1, R-CJK-3 |
| UC-3 | R-STATE-1..3, R-MERGE-2, R-MERGE-4, R-BUILD-3, R-UI-3, R-UI-7, R-UI-11 |
| UC-4 | R-FP-3, R-MASK-12 |
| UC-5 | R-KEY-3, R-MERGE-2, R-STATE-4 |
| UC-6 | R-MASK-4, R-SEG-5, R-RTL-5, R-CJK-5 |
| UC-7 | R-MASK-10, R-SEG-3, R-CHK-5 |
| UC-8 | R-BUILD-1, R-BUILD-5, R-BUILD-6, R-RTL-1, R-RTL-7, R-CJK-4 |
| UC-9 | R-MASK-11, R-UI-5, R-UI-7, R-CHK-2, R-CJK-3 |
| UC-10 | R-CFG-2, R-RTL-1..4 |
| UC-11 | R-SCOPE-5, R-GLOSS-1..4 |
| UC-12 | R-ANCH-1, R-ANCH-2 |
| UC-13 | R-CHK-1..9 |
