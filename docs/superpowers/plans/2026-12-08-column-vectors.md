<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Column vectors: execution plan (2026-12-08)

Thread: LA course. Decisions: `docs/superpowers/specs/2026-12-08-column-vectors-design.md`. Nothing in
admath is changed until the user approves this plan.

Counts below come from the notebooks at `bbb88e5` (jia): **written-out vectors** are
`[a, b, ...]` with numeric entries inside `$...$` or `$$...$$` (letter vectors such as
$[x, y]$ are not counted, so real numbers are somewhat higher); **flat arrays** are
`np.array([` with numbers in code cells.

## Task 0 (serial, first, one agent, one worktree)

Files: `docs/conventions.md` (new), `AGENTS.md`, `maintainer.readme.md`,
`tools/check_coins.py` (docstring), `tools/columnize.py` and `tools/tests/test_columnize.py`
(new), `Makefile`, `docs/todo/scratch.todo.md`.

0. `docs/conventions.md`: start from the agent's draft (handed over in Task 0's brief) (already holds Fonts, Symbols,
   Words moved out of AGENTS.md, with "Vectors are columns", the transpose, the hat note,
   componentwise). Still to do in it: rename the section to "Indexing from 0, indexing from
   1" and say "index" for every ordinal ("count" = how many); write the decisions marked
   proposed once the user confirms them.
1. `AGENTS.md`: rule 2 rewritten (design file); Style keeps Doing, the bank, the assignments,
   Prose, Color, Big math, Hover hints, "Remember..." boxes and points to
   `docs/conventions.md` for notation; the moved sections go; the map's `docs/` row names
   `docs/conventions.md`; "count from 0" for coins and `%%your_turn` names becomes "indexed
   from 0"; the new tool in the `tools/` map and Commands. `make check-agents` must pass.
2. `maintainer.readme.md` line 64 ("Vectors are rows ...") rewritten.
3. **`check-latex`**: no change needed. Tested 2026-12-08 with KaTeX strict:
   `\mathbf{v}^\top`, `\left\langle` with two `bmatrix` columns `\right\rangle`, `\boxed`,
   `\colorbox`, `\fcolorbox`, `smallmatrix`, `\text{}` entries in a `bmatrix`,
   `\underbrace{...}_{\text{...}}` and `\color` all render. The product-sign rule stays.
4. **Conversion helper, `tools/columnize.py`** (proposed; Prosperity, tests, in the
   AGENTS.md map). Reads one notebook and works only on markdown cells, only inside math
   spans.
   - `--report` (default): lists every written-out sideways vector with its cell id, its
     context, and whether it is in display math, inline, in a heading, or in a sum or
     equation; this is the subagent's work list.
   - `--display`: rewrites sideways vectors in **display** math (`$$...$$`) into
     `\begin{bmatrix} a \\ b \end{bmatrix}`, and `\langle`/`\rangle` around tall columns into
     `\left\langle`/`\right\rangle`. Inline ones are never rewritten automatically: the
     subagent decides (name it, move it to a display line, or keep a short one at the end of
     a paragraph).
   - **Never touches**: code cells; code spans (backticks); hover-hint `title="..."` text;
     link text `[...](...)`; Python lists inside math (`\texttt`, `\verb`); intervals and
     ranges (`[0, 1]` after "between", "from", `\in`, "range", or with `\dots`); slot-name
     lists in code comments; Roblox `Vector3.new(...)` numbers; the Part 0.4 cell marked
     `<!-- check-latex: product signs shown on purpose -->`; headings (report only).
   - Later, `--check` becomes `make check-columns` (warn first, like `check-active`; strict
     once every package is merged), with an allow marker for a deliberate row such as
     $\mathbf{v}^\top$ written out.
5. `docs/todo/scratch.todo.md` (main session only, as in earlier sweeps): new items (193)
   exam-notation questions, (194) the column-vector conversion with one step per package
   below, (195) indexing wording, (196) the private J-version spec (pointer only, no path
   to the private files' content), (197) the exam-topic lesson additions; decision 0 moved
   to the Log as reversed, and its open `np.column_stack` half closed (columns now make
   `np.column_stack` the natural form).

Verify: `make check-agents check-copyright check-latex test-tools`, then full `make check`.
Size: M (the move is mechanical; the rewrite of rule 2 and the indexing section is small).

## Gate: the Module 0 pilot (proposed)

Package P0 runs alone after Task 0. The user reads Module 0 on the site, in the PDF and in
Colab (tall columns, the boxed inner products, the "Remember..." box, the indexing wording)
before the rest start. Corrections go into `docs/conventions.md` first, then the other
packages start from that.

## Work packages (each in its own worktree from jia; disjoint files)

Common to every notebook package:
- Change **notation only**: sideways written-out vectors to tall columns, rows to
  $\mathbf{v}^\top$, $\mathbf{v}A$ to $A\mathbf{v}$, inline vectors renamed or moved to
  display lines, slot-name lists stacked, "the column vector $\mathbf{v} = $ ..." at the
  first named vector, the flat-array sentence where Python prints a vector.
- **Must not change**: Mastery Coin ids, `%%your_turn` names, Check yourself ids, problem
  ids, cell ids, the math itself (numbers, answers), code cells except comments that say
  "row", rule 1 (no other wording changes), coin templates' blanks and `TEMPLATE_ANSWERS`.
- Verify: `make strip`, `make check-clean check-coins check-your-turn check-active
  check-latex`, then `.venv/bin/python tools/run_notebooks.py <its notebooks>` (the guide's
  "Check the key" must still print "All N checks passed."), then look at the rendered page
  (`make preview-watch`).
- Leave AGENTS.md, `docs/conventions.md` and the scratch list alone; report proposed
  convention changes instead.

| Package | Files | What changes beyond the common list | Size (vectors in math / flat arrays) |
| --- | --- | --- | --- |
| **P0 pilot** | `00_vectors_and_inner_product.ipynb`, `00_teacher_guide.ipynb` | Part 0.0's row/column wording turned around; the "Remember..." box (flat array = column); the illustrating inner products in Part 0.4 (boxed pairs); the 3D "which way is up" text; **indexing** wording: the section "Counting from 0, counting from 1" and its memory hook (decided; lesson wording); the Part 0.4 note on other books gains the transpose spelling | L: 494 + 445 / 297 + 33 |
| P1 | `01_rover_moves_linear_combinations.ipynb`, `01_teacher_guide.ipynb` | the system of equations written with column vectors $c\mathbf{a} + d\mathbf{b}$; Deep 0's `np.column_stack` cells now match the text | M: 90 + 146 / 30 + 18 |
| P2 | `02_span_...ipynb`, `02_teacher_guide.ipynb` | span pictures unchanged (code) | M: 69 + 138 / 17 + 6 |
| P3 | `03_getting_back_home_dependence.ipynb`, `03_teacher_guide.ipynb` | Deep 1 to 3's `np.column_stack` now natural; 3D Part 3.6 text | M: 170 + 235 / 53 + 47 |
| P4 | `04_basis_and_dimension.ipynb`, `04_teacher_guide.ipynb` | Part 4.1's "each **column** of the table is one move" now the convention; coordinates as columns | M: 79 + 114 / 34 + 39 |
| **P5** | `05_matrix_arithmetic.ipynb`, `05_teacher_guide.ipynb` | **rework, needs the user's OK on titles first** (lesson wording): Part 5.0 "Row vectors get a new look" becomes about columns and the transpose; Parts 5.2 and 5.3 "One row / Two rows times a matrix" become a matrix times one or two column vectors ($A\mathbf{v}$, $AV$); Part 5.7's "stays on its line" as $M\mathbf{v}$; $\langle A_{i\cdot}, B_{\cdot j} \rangle$ and Part 5.9's rules unchanged; Deep 2 (rows of data times a column of weights) already fits; strict `(n, 1)` shapes from here (proposed); the 31 2-D rows `np.array([[...]])` revisited | L: 92 + 115 / 2 flat, 31 2-D rows |
| P6 | `part_0_problem_bank.ipynb`, `part_0_problem_bank_teacher_key.ipynb` | **starts after P0 merges** (the bank's headings mirror the book's, and P0 renames the indexing section); problem text only, code cells as they are; `check-problem-bank` must pass | L: 1029 + 547 / 87 + 32 |
| P7 | `explorer/src/render/readout.ts`, `explorer/src/numpy.ts`, their tests, `python/src/vecdraw/static/angle-explorer.iife.js` (built) | the readout's "left or right?" line shows a sideways vector, `⟨[-y, x], b⟩`; "Copy as NumPy" stacks vectors as rows with `# rows: names`. Proposed: the readout keeps plain-text sideways vectors (HTML, Python's way of printing) or names them; "Copy as NumPy" gives one flat array per vector. **User decision needed**; rule 5 unchanged | S. Verify: `make explorer test-explorer test-e2e check-static` |
| P8 | `python/src/vecdraw/__init__.py` (docstrings only), `python/tests/test_drawing.py` if a docstring test exists | "Rows and columns count from 1" becomes "are indexed from 1"; `draw_product` docstring examples written $A\mathbf{v}$-first; rule 4 (plain words, no new constructs) | S. Verify: `make test-python` |

Not affected (checked by search): `python/src/plot_tool/`, `index.qmd`, `teacher.qmd`,
`angle-explorer.qmd`, `README.md`. `notebook-live-preview/` and `notebook-i18n/` have no
course notation.

## Merge order back into jia

0. Task 0, then a full `make check`.
1. P0 (pilot); the user reads it (gate).
2. P1, P2, P3, P4, P7, P8 in parallel; P5 once its titles are approved; P6 after P0. Each
   package is rebased onto the current jia and fast-forwarded in one at a time (no merge
   commits), running its verification again after the rebase.
3. After P6: `make assignments` (serial, main session; the assignments are generated, never
   edited) and commit what it writes.
4. Full `make check`; the scratch list's (194) steps checked off and moved to the Log;
   `make check-columns` switched to strict.
5. Ask the user before any push (rule 6).

## Risks

- **Colab's MathJax.** `\boxed`, `\underbrace` and `bmatrix` work; `\colorbox` needs
  MathJax's color extension (untested in Colab), so color stays an extra, never the meaning.
  Test the pilot in Colab before the gate passes.
- **PDF line spacing.** Tall inline columns spread lines in LuaLaTeX; keep inline ones short
  and at the end of a paragraph; look at the pilot's PDF.
- **Reading runs.** Naming vectors in display lines adds lines; `check-active` may report
  longer reading runs in Modules 0 to 2 (warning only).
- **check-latex** passes all the new constructs (tested); a later `check-columns` must not
  flag intervals, code or deliberate rows (allow marker).
- **Merge conflicts on AGENTS.md** and `docs/conventions.md`: only Task 0 and the main
  session edit them; packages report changes instead.
- **Bank headings**: P6 must wait for P0, or `check-problem-bank` fails on a renamed section.
- **Assignments** copy bank text word for word: regenerate after P6, never edit by hand.
- **Lesson wording** (rule 1): the indexing wording (decided), Part 0.0's row/column text
  (decided) and Module 5's titles (needs approval) are wording changes; everything else is
  notation.
- **Private material**: the exam conventions and the J-version spec stay in the private
  repository; no exam wording or numbers go into admath, not even in commit messages.

## Main session review (2026-12-08), folded into the plan

- **Indexing wording is not only in Module 0.** "count(ing) from 0/1" also appears in Module 1
  (1 + 4 in its guide), Module 5 (9 + 2), the bank (5) and its key (9). Every notebook package
  changes it too (add to the common list). The generated assignments get it from the bank and
  from `tools/make_assignments.py`'s own strings, so **Task 0** also changes the generator's
  text and the docstrings that name the section (`check_coins.py`, `check_problem_bank.py`,
  `assignments.py`); `make assignments` after P6 picks it all up.
- **Key tables.** The bank key's Answer column holds ~550 written-out vectors in markdown table
  rows; full-size tall columns would make every row 2 to 3 lines high (site and PDF). Proposed:
  in tables, a small column `\left[\begin{smallmatrix} 3 \\ 4 \end{smallmatrix}\right]`.
  User decision.
- **vecdraw.** `draw_product` already takes a 1-column right factor (`test_drawing.py` passes
  `[[blank], [4]]`), so P5's $A\mathbf{v}$ pictures need no library change; P8 stays docstrings.
- **Agents:** Task 0, P0, then up to 7 in parallel (P1 to P5, P7, P8), then P6: 10 runs in all,
  each a fresh agent in its own worktree; the main session reviews and fast-forwards each.

## Changes after the user's answers (11:46)

- P5: no `(n, 1)` arrays; every vector in code is flat; `A @ v`; the 2-D row arrays become flat
  vectors or real matrices; titles as in the design file's last section. Never explain array
  shapes `(3,)` versus `(3, 1)`.
- Task 0: `docs/conventions.md` says "one index = a column vector by default", with no strict-shape rule.
- Transposes in code (user, 11:47): `a.T @ b` for $\mathbf{a}^\top\mathbf{b}$, `v.T @ A` for
  $\mathbf{v}^\top A$, wherever the math writes the transpose (design file, last item). Task 0
  writes it into `docs/conventions.md`; but the user then chose `np.dot(a, b)` for the inner
  product in every module (design file): P0 to P4 change no inner-product code; P5 writes
  `v.T @ A` where its math has $\mathbf{v}^\top A$, and code cells change only there and where
  Module 5's 2-D rows become flat arrays. Task 0 also turns the Words row "inner product" into
  "inner product, dot product" (both names allowed; the symbols rule unchanged).
