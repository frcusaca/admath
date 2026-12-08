<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Column vectors (design, 2026-12-08)

Thread: LA course. Reverses decision 0 of 2026-11-26 ("rows first"). Each item is marked
**decided** (the user said so, with the date) or **proposed** (my recommendation, not yet
confirmed). Approved by the user on 2026-12-08 (answers to every open question below). A first draft of `docs/conventions.md`, with most of this applied, was written by the agent outside the repository and is handed to Task 0.

## Vectors

0. **Decided** (user, 2026-12-08): a vector is a **column vector**, from Module 0 on, as in
   most books, PyTorch and the USA AI Olympiad exams. "Vectors are rows" in AGENTS.md rule 2
   and everywhere else goes.
1. **Decided**: written-out vectors in LaTeX are **tall columns**, from Module 0 on:
   `\begin{bmatrix} 3 \\ 4 \end{bmatrix}`. Points too (they are vectors); whether a letter
   means a move or a place still comes from the sentence, as now.
2. **Decided**: a row vector is the **transpose**, written `\mathbf{v}^\top` (shown as a
   superscript T), written out as a 1-row matrix `\begin{bmatrix} 3 & 4 \end{bmatrix}`.
   **No underline and no `u_`** (user: rows are rare now, the transpose is enough).
3. **Decided** (the user accepted the recommendation): transpose written `^\top`. Say once,
   where the transpose is introduced, that other books write $A^T$ and, in statistics and
   MATLAB, $A'$; we never use the prime (it is "prime" in calculus and "the point after a
   move" in geometry). In code `A.T`. (The exams use ⊤ and a sans-serif T, never a prime.)
4. **Decided**: a matrix times a vector is $A\mathbf{v}$, the matrix on the **left**
   (was $\mathbf{v}A$). So "stays on its line" becomes: $M\mathbf{v}$ is a number times
   $\mathbf{v}$; and "comes back unchanged" becomes $M\mathbf{v} = \mathbf{v}$.
5. **Decided**: bold lowercase for vectors stays (it already was); a plain bold letter is a
   column. Thin italics stay for scalars and coordinates; matrices stay plain italic capitals.

## Inner products and how much is written out

6. **Decided**: $\langle \mathbf{a}, \mathbf{b} \rangle$ stays the course's notation; with
   columns it equals $\mathbf{a}^\top\mathbf{b}$, a row times a column, the building block of
   the matrix product (say so where the transpose arrives).
7. **Decided**: **illustrating** inner products: a few early ones written out with two tall
   columns, `\left\langle \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \begin{bmatrix} 1 \\ 2 \end{bmatrix} \right\rangle`
   (`\left`/`\right` so the brackets grow), in display math, with each pair of entries that
   multiply highlighted.
   **Proposed** for the highlight: a box or a shared mark carries the meaning (`\boxed`,
   `\underbrace{...}_{\text{entry 1}}`, or position), color only as an extra, never blue or
   orange (rule 5 and Color), never color alone.
8. **Decided**: **working** inner products: name the vectors once in display math
   ($\mathbf{a} = $ a tall column), then write $\langle \mathbf{a}, \mathbf{b} \rangle$ in text.
9. **Decided**: a few short vectors (2 or 3 entries) may sit **inline**, as tall columns,
   rarely, best at the end of a paragraph. Everything else gets a name or a display line.

## Slot names and words

10. **Decided** (user, 2026-12-08): short slot-name lists stand vertically, matching the
    number vectors they name (display math, `\text{}` entries). **Proposed**: a long list may be
    said in words ("in the order strength, stealth, armor, magic, luck"); code comments stay
    on one line (`# [x, y, z] in studs. y is up.`), since they describe the flat array.
11. **Decided**: in the first modules, the first time a letter names a vector, say what kind
    it is: "the column vector $\mathbf{v} = $ ...". (Given for underlined rows; it carries over.)
12. **Decided**: "element-wise" and "componentwise" mean the same; either may be used.
13. **Decided**: Part 0.0's row/column wording turns around: a vector written top to bottom
    is a column vector, the course's vectors; written sideways it is a row vector,
    $\mathbf{v}^\top$; Python prints a flat array on one line to save room.

## Code

14. **Decided**: `np.array([1, 2, 3, 4])` is a flat array that **we treat as a column
    vector**, and the lessons say so repeatedly. **Proposed** places: the first `np.array` of
    every module; wherever Python prints one ("Python prints it on one line to save room;
    we read it as a column"); a "Remember..." box in Module 0.
15. **Proposed**: write `A @ v`, never `v @ A` (NumPy would quietly read `v` as a row).
16. **Proposed** (not decided; question 2 was overtaken by the switch): strict 2-D shapes,
    `(n, 1)` columns, only from Module 5 on, where matrix shapes are taught; Modules 0 to 4
    keep flat arrays. The 31 2-D rows `np.array([[...]])` in Module 5 become columns or flat
    arrays as each cell needs.

## Indexing (related decision, same day)

17. **Decided** (user, 2026-12-08): it is **indexing**, not counting. Ordinals that start at
    0 (Modules, Parts, coins, Python's `[0]`) are an index; "count" means how many. The
    section "Counting from 0, counting from 1" becomes "Indexing from 0, indexing from 1",
    and the lessons say often that two ways of indexing exist and that 0-based is the more
    common one. The memory hook becomes "If we say *Part*, that is indexing from 0. If we
    say *entry*, that is indexing from 1. Python indexes from 0."

## Hat and other marks

18. **Decided**: our hat means a unit vector only. Record the others' meanings: a hat on a
    prediction, an estimate or a best value (theoretical or approximated), a tilde on an
    estimate or a noisy version, a bar and a star; a lesson that meets them says which is meant.

## Where it is written

19. **Decided**: our conventions move to `docs/conventions.md`; AGENTS.md points to it and
    keeps the authoring rules (Doing, Prose, Color, boxes, bank, assignments).
    **Proposed** move: Fonts, Symbols, Words, and the indexing section.
20. **Decided**: the exams' conventions and the exam-style question versions stay
    **private** (the junior track may be a paid add-on): written to the user's private
    repository, specs
    only, nothing generated.

## AGENTS.md rule 2, rewritten (proposed wording)

> 2. **Follow the conventions** in `docs/conventions.md` (notation, symbols, words, indexing)
>    and the [Style](#style) section (doing, prose, color, boxes, hover hints). **Vectors are
>    columns** (decided 2026-12-08); a row is a transpose, $\mathbf{v}^\top$; a table of data
>    stacks one sample per row. In 3D, **z is up** (plotly's and most math books' way, decided
>    2026-11-22), except in Roblox problems, which keep Roblox Studio's numbers, where y is up.

## Still open for the user

- (16) strict 2-D shapes only from Module 5 on: yes?
- (7) the highlight: box or underbrace first, color only as an extra: yes?
- The Module 0 pilot gate and the order (plan, "Gate").
- Module 5's Part titles and story: Parts 5.0 ("Row vectors get a new look"), 5.2 ("One row
  times a matrix") and 5.3 ("Two rows times a matrix") are built on rows; the plan proposes
  new titles, which are lesson wording (rule 1).
- The explorer's readout and "Copy as NumPy" (plan, package E).

## User decisions, 2026-12-08 11:46 (supersede the items above where they differ)

- (16, 15, 14) **No strict 2-D shapes, anywhere.** A vector in code is always the flat array
  `np.array([1, 2, 3])`, shape `(3,)`, in Module 5 and beyond too. The course leans into the
  convention of mathematics, NumPy and PyTorch: an array with one index is a column vector by
  default. Talking about shapes `(3,)` versus `(3, 1)` (how many indexes an array has) is too
  early; the lessons don't. Module 5's 31 2-D rows `np.array([[...]])` become flat arrays, or
  matrices where they really are matrices. `A @ v` with a flat `v` is the matrix times the vector.
- (7) Highlight: a box or underbrace carries the meaning, color only as an extra: accepted.
- Pilot gate: accepted.
- Module 5, in math: **a column vector is an n-by-1 matrix.** Titles in the user's words, to
  be polished by P5 and approved: 5.0 "A column vector is an n-by-1 matrix"; 5.2 "A matrix
  times a vector"; 5.3 "A matrix times a bigger vector (that is, a matrix)".
- (Plan, key tables) **Accepted** (user, 2026-12-08: "sftm"): inside markdown tables a written-out
  vector is a small column, `\left[\begin{smallmatrix} 3 \\ 4 \end{smallmatrix}\right]`; full
  size everywhere else.
- (Plan, P7) **Accepted**: the explorer's readout keeps plain-text sideways vectors (Python's way
  of printing); "Copy as NumPy" gives one flat array per vector.
- (Code, transposes) **Decided** (user, 2026-12-08: "let's add proper transposition"): code
  writes the transpose wherever the math has one and code uses `@`, so it reads like the math:
  a row times a matrix, $\mathbf{v}^\top A$, is `v.T @ A` (for the inner product, see the next
  item: `np.dot(a, b)`). On a flat array NumPy's `.T` changes nothing (the array has one index), so the
  `.T` is there for the reader, not for NumPy (user: "for clarity for beginner students"); the lesson that introduces it says so once,
  without talking about shapes. Never `a @ b` for two vectors (user, 2026-12-08: "don't talk
  about 'a@b' yet").
- (Code, inner product) **Decided** (user, 2026-12-08, option a): the inner product in code
  stays `np.dot(a, b)`, in every module. Kids need not learn `a @ b` for two vectors ("that
  symbolism is not important for learning linear algebra. the dot product is important"), so
  `a @ b` and `a.T @ b` for two vectors are not taught. `.T` appears in code where Module 5's
  math has a transpose of a vector next to a matrix, such as $\mathbf{v}^\top A$ as
  `v.T @ A`; a matrix times a vector stays `A @ v`.
- (Words) **Decided** (user, 2026-12-08): **"dot product" is a fine name**, used alternately
  with "inner product" ("we already use it alternatingly with inner product"). Today AGENTS.md
  calls "inner product" the only name and keeps "dot product" to Part 0.4's note (it appears
  twice in Module 0 and once in its guide); `docs/conventions.md` changes that row: both names
  may be used, ⟨**a**, **b**⟩ stays the symbol, and the centered dot and the times sign stay
  out (Symbols).
