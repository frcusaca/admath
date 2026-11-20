<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Translating math and code, and keeping it consistent (2026-11-20)

A thinking pass by the main session (Claude Opus 5.5) on three questions: how
LaTeX math relates to translating the notebooks, whether to translate things
inside Python cells (comments, plot labels, printed text, variable names), and
how to keep every version consistent. Nothing here is built; it feeds the
design of `notebook-i18n`.

## 1. Translate the notebooks, never the rendered LaTeX

The course has three layers: the notebooks (source), the executed copies that
Quarto renders, and the outputs (HTML site, PDFs made through LaTeX). Translate
only the source layer. The LaTeX that Quarto writes for the PDF, and the HTML,
are build products: translating them would be lost on the next build and would
bypass the checks.

What each language needs at the build layer is configuration, not translation:

- Quarto's `lang` (captions, "Table of contents"); for Arabic, right-to-left
  direction for the HTML pages (Quarto has a `dir` option; verify it covers the
  notebook pages).
- PDF fonts: TinyTeX needs a CJK font and package (xeCJK or similar) for
  Chinese, and an Arabic font with babel or polyglossia for Arabic.
- KaTeX on the site renders `\text{}` with the page's font, so Chinese or
  Arabic words inside math need a font that has them.

## 2. Math inside markdown

Most math is language-free: `$\langle \mathbf{a}, \mathbf{b} \rangle$`,
`$[3, 4]$`, `$\lVert \mathbf{v} \rVert_p$`. Masking each `$...$` whole, as a
placeholder that must come back unchanged, protects it from damage.

Words do hide inside math, though, and the course has some today:

| Example in the lessons | What is in it |
| --- | --- |
| `$\langle \text{weights}, \text{features} \rangle$` | English words in `\text{}` |
| `$[400 \text{ m}, 60 \text{ s}]$` | units |
| `$c\,\mathbf{red} + d\,\mathbf{green}$` | a vector named by an English word |
| `$\text{Knight} = [9, 3, 8, 1, 5]$` | a name |

Options:

1. **Mask math whole, and accept English words in it.** Simplest; wrong for
   Chinese and Arabic readers.
2. **Mask math, but lift each `\text{...}` out as its own small segment**
   (a placeholder inside a placeholder). The translator sees "weights" with its
   context; the math around it stays fixed. This is what the tool should do.
3. **Avoid words in math in the English source:** a lint rule in `check-latex`
   that flags multi-letter `\mathbf{...}` names and long `\text{...}` inside
   math, so the lessons write "the weights $\mathbf{w}$" in prose instead.

Recommendation: 2, plus 3 as a gentle style rule (one-letter names in math,
words in prose). For Arabic, words inside math are worst: math runs left to
right inside a right-to-left sentence, and a right-to-left word inside
left-to-right math is easy to garble. Fewer words in math means fewer bidi bugs.

Also keep in mind: entry subscripts ($v_1$), slot names in brackets
([strength, stealth, ...], prose, translatable), and the one cell that shows
product signs on purpose (its marker is an HTML comment and must survive).

## 3. Inside Python cells

Code is read by ten-year-olds (AGENTS.md rule 4), so the readable parts of code
matter as much as the prose. There are five kinds of text in a code cell:

| Kind | Example | Translate? |
| --- | --- | --- |
| Comments | `# the shortcut`, `# change me` | **Yes.** They are prose for kids. mdbook-i18n-helpers extracts code comments too. |
| Strings shown to the reader | `print("You made it!")`, `label="a + b"`, `plt.text(..., "length 5")`, `ax.set_xlabel("x")`, `print("pairs tried:", tries)` | **Yes, when they are words.** Vector names (`"a"`, `"u + v"`) and axis letters stay. |
| Strings that are values in logic | `npc_shape = "circle"`, `if npc_shape == "box"` | **Never.** Translating them breaks the program. |
| Names (identifiers) | `knight`, `speed`, `charger`, `my_rule`, `draw_vector` | **Not in the first phase** (see below). |
| Magic lines | `%guess_first 2 ** 10`, `%%your_turn 0.2.1` | **Never.** |

How to tell shown strings from logic strings without a person checking every
one: an allowlist of call sites (the arguments of `print`, `plt.text`,
`set_xlabel`, `set_title`, `label=` of the vecdraw drawing functions), found
with Python's `ast` module, plus a review of anything else. The classic
gettext answer, wrapping shown strings in `_("...")`, would clutter the code
kids read, so it does not fit here.

### Variable names

Python allows non-ASCII names (PEP 3131), so `骑士 = np.array([...])` runs.
But translating names is costly and risky:

- Every mention must change together: code cells, backticked names in the
  prose (`` `speed` ``), `%%your_turn` and `%guess_first` lines, later cells,
  `tools/check_your_turn.py`'s analysis, the teacher guide's key, and error
  messages kids will search for.
- The library's names (`draw_vector`, `np.dot`) and Python's own words (`for`,
  `print`) stay English anyway, so the code ends up mixed.
- Arabic names inside left-to-right code are hard to read and edit (bidi).

Recommendation: keep names in English in every version, and help with comments
where a name matters (`knight = np.array([...])   # 骑士, the Knight`). If a
later phase translates names, do it only from a per-language glossary with a
rename map applied through Python's tokenizer or `ast` (never search and
replace), to code and to backticked prose mentions at once, and re-run every
check on the result. The brain-rot version is the easiest place to try it,
since its names stay ASCII.

### Plots in other scripts

- Chinese in matplotlib needs a font with CJK glyphs (for example Noto Sans CJK)
  set in `rcParams`, in Colab too.
- Arabic: matplotlib does not join Arabic letters or lay text out right to left
  by itself. The common workaround is to pass each string through
  `arabic_reshaper.reshape` and `bidi.algorithm.get_display` (python-bidi) before
  drawing. That suggests one small helper in vecdraw that every drawing call uses
  for text, switched on by the notebook's language. New dependencies need
  checking against rule 10: verify both licenses first. As a dependency (not
  copied code), even a copyleft license is usually fine, but ask.

### Printed output

Printed text and plots come from running the code, so once the strings are
translated the outputs follow on their own: every language's notebooks are
executed separately at build time, exactly as the English ones are.

## 4. Text outside the notebooks

- vecdraw's docstrings and error messages (what `help()` and
  `inspect.getsource` show kids): a later phase, with a string table.
- The setup cell's messages ("Ask your teacher."): generated by
  `tools/sync_setup.py`, so translated from its own table.
- The Angle Explorer's interface ("left or right?", "normalized"): a separate
  TypeScript string table, chosen by a `lang` option.
- The navigation strip's titles and the home page's table: generated, so they
  take the translated notebook titles.

## 5. Keeping every version consistent

One **glossary per language** is the single source for every term, used by
prose, `\text{}` in math, code comments, plot labels and (if ever) names. Each
entry: the English term, the translation, notes, and for the alt registers
which stage of the vocabulary fade it belongs to. Checks that use it:

- a term that has a glossary entry must not appear untranslated in that
  language's text (except where the glossary says to keep it);
- the same English term is not translated two ways;
- placeholders (math, code spans, ids, markers) come back unchanged in every
  segment;
- generated notebooks still pass the course's own checks (latex, coins,
  "Your turn", clean) and run.

## 6. Proposed phases

1. Markdown prose with math masked whole; English comments, strings and names.
2. `\text{}` inside math as sub-segments; code comments.
3. Strings shown to the reader (allowlisted call sites); fonts and the Arabic
   text helper in vecdraw.
4. Tables outside notebooks: vecdraw messages, the setup cell, the explorer.
5. Maybe: names, from the glossary, brain-rot first.

## Sources

- mdbook-i18n-helpers (extracts code comments and strings, not code): https://github.com/google/mdbook-i18n-helpers
- PEP 3131, non-ASCII identifiers: https://peps.python.org/pep-3131/
- arabic-reshaper: https://pypi.org/project/arabic-reshaper and https://github.com/mpcabd/python-arabic-reshaper
- Arabic text in matplotlib (reshape, then bidi `get_display`): https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/47057509/arabic-text-in-matplotlib
- Right-to-left in matplotlib: https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/18772950/right-to-left-support-in-python-networkx-and-matplotlib
- Arabic in matplotlib, a project issue: https://lightrun.com/answers/koaning-whatlies-how-to-fix-the-arabic-display-problem-in-matplotlib
- Quarto language options: https://quarto.org/docs/authoring/language.html
