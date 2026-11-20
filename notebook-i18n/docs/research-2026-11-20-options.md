<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Research: translated versions of the course (2026-11-20)

A research pass by a subagent (Claude Opus 5.5), read-only, edited into this
document by the main session. Paths are updated to where things live now: the
user's two "alt-lingo" palettes are in `inputs/2026/11/20/`.

## 1. What the two alt-lingo palettes ask for

- `inputs/2026/11/20/alt-lingo-comics.md` ("Living Epithets"): a Silver Age
  comic voice. Math objects get rotating nicknames (Ol' Brackets, Number-Train,
  The Sync-Check, The True-North, The Ghost) sorted by four lenses (kinetic,
  structural, relational, mood), an atlas of Comic, Roblox and Hardware flavours,
  "Secret Identity" hover cards with the formal term, and a three-stage
  vocabulary fade (nickname only, then hybrid, then formal term with the
  nickname in the hover). Sample dialogue: Narrator Box, Avatar, Sidekick Drone.
- `inputs/2026/11/20/alt-lingo-brain-rot.md` ("Brain-Rot & Aura"): the same idea
  in Gen-Alpha slang (aura, cooked, buff and nerf, NPC, Ohio, skibidi) at three
  intensities. It advises giving the slang to a sidekick and keeping a deadpan
  narrator. It is a Google Docs export: every formula is a pasted image, so its
  math cannot be reused as text.

Neither is a translation spec; both are idea palettes for a retelling.
Sentence-level translation can carry the voice and swap terms; characters and
scenes would be a rewrite. Rotating nicknames also need context (which part,
which stage of the fade) for each segment.

**Conflicts with the course's Style rules (AGENTS.md):** `\cdot` and `\times`
for products; thin `u, v` instead of bold; `\|v\|` instead of `\lVert\rVert`;
slots counted from 1; "dot product" used freely; the fade's first stage puts the
formal term only in a hover (a hover hint is never the only place something is
said); multi-line hover cards (only a one-line `title` is recognised); a
"consistent bracket colour" (never blue or orange; colour is never the only
signal); matrix and transpose topics ahead of Modules 0 to 4; real brands and
people (Marvel, a real streamer) in published kid material.

**Identical in every version:** all math and code, coin headings and ids,
`%%your_turn` names and `%guess_first` lines, cell order, types and ids, setup
and navigation cells, copyright lines, links and image references, and the
marker phrases the checks parse (`**Your turn.**`, `## Your turn`,
`### Mastery Coins`, `### Beyond the coins`, `**Setup.**`), unless the checks
learn the translated forms.

## 2. What the repository already offers

- No variant or i18n support today.
- Quarto profiles (`_quarto.yml`, `_quarto-student.yml`, `_quarto-teacher.yml`):
  one profile per language (`_site-zh/` and so on) fits the pattern.
- `tools/stage_site.py` already rewrites staged copies cell by cell (navigation
  links by cell id, hover hints to footnotes); swapping in translations is one
  more pass.
- Every cell has a stable, unique id: the natural key.
- `tools/sync_setup.py` (`--check` fails when stale) is the model for a
  translation sync and check. `tools/nbutil.py` has the notebook helpers.
- Every check and the Colab bundle read `notebooks/[0-9]*_*.ipynb`; generated
  copies must live elsewhere, and the checks must run on them on purpose.
- Colab links need the generated notebooks committed on GitHub.
- A new file type or folder needs `tools/copyright.py`, `tools/check_gitignore.py`
  and AGENTS.md entries.

## 3. How other systems do it

- **gettext and Sphinx (sphinx-intl):** one message per paragraph or list item in
  `.pot` templates; `msgmerge` keeps unchanged messages, marks changed ones
  fuzzy (keeping the old translation for review), and makes removed ones obsolete.
- **mdbook-i18n-helpers** (Google, used for Comprehensive Rust): gettext for
  Markdown, one message per block; code blocks are not extracted, only their
  comments and string literals; `<!-- i18n:skip -->` and `<!-- i18n:comment -->`
  give per-block control; fuzzy entries fall back to English at build time.
  The closest model for us.
- **Python docs:** one repository of PO files per language; untranslated text
  falls back to English.
- **MDN:** whole-file copies recording `l10n.sourceCommit`: page-level staleness.
- **Notebook tools:** `nbtranslate`, `jupyter-translate`, the old nbTranslate
  extension. None protect LaTeX or track staleness. (`nbtranslate` was read on
  2026-11-20: 88 lines from 2016, splits by line, no masking, and its apply step
  only handles the old v3 notebook format.)
- **Quarto:** `lang` only localises Quarto's own captions. rOpenSci's
  babelquarto builds multilingual sites with a language switcher, without sync.
- **Weblate, Transifex, Crowdin:** web translation servers for PO files, with a
  "needs editing" state and the previous source shown.

## 4. Options, ranked

- **A (recommended): a translation database keyed by cell id and segment, with
  source fingerprints.** Masking before segmenting; generated notebooks; a
  Quarto profile per language; `make check-i18n` for fingerprints,
  placeholders, up-to-date copies and the existing checks on generated copies.
  About 300 to 500 lines of Python plus tests; translating is the bulk (about
  10,000 words in Module 0, about 1,100 in each of Modules 1 to 4).
- **B: gettext PO files** (mdbook-style). Mature tooling and fuzzy handling; the
  masking is still ours. Best if outside translators or a web UI like Weblate
  are wanted. (Since the user wants a review web UI, A with PO files as its
  database is the likely combination.)
- **C: parallel committed notebooks with a per-cell source hash** (MDN-style).
  Colab works at once; code and math are duplicated and drift.
- **D: an LLM retelling per notebook.** The only way to get characters and
  scenes; it is not translation and cannot track staleness below the page.

**Decide first:** translation or retelling; each language's term rules and an
approved glossary (not quoting `inputs/`); delivery (site, Colab); scope
(student notebooks, teacher guides).

## Sources

- Sphinx internationalization: https://www.sphinx-doc.org/en/master/usage/advanced/intl.html
- mdbook-i18n-helpers: https://github.com/google/mdbook-i18n-helpers
- Python docs translating guide: https://devguide.python.org/documentation/translations/translating/index.html
- MDN translated content: https://developer.mozilla.org/en-US/docs/MDN/Community/Translated_content
- nbtranslate: https://github.com/devrt/nbtranslate
- jupyter-translate: https://github.com/WittmannF/jupyter-translate
- nbTranslate nbextension: https://jupyter-contrib-nbextensions.readthedocs.io/en/latest/nbextensions/nbTranslate/README.html
- Quarto language options: https://quarto.org/docs/authoring/language.html
- babelquarto: https://docs.ropensci.org/babelquarto/
- Weblate gettext format: https://docs.weblate.org/en/latest/formats/gettext.html
