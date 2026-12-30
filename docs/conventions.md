<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Conventions: how the course writes math

This file says how *Linear Algebra Circle* writes vectors, matrices, symbols and words, and
how it indexes. It applies to the notebooks, the teacher guides, the worksheet problem bank
and its assignments, the site pages and anything the explorer shows. `AGENTS.md` (rule 2
and Style) points here and keeps the authoring rules: doing, prose, color, boxes, hover
hints, the bank and the assignments. New content follows this file. Old content that
breaks it is a bug: fix it in its own commit (after asking, if it changes lesson wording).
When the user sets a new convention, add it here in the same commit.

Like the rest of `docs/`, this file is internal: lessons and guides never link to it or
quote it. They say what they need in their own words.

**Status, 2026-12-09.** The user reversed "vectors are rows" (decided 2026-11-26): **a
vector is a column**, from Module 0 on. This file states the new conventions. Module 0 and
its guide were converted first, as a pilot; the user read it ("looks quite nice",
2026-12-09), and every module, guide, the bank and the assignments now follow it (scratch
(194), done 2026-12-09). The rules marked "(pilot, 2026-12-09)" came out of that pass, and
those marked "(packages, 2026-12-09)" out of the others.

## Vectors are columns

- **A vector is a column vector** (user, 2026-12-08), as most books, PyTorch and the exams
  do. Written out in LaTeX it stands tall, from Module 0 on:
  `\begin{bmatrix} 3 \\ 4 \end{bmatrix}`. Points are vectors and are written the same way;
  whether a letter means a move or a place still comes from the sentence.
- **Points are bold lowercase**, like every vector (user, 2026-12-08): $\mathbf{p}$,
  $\mathbf{q}$, the move $\mathbf{q} - \mathbf{p}$, never $\mathbf{P}$ or $\mathbf{Q}$.
  Capital letters are kept for matrices. The Python names match the math:
  `p = np.array([-2, 1])`. Three or four points in one problem are $\mathbf{p}$,
  $\mathbf{q}$, $\mathbf{r}$, $\mathbf{s}$. Module 0 gives no vector a subscript, since
  $v_1$ there means entry 1 of $\mathbf{v}$.
- **A row vector is a transpose**, $\mathbf{v}^\top$ (`\mathbf{v}^\top`, read "v
  transpose"), written out as a 1-row matrix, `\begin{bmatrix} 3 & 4 \end{bmatrix}`. Rows
  are rare now and get no mark of their own: no underline, no `u_`. A table of data still
  stacks one sample per row.
- **In code a vector is a flat array**, `np.array([1, 2, 3])`, in every module, Module 5
  and beyond included. An array with one index is a column vector by default, the
  convention of mathematics, NumPy and PyTorch. The lessons say so again and again: at the
  first `np.array` of every module, wherever Python prints one on a single line ("Python
  prints it on one line to save room; we read it as a column"), and in a "Remember..." box
  in Module 0. They never talk about shapes `(3,)` versus `(3, 1)`, that is, about how many
  indexes an array has (user, 2026-12-08: too early), and never build a vector as a 2-D
  array, `np.array([[1, 2, 3]])`; only a real matrix is 2-D.
- **A matrix times a vector** is $A\mathbf{v}$, the matrix on the left, and `A @ v` in code.
- **The transpose in code** (user, 2026-12-08: "let's add proper transposition"): where
  Module 5's math has the transpose of a vector next to a matrix, the code writes it too,
  so it reads like the math: $\mathbf{v}^\top A$ is `v.T @ A`. On a flat array NumPy's `.T`
  changes nothing (the array has one index), so the `.T` is there for the reader, "for
  clarity for beginner students" (user); the lesson that introduces it says so once,
  without talking about shapes.
- **The inner product in code is `np.dot(a, b)`**, in every module (user, 2026-12-08).
  `a @ b` and `a.T @ b` for two vectors are not taught (user: "don't talk about 'a@b'
  yet"; "that symbolism is not important for learning linear algebra. the dot product is
  important"). In math, with columns, $\langle \mathbf{a}, \mathbf{b} \rangle = \mathbf{a}^\top
  \mathbf{b}$, a row times a column, the building block of the matrix product: say so where
  the transpose arrives.
- **Saying $\langle \mathbf{a}, \mathbf{b} \rangle$ aloud.** It is "$\mathbf{a}$ and $\mathbf{b}$ between angle
  brackets", read "the inner product of a and b"; Part 0.4 says so where it first writes the symbol
  (user, 2026-12-30: "add mention of '<a,b>' as "a,b between angle brackets" or pronounce " inner
  product of a and b"").
- **Illustrating inner products.** A few early inner products are written out in full,
  in display math, with two tall columns inside growing brackets:
  `\left\langle \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \begin{bmatrix} 1 \\ 2 \end{bmatrix} \right\rangle`
  (`\left` and `\right` so the brackets grow with the columns). Each pair of entries that
  multiply is marked the same way, and the mark carries the meaning: a box (`\boxed`), an
  underbrace (`\underbrace{...}_{\text{entry 1}}`) or the position. Color is only an
  extra, never blue or orange, and never color alone (user, 2026-12-08; `AGENTS.md`, Color).
- **Working inner products.** After those, a lesson names the vectors once in display math
  ($\mathbf{a} = $ a tall column) and then writes $\langle \mathbf{a}, \mathbf{b} \rangle$
  in the text.
- **A few short vectors may sit inline** (2 or 3 entries), rarely, best at the end of a
  paragraph, where the taller line does the least harm (user, 2026-12-08). Everything else
  gets a name or a display line. **Teacher guides and answer keys** are made of answer
  bullets, so there short tall columns (2 or 3 entries) may sit inline wherever an answer
  needs one (pilot, 2026-12-09).
- **Lists of tall columns become labeled display lines** (pilot, 2026-12-09): a practice
  list whose items are written-out columns is one display line with labels, two or three
  items to a line, `\text{0. } \begin{bmatrix} 1 \\ 2 \end{bmatrix} \qquad \text{1. } ...`,
  not a markdown list. In a markdown list, tall columns touch from one item to the next, and
  blank lines between items make `check-active` count each item as a paragraph.
- **A practice list that pairs several columns per item** (packages, 2026-12-09) may be one
  `array` display with a label column and headers, `\begin{array}{lcc} & \text{supply moves} & \text{explorer} \\ \text{0.} & ... \end{array}`
  (Module 3's "Your turn: dependent or independent?").
- **A display line inside a list item** (pilot, 2026-12-09): `$$...$$` on its own line,
  indented like the item, with no blank lines around it; that renders in Quarto and
  Jupyter.
- **Names next to numbers** (pilot, 2026-12-09): to say what each entry of a numeric column
  means, put arrow labels on its right, `\begin{array}{l} \leftarrow \text{pepperoni} \\ ... \end{array}`
  beside the `bmatrix`, so each name sits level with its number. Two bracketed columns side
  by side could be read as a product, so a bracketed column of names appears only where the
  list of names itself is the subject.
- **Unnamed vectors with a role** (pilot, 2026-12-09) get an underbrace label under the
  column, `\underbrace{\begin{bmatrix} 1 \\ 2 \end{bmatrix}}_{\text{the start}}`, rather
  than "the vector on the left".
- **Not vectors, so never turned into columns:** Check yourself ids, $[0, 1, 0]$, which
  `check-your-turn` requires in that form (in tables too, even without the "Check yourself"
  prefix); intervals, $t \in [0, 1]$, "over $[-1, 1]$"; code, `Vector3.new(10, 0, 5)`.
  Letter vectors, $[x, y]$, $[-y, x]$, $[1, 0, \dots, 0]$, and entries with units,
  $[400 \text{ m}, 60 \text{ s}]$, *are* vectors and become columns (pilot, 2026-12-09;
  `tools/columnize.py` finds these too). The rows of a table or a matrix written
  one at a time, $[1, 3]$, are rows: write them as 1-row matrices,
  `\begin{bmatrix} 1 & 3 \end{bmatrix}`, not columns (`columnize.py --display` leaves a
  list inside a matrix or an array alone and only reports it).
- **Lengths grow too:** a tall column inside a length is written
  `\left\lVert \begin{bmatrix} 3 \\ 4 \end{bmatrix} \right\rVert`, like `\left\langle`
  (`columnize.py --display` writes both).
- **`make check-columns` keeps it so** (`tools/columnize.py --check`, 2026-12-10): it fails
  on every sideways vector left in a notebook's math (numbers, letters, `\dots`, units),
  except intervals, Check yourself ids, indexes, lists of bold vectors and code. It also fails
  on a list of slot names in square brackets in plain prose, `[goldfish, snails, plants]`: stack
  it (below) or say it in words. A cell that
  writes rows sideways on purpose starts with `<!-- check-columns: rows on purpose -->`,
  which the check honors for that cell only (like `check-latex`'s marker, which stays
  Part 0.4's alone: use the new one only for real rows, and say why in the cell). Check
  yourself ids are exempt when their first number is the notebook's module: in a student
  notebook, in a cell that says "Check yourself"; in a teacher guide, anywhere.
- **Inside a markdown table** a written-out vector is a small column,
  `\left[\begin{smallmatrix} 3 \\ 4 \end{smallmatrix}\right]`, so a row stays one line high
  (user, 2026-12-08); full size everywhere else. From about **5 entries** up, or with
  fractions, a small column is cramped (MathJax nearly clips its top entry): write it as a
  transpose, $\begin{bmatrix} 1 & 2 & 3 & 4 & 5 \end{bmatrix}^\top$, or name it in the table
  and write it out in a display line under the table (pilot, 2026-12-09). Keep a pair of
  small columns in one math span, so the cell does not wrap between them.
- **Slot names stand the same way as the numbers they name** (user, 2026-12-08): a short
  list of slot names is stacked next to its vector, in display math with `\text{}`
  entries. A long one may be said in words ("in the order strength, stealth, armor, magic,
  luck"). Code comments stay on one line, `# [x, y, z] in studs. y is up.`, since they
  describe the flat array.
- In the first modules, the first time a letter names a vector, say what kind it is:
  "the column vector $\mathbf{v} = $ ..." (user, 2026-12-08).
- In Module 5, in math, **a column vector is an $n$-by-1 matrix** (user, 2026-12-08), and
  its transpose a 1-by-$n$ one; in code it stays a flat array.
- **Module 5's code** (user, 2026-12-09): a kid types a vector answer as one flat list,
  `[3, 5]`, read as a column, never `[[3, 5]]`. A row times a column is `np.dot(a, b)`, a
  number; a column times a row is `np.outer(a, b)`, which names the outer product (the
  guide says so; the lesson stays silent on the name); the shapes of such products come
  from the shape rule, not from 2-D arrays. `draw_product(M, v)` draws a flat vector on the
  right as a column and names it in bold in each box, $\langle M_{1\cdot}, \mathbf{v} \rangle$.
- `check-latex` (KaTeX, strict) accepts all of these: `\mathbf{v}^\top`, `\left\langle`
  with `bmatrix` columns, `\boxed`, `\underbrace`, `smallmatrix`, `\text{}` entries,
  `\color` (tested 2026-12-08). Colab's MathJax may lack `\colorbox`, one more reason
  color is never the meaning.

## Fonts (LaTeX)

| What | Written | Looks like |
| --- | --- | --- |
| A vector or a point | `\mathbf{a}`, `\mathbf{p}` | bold upright, lowercase; a column vector. Points are vectors and use bold lowercase letters too; capitals are for matrices (user, 2026-12-08) |
| Its unit vector (length 1) | `\mathbf{1}_{\mathbf{a}}` | a bold 1 with the vector below it as a subscript: $\mathbf{1}_{\mathbf{a}}$ for $\mathbf{a}$, $\mathbf{1}_{\mathbf{b}}$ for $\mathbf{b}$; a written-out column may be the subscript, `\mathbf{1}_{\left[\begin{smallmatrix} 3 \\ 4 \end{smallmatrix}\right]}`. Never a hat (user, 2026-12-11; scratch (210)). In pictures a label is math, `label=r"$\mathbf{1}_{\mathbf{a}}$"`; in code `unit_a` |
| A number (a scalar), a scale factor, time | `c`, `d`, `t` | thin italics |
| A coordinate or an axis | `x`, `y`, `z`, the entries of a vector | thin italics, never bold |
| A written-out vector or point | `\begin{bmatrix} 3 \\ 4 \end{bmatrix}` | a column: numbers stacked in tall square brackets, no commas; in code the flat array `np.array([3, 4])`, read as a column |
| A written-out vector in a markdown table | `\left[\begin{smallmatrix} 3 \\ 4 \end{smallmatrix}\right]` | a small column, so the table's row stays one line high |
| A row vector (a transpose) | `\mathbf{v}^\top`, written out `\begin{bmatrix} 3 & 4 \end{bmatrix}` | a 1-row matrix: a grid in tall square brackets, no commas |
| Transpose | `A^\top`, `\mathbf{v}^\top` | a superscript T; never a prime; in code `A.T` |
| A matrix | `A`, `B`, `M` | a plain italic capital, never bold (bold stays for vectors) |
| A written-out matrix | `\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}` | a grid in tall square brackets; a column vector is a 1-column one |
| An entry of a matrix $M$ | `m_{i,j}` | a thin small letter with the row and the column below it, row first, indexed from 1: the upper left entry is `m_{1,1}`, Python's `M[0, 0]` |
| Row $i$ and column $j$ of a matrix (Module 5 on) | `M_{i\cdot}`, `M_{\cdot j}` | the matrix's letter with a centered dot below it where "every column" or "every row" goes (Symbols); the entry in row $i$, column $j$ of $AB$ is `\langle A_{i\cdot}, B_{\cdot j} \rangle`, written so every time: no short names such as $\mathbf{r}_i$, $\mathbf{c}_j$ (user, 2026-11-26) |
| Inner product | `\langle \mathbf{a}, \mathbf{b} \rangle` | angle brackets; `\left\langle ... \right\rangle` around written-out columns |
| Length | `\lVert \mathbf{a} \rVert` | double bars |

- The same letter can be both: `x` is a coordinate, an entry of a vector, but a vector in
  "find the vector $\mathbf{x}$". Decide from the sentence, never by search and replace.
- In Part 0.2's build-up ("5 apples", `5x`, `cx + dy`), `x` and `y` are *things*,
  so they stay thin; they turn bold when the lesson says they are vectors.
- Kids writing by hand draw a small arrow over a vector letter instead of bold.
- Matrices given as numbers are shown as the grid, never only as a letter (user,
  2026-11-25: "in the material render the matrix, not the letter M"), above all in
  exercises; a letter is a name for a grid already shown.
- Which way is up in 3D (decided 2026-11-22): in the course's own 3D pictures and math,
  a vector with the entries $x$, $y$, $z$, in that order, has **z up**, as in plotly and
  most math books. Roblox problems keep Roblox Studio's numbers, where **y is up** (Studio
  must agree with the lesson), and say so ("the second entry, $y$, is up"). Module 0 says
  once, with two pictures of the same vector, entries 3, 2 and 4, that the two worlds put
  "up" in different slots. A 3D picture of a Roblox scene labels its axes the Roblox way.

## Symbols

- **No raised dot and no times cross for multiplication**, in math or text:
  not `\cdot`, `\times`, `·` or `×`. Both get their own meanings later (the dot and
  cross products), and kids who already use them for ordinary multiplication
  would mix them up. `check-latex` fails on them; code spans are exempt.
- A number times a number: `(3)(4)`. A number times a vector: `2\mathbf{a}`, or 2 right
  before a written-out column. Two lengths: `\lVert \mathbf{a} \rVert \, \lVert \mathbf{b} \rVert`.
  Division: `\div` or `\frac{}{}`. Read `5x` aloud as "five x".
- Python's `*` is the only multiplication star, and only in code. Say so
  where code first scales a vector (`2 * a`).
- Vectors and points are written in square brackets, never parentheses (decided
  2026-11-20), and as columns (2026-12-08; "Vectors are columns"). Parentheses stay for
  grouping, for multiplying numbers and for function calls.
- **The transpose** is written `^\top`, a superscript T (user, 2026-12-08). Where it is
  introduced, say once that other books also write $A^T$ and, in statistics and MATLAB,
  $A'$. The course never uses the prime: it means "prime" in calculus and "the point after
  a move" in geometry. In code, NumPy's `A.T` (and `v.T`, "Vectors are columns").
- The matrix product is written side by side, `AB`, with nothing between, like `5x`;
  a matrix times a vector is `A\mathbf{v}`, the matrix on the left, as in most books
  (until 2026-12-08 the course wrote rows, `\mathbf{v}A`); a row times a matrix is
  `\mathbf{v}^\top A`. A number times a matrix: `2A`. In code the product is first
  `np.matmul(A, B)`, built from inner products where it first appears (Part 5.1), and then
  `A @ B`, the same thing written shorter, which the course uses from then on (user,
  2026-11-27); say that `A * B` is element-wise. The inner product of two vectors stays
  `np.dot(a, b)` ("Vectors are columns").
- Lists of slot names have the same shape as the numbers they name ("Vectors are
  columns"). Where a list in square brackets stays in plain prose, never put it directly
  before `(` or `[`: Markdown reads it as a link.
  The same goes for code comments that name slots: `# [x, y, z] in studs. y is up.`, `# [red, green, blue]`
  (not for a comment that describes one move, such as `# 3 steps east, 4 steps north`).
- **Row $i$ and column $j$ of a matrix** (decided 2026-11-26): in math, $M_{i\cdot}$ is
  row $i$ and $M_{\cdot j}$ is column $j$ of $M$, with a centered dot in the place that
  runs over everything ("every column", "every row"); in code, `M[i - 1, :]` and
  `M[:, j - 1]`, with a colon. The centered dot here is a placeholder in a subscript,
  never multiplication: it is the one allowed use of `\cdot` outside the exception
  below, and `check-latex` must accept exactly this shape (`_{i\cdot}`, `_{\cdot j}`)
  and nothing else. Don't show MATLAB's `A(:, j)`; Python's form covers it.
- One exception, on purpose: Part 0.4's note "Another name, and other symbols"
  shows $\mathbf{u} \cdot \mathbf{v}$ and $3 \times 4$ to say what other books do.
  Its cell starts with `<!-- check-latex: product signs shown on purpose -->`,
  which `check-latex` honors for that cell only. Don't use the marker anywhere else.
- The explorer writes products the same way: `⟨a, b⟩ = (4)(3) + (0)(3)`,
  `12 ÷ ((4)(4.24))`. Its readout keeps plain-text sideways vectors, Python's way of
  printing them, and "Copy as NumPy" gives one flat array per vector (user, 2026-12-08).
- **The course writes no hats for unit vectors** (user, 2026-12-11; scratch (210); until then the hat
  meant a unit vector, and only that). The unit vector of $\mathbf{v}$ is $\mathbf{1}_{\mathbf{v}}$
  (`\mathbf{1}_{\mathbf{v}}`, read "one sub v"), a bold 1 with the vector it points along as its
  subscript; `check-latex` fails on a hat over a bold vector. Part 0.3 says once that physics books
  and many others write $\hat{\mathbf{v}}$, and others $\mathbf{u}_{\mathbf{v}}$,
  $\mathbf{e}_{\mathbf{v}}$ or "the normalized $\mathbf{v}$" (its cell starts with
  `<!-- check-latex: hat shown on purpose -->`; use that marker nowhere else). In other books a hat
  may mean a unit vector or a prediction or an estimate ($\hat y$); statistics and machine learning
  also put a tilde on an estimate or a noisy version ($\tilde y$), a bar and a star ($\bar\alpha$,
  $w^\star$). Where a lesson meets those, it says which meaning is in play. Other books also write a
  bare bold $\mathbf{1}$ for the vector of all ones; ours always has a subscript, so the two never
  meet, and only the teacher guide says so.

## Words

Some examples in this table still write a vector sideways, $[3, 4]$, to keep a row short;
in the lessons they are columns ("Vectors are columns"), and in a lesson's own table a
small column. The last column names where each word is introduced today; a module's
conversion pass may move it.

| Word | Meaning in this course | Where it is introduced |
| --- | --- | --- |
| slot | one position in a vector; the everyday word, used in the introduction (Part 0.0) and wherever relaxed talk is enough | Part 0.0 |
| element | the number in a slot; the math word | Part 0.0 |
| entry, entry $i$ | a position in a vector named by its number, indexed from the front **starting at 1**: the first number in a vector is entry 1, so "entry 5 of $\mathbf{v}$" is its fifth number. Entry 1 is Python's `[0]`; say so where code reaches into a vector. Subscripts are indexed the same way: $v_1$ is entry 1. Memory hook: "If we say *Part*, that is indexing from 0. If we say *entry*, that is indexing from 1." The course moves from "slot" toward "entry", gradually: say both once where a module first leans on slots ("the first slot, or entry 1 of the vector"), then use "entry" more and more (user, 2026-11-27) | Part 0.0, "Position names: reaching into vectors" |
| -component, -coordinate | the precise, formal name for one entry by what it means: the **x-coordinate** (also **x-component**) of $[x, y]$; the **strength-component** of the Knight vector $\mathbf{k}$. Relaxed talk, "the strength of Knight $\mathbf{k}$", means the same thing | Part 0.0, "Position names: reaching into vectors" |
| scalar, scalar multiplication | a scalar is a single number, the kind that scales a vector (as opposed to a vector, a list of numbers); multiplying a vector by a scalar, $2\mathbf{a}$ or `2 * a`, is scalar multiplication. Use the words where a lesson scales a vector or names weights | Part 0.2, the Scaling paragraph |
| scalar multiple | $c\mathbf{a}$, a scalar times $\mathbf{a}$ ($2\mathbf{a}$, $-1\mathbf{a}$, $0\mathbf{a}$); drawn from the origin it lies along the same line as $\mathbf{a}$, which Module 3 calls **parallel** | Part 0.2, right after the scaling picture; practiced again with the broken rover, Module 2, Part 2.2 |
| negative, additive inverse | $-\mathbf{x}$, read "negative x": every entry with its sign flipped, the same move backwards; also called the **additive inverse** of $\mathbf{x}$, because $\mathbf{x} + (-\mathbf{x}) = \mathbf{0}$. In reasoning say "the negative", not "the opposite" | Part 0.2, "A few more, typed out the same way", then after a Try it |
| identity (not yet) | the zero vector changes nothing when added, $\mathbf{a} + \mathbf{0} = \mathbf{a}$, and Module 0 says so without a name. "Identity" gets a whole section of its own that introduces the name, in Module 0 or, more formally, with the inverse (user, 2026-11-27; scratch (184), (159)); until then no lesson names it | not yet |
| parallelogram | a shape with four sides in which opposite sides point the same way and are just as long; the trips $\mathbf{a}$ then $\mathbf{b}$ and $\mathbf{b}$ then $\mathbf{a}$ run along its sides and meet at $\mathbf{a} + \mathbf{b}$ (the kids' "slanted box") | Part 0.2, under the order picture |
| length, norm | $\lVert \mathbf{a} \rVert$, read "the length of a" or "the norm of a": square, add, square root. **Norm** is the math word (NumPy's `np.linalg.norm`, Roblox's `Magnitude`); say it again next to length, as with orthogonal and perpendicular (scratch (165)). The $L_p$ norms are its family | Part 0.3 |
| unit vector, normalize | a vector of length 1, written $\mathbf{1}_{\mathbf{a}}$ ("one sub a"; never a hat, Symbols); dividing a vector by its length to get one is normalizing it. Say "unit vector", not "length-1 vector", "hat version" or "a hat" | Part 0.3 |
| origin | the point $[0, 0]$ (or $[0, 0, 0]$) where the axes cross, the kids' "home"; in code `np.array([0, 0])`, in Roblox Studio `Vector3.new(0, 0, 0)`. "Home" stays in captions, code comments and stories; reasoning says "the origin". Module 3's robots call their home the **base** | Part 0.1, "Where is a spot?", with the axes and the coordinates |
| column vector, row vector | a vector written top to bottom is a **column vector**; written sideways it is a **row vector**. The course's vectors are columns (rule 2, "Vectors are columns"); a row is the transpose $\mathbf{v}^\top$. Python prints a flat array on one line to save room, and we read it as a column | Part 0.0, "Names matter because the order matters" |
| transpose | $\mathbf{v}^\top$, read "v transpose": the column $\mathbf{v}$ written sideways, as a row; for a matrix, $A^\top$ turns its rows into columns. In code `.T` (Symbols) | Part 0.0 for vectors, with the column-vector conversion (scratch (194)); matrices with the special matrices (scratch (159)) |
| zero vector | the vector whose every entry is 0, written $\mathbf{0}$; as a move it goes nowhere, as a point it is the origin. Say "the zero vector" where $[0, 0]$ means that | Part 0.2, after $0[7, 2] = [0, 0]$ |
| acute, right, obtuse, straight angle | an angle less than $90^\circ$, exactly $90^\circ$, between $90^\circ$ and $180^\circ$, and exactly $180^\circ$. Use the words wherever an inner product's sign or a view angle is read (positive inner product: acute; zero: right; negative: obtuse) | Part 0.4, the sign table |
| orthogonal | perpendicular: two vectors whose inner product is 0, a right angle. Say both words, again and again (scratch (165)) | Part 0.4, after the sign table |
| element-wise, entry-wise, componentwise | adjective: one element at a time, each with its partner in the same slot (adding, subtracting, scaling); for matrices, each entry with the entry in the same row and column, as NumPy's `A * B` and `A + B` do. **Entry-wise** and **componentwise** mean the same, and any of the three may be used; Part 0.0 names all three where element-wise is introduced (user, 2026-12-08) | Part 0.0, "A new word"; matrices in Module 5, Part 5.8 |
| matrix, row, column, shape | a **matrix** is a table of numbers in rows and columns; its columns are vectors, and a table of data stacks one sample per row (rule 2); a **row** goes across, a **column** goes down; its **shape**, said rows first, is "$m$-by-$n$" ("2-by-3"), and kids type it as a list, `[2, 3]` (NumPy writes `(2, 3)`) | Module 5, Part 5.0 |
| entry of a matrix | named by its row and its column, the row first, both indexed from 1: row 2, column 3 is $m_{2,3}$ in math and Python's `M[1, 2]`; a whole row is $M_{2\cdot}$, `M[1, :]`, a whole column $M_{\cdot 3}$, `M[:, 2]` (Symbols) | Module 5, Part 5.0 (entries, in a "Remember..." box), Part 5.1 (rows and columns, in another) |
| column vector as a matrix; 1-row matrix | in Module 5's math a **column vector** is an $n$-by-1 matrix, a matrix with one column (user, 2026-12-08); its transpose $\mathbf{v}^\top$ is a 1-by-$n$ matrix, a 1-row matrix (Fonts). In code both stay flat arrays ("Vectors are columns") | Module 5, Part 5.0 |
| product (of matrices), compatible | row $i$ of the left matrix and column $j$ of the right one give their inner product, $\langle A_{i\cdot}, B_{\cdot j} \rangle$, in row $i$, column $j$ of $AB$ (always written so, no short names); in code `np.matmul(A, B)`, then `A @ B` (Symbols); an $m$-by-$k$ times a $k$-by-$n$ is $m$-by-$n$, the shapes written above the matrices and the answer's above the pair, always with "by"; shapes that fit are **compatible**, other shapes "incompatible" | Module 5, Parts 5.1 and 5.5 |
| square, diagonal | a **square** matrix has as many rows as columns; its **diagonal** runs from the top left corner to the bottom right one. Module 5 says "the matrix with 1s on its diagonal" and never yet names it: identity, inverse, triangular, permutation, eigenvector and eigenvalue wait for the special matrices (scratch (159)) | Module 5, Parts 5.4 and 5.6 |
| associative, distributive, commutative | a rule is **associative** when grouping does not matter, $(AB)C = A(BC)$; **distributive** when a product spreads over a sum, $A(B + C) = AB + AC$; **commutative** when order does not matter, $(3)(4) = (4)(3)$. Vector addition is commutative and associative, and scalar multiplication distributes over vector addition, $c(\mathbf{a} + \mathbf{b}) = c\mathbf{a} + c\mathbf{b}$; each comes with its number version ($3 + 4 = 4 + 3$). For matrices each is shown on an example and checked with `@` before it is named, and then said in its official sentence (Official names, then plain use): "matrix multiplication is associative", "matrix multiplication distributes over matrix addition" ("over", never "into"), "scalar multiplication distributes over matrix addition", $c(M + N) = cM + cN$, "matrix addition is commutative", "matrix multiplication is not commutative". Part 5.9 ends with a table of every rule, in words and in symbols | Part 0.2 for vectors (the order picture, "Many routes, one place", the distributive rule before the $2(\mathbf{a} + \mathbf{b})$ cell and in M 0.2.9); Module 5, Part 5.9 for matrices |
| stays on its line, comes back unchanged | a vector $\mathbf{v}$ that is not the zero vector **stays on its line** under a square matrix $M$ when $M\mathbf{v}$ is a number times $\mathbf{v}$ (on the same line through $\mathbf{0}$: maybe flipped, stretched, shrunk, or shrunk all the way to $\mathbf{0}$); it **comes back unchanged** when $M\mathbf{v} = \mathbf{v}$ (until 2026-12-08 written with rows, $\mathbf{v}M$). Never "a vector the matrix does not turn" (user, 2026-11-26). The eigenvector idea, unnamed until the special matrices | Module 5, Part 5.7 |
| dimension | the number of slots; not "space" | Part 0.0 |
| plane | the graph paper made endless in every direction: every spot $[x, y]$, written $\mathbb{R}^2$ ("R two": $\mathbb{R}$ for the real numbers, 2 for the number of slots). "Flat sheet, or a plane" for a while where the idea is new (user, 2026-11-27), then just "plane"; older text that says "flat sheet" or "flat paper" alone is updated to that, in 2D and for a plane in 3D (scratch (176), decided) | Module 2, "The name for this" |
| inner product, dot product | $\langle \mathbf{a}, \mathbf{b} \rangle$, read "the inner product of a and b"; **dot product** is another name for it, and the lessons may use the two names alternately (user, 2026-12-08). The symbol stays $\langle \mathbf{a}, \mathbf{b} \rangle$: the centered dot and the times sign appear only in Part 0.4's note on other books' symbols (Symbols). With columns it equals $\mathbf{a}^\top \mathbf{b}$, a row times a column. In code `np.dot(a, b)`, in every module | Part 0.4 |
| coordinates, axis, axes, leg | on a map or in a world, the numbers of a spot are its **coordinates**: how far it is from the origin along each **axis** (the $x$-axis, the $y$-axis, the $z$-axis; two or more are **axes**). The walk to the spot goes one axis at a time, and each part of it is a **leg** (`draw_path` draws legs); the straight arrow from the origin makes the same trip. So the numbers that give a spot's coordinates are a move from the origin to that spot (user, 2026-12-08: say it slowly, out loud, for little kids) | Part 0.1, "Where is a spot?" and "One axis at a time" |
| move / point | a vector is a move, a point is a place; both are bold lowercase letters, $\mathbf{v}$, $\mathbf{p}$. A vector is called a point when we mean: start at the origin, go those distances in those directions, and the place where you stop is the point (user, 2026-12-08) | Part 0.1, after the walks one axis at a time |
| robot move: known move, supply move, exploration move; kit | a vector a robot rides, for any minutes, forward or back, so it can take the robot anywhere along its line through the base. Always with a word in front, never a bare "move" and never "mode" (user, 2026-11-24), because *to move* is also the verb: the rover of Modules 1 and 2 has **known moves** $\mathbf{a}$, $\mathbf{b}$; in Module 3 the supply robot has **supply moves** $\mathbf{s}_1, \mathbf{s}_2$ and each explorer one **exploration move** $\mathbf{e}$; "robot move" is the general name (defined in Module 3, Part 3.0, informally, with examples). A robot's moves are its **tool kit** (Module 3, Parts 3.0 to 3.5: mix and match the tools), which Part 3.5 renames its **move kit** (user, 2026-11-24), so Module 4's "Kit of Moves" is obvious | Module 1, Part 1.0 (known move); Module 3, Part 3.0 (robot move, supply move, exploration move, kit) |
| linear combination, weights, coefficients | a sum of vectors, each scaled by a scalar: $c\mathbf{a} + d\mathbf{b}$, in Python `c * a + d * b`. The scalars are its **weights**, also called its **coefficients**; the lessons reason with "weights". Every trip of the rover is a linear combination of its known moves (the story says minutes, the math says weights). With more vectors, $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_k\mathbf{v}_k$, indexed from 1 | Module 1, Part 1.0; gathered in Module 1's "The names for this" |
| system of linear equations, unknowns, solution | equations that must all be true at the same time, in which the unknowns are only scaled and added; the **unknowns** are the letters being looked for, the **solution** the numbers that make every equation true. Finding the weights of a linear combination that reaches a spot is solving one: one equation per entry, the weights as its unknowns ($c + 3d = 7$, $2c + d = 4$). Books often call the unknowns $x$ and $y$; Module 1 keeps $c$ and $d$ | Module 1, Part 1.2 |
| elimination | solving a system by hand: combine two equations so that one unknown disappears, solve for the other, then go back | Module 1, Deep 0 |
| rule, identity rule | a **rule** takes values in and gives one back: $\lambda x.\, 2x$ in math, `lambda x: 2 * x` or a `def` in Python (Lambdas, below). The **identity rule** (or identity function), $\lambda x.\, x$, gives back exactly what it gets: the rule that changes nothing, as adding $\mathbf{0}$ and multiplying by 1 change nothing. The identity matrix waits for the special matrices (scratch (159)) | Module 1, Part 1.1 |
| prodigy, genius, math user (math minor), math major | the four grades of exercises and exercise sets, **easiest to hardest** in that order (user, 2026-11-25); "math minor" is another name for "math user". Named after people in math's history: a **prodigy** understands early (the easiest problems, quick once the idea is seen); a **genius** brings depth and determination (problems that need sustained attention and knowledge); a **math user** has systematic mastery of the tools and applies them, modeling situations, also in other subjects such as statistics; a **math major** specializes, advances the field, and needs creativity (the hardest problems). How they map onto the coins' bronze, silver and gold, "Beyond the coins" and the Deep End is not decided yet (scratch (185)) | not yet in a lesson |
| heading | always say which: **heading in the direction of** $\mathbf{v}$ (any length); **heading toward** a point $\mathbf{q}$ (from $\mathbf{p}$, the direction of $\mathbf{q} - \mathbf{p}$); **the heading**, the unit vector for a direction, $\frac{\mathbf{q} - \mathbf{p}}{\lVert \mathbf{q} - \mathbf{p} \rVert}$ when heading toward $\mathbf{q}$. Say once that a captain's heading is a compass angle and that people also call a velocity a heading; never call a vector that may be shorter than 1 "the heading" (Deep 8 calls it `go`) | Part 0.1, Part 0.3 |
| parallel | two vectors that lie along one line through the base: one is a number times the other, $[4, 2] = 2[2, 1]$ | Module 3, Part 3.3 |
| linearly dependent, linearly independent | a vector in the span of some others is linearly dependent on them; a list of vectors is dependent when one of them lies in the span of the others, and independent when none does. In Module 3's story an explorer **depends on** the supply robot when the supply robot can reach its whole line, and is **independent** otherwise. Part 3.0 gives the math names with the story (the exploration move is linearly dependent on the supply moves, or linearly independent of them), the solutions of Parts 3.1 to 3.6 use them, and "The names for this" says them exactly, for lists too | Module 3, Part 3.0 (story and names, one vector), "The names for this" (lists) |
| redundant | a vector in the span of the others: they can already do its job, as $[2, 1]$ does the job of $[4, 2]$ | Module 3, Part 3.3 |
| trivial combination, nontrivial combination, round trip; nontrivial vector | the trivial combination has every weight 0 (staying parked) and always ends at the base; a nontrivial combination has weights that are not all 0, and one that ends at the base is a round trip, which shows the vectors are dependent. A **nontrivial vector** is one that is not the zero vector, such as a supply move that is not $\mathbf{0}$ (user, 2026-11-26, decision 8). In both uses *nontrivial* means "not all zeros"; "The names for this" says so once | Module 3, Part 3.3 (combinations, round trip, at $2\mathbf{s}_1 - \mathbf{s}_2 = \mathbf{0}$), Part 3.5 (nontrivial vector), recalled in "The names for this" |
| span | the set of all linear combinations of some vectors; also a verb, "$\mathbf{a}$ and $\mathbf{b}$ span the plane". "Everywhere the rover can reach" is the picture, "span" the math word, and the lessons say both where the idea is reasoned about; Module 3 adds the everyday word "range" | Module 2, "The name for this" |
| range (of a robot) | everywhere a robot's robot moves can take it: the same set of spots as their **span**. Say "range, or span" (user, 2026-11-24): "range" is the everyday word, "span" the math word. Later, the range of a matrix (its column space) is the same idea | Module 3, Part 3.0 |
| base | the robots' home, $[0, 0]$ (or $[0, 0, 0]$). There is only one: the places robots reach are **spots**, never "bases", since Module 4's *basis* sounds the same | Module 3, Part 3.0 |
| set of vectors | some vectors taken together: the math name for a robot's kit (its tool kit, its move kit). Said once where a kit first means it; after that, "basis" where the set is one | Module 4, Part 4.0 |
| basis, bases | a set of vectors whose span is the whole space and that is linearly independent: a move kit with just enough robot moves, none of them redundant. The plural is **bases** ("BAY-seez"); say once that it has nothing to do with the robots' base | Module 4, Part 4.0 |
| address; coordinates (with respect to a basis) | with a basis, each spot is exactly one linear combination of its vectors; that one list of weights, in the basis's order, is the spot's **address** (the story word) or its **coordinates with respect to the basis** (the math word, used in reasoning): $\mathbf{f} = 0.5\mathbf{s}_1 + 2.5\mathbf{s}_2$ has the coordinates $[0.5, 2.5]$ with respect to $\mathbf{s}_1$, $\mathbf{s}_2$. Finding them is solving a system of linear equations (`np.linalg.solve`) | Module 4, Part 4.0 (named), Part 4.2 (solved) |
| standard basis | $\mathbf{e}_1 = [1, 0]$, $\mathbf{e}_2 = [0, 1]$ (in 3D, $[1, 0, 0]$, $[0, 1, 0]$, $[0, 0, 1]$); a spot's coordinates with respect to it are its own numbers, which is why Module 0's x-coordinate and y-coordinate are called coordinates. Its $\mathbf{e}$ is not an explorer's exploration move, and the lesson says so | Module 4, Part 4.0 |
| right-handed, left-handed | a set of axes is **right-handed** if, with the right hand, index finger along $x$ and the other fingers toward $y$, the thumb points along $z$; **left-handed** if only the left hand fits. Flipping any one axis changes the handedness. The course's axes ($z$ up) and Roblox's ($y$ up) are both right-handed; `plot_tool`'s `right_hand_model` (left hand: $y$ flipped) and `right_hand_rule` (third set: $z$ flipped) show left-handed ones | Part 0.1 |
| point rule, curl rule | two ways to say the right-hand rule: the **point rule** (index finger along $x$, other three fingers toward $y$, thumb along $z$) and the **curl rule** (fingers curl from $x$ toward $y$, thumb along $z$; seen from above, counterclockwise) | Part 0.1 |

- A new word is **bold** where it is defined, and explained right there, in
  plain words. Hyphenated words get one sentence on what kind of word they are.
- **Official names, then plain use** (user, 2026-11-26). When a lesson introduces a
  concept or an operation, it uses the official name ("matrix multiplication
  distributes over matrix addition", not only a kid word), sets the convention the
  course follows, and says how mathematicians and programmers write and use it.
  The introducing section then gives drawings, formulas and more words so the idea
  sinks in. After that section the name is a known word, used in the conventional
  way, which keeps the mathematics clear. Where the name comes is a prose choice,
  whatever teaches best (user, 2026-11-27): announce it first, as an attention
  grabber and a handle that brings back context across several sittings ("Today:
  eigenvectors"), above all when the idea takes several sections; or build the idea
  first and close with "Those vectors, then, are called linearly independent."
  After its introduction, a big word is used when the lesson needs accuracy,
  precision and specificity, or as a chance to review it ("recall: scalar
  multiplication distributes over matrix addition"); elsewhere plain words are fine,
  since big words everywhere feel pompous (user, 2026-11-27). In natural languages
  words mostly get longer to cover more complex concepts: the long word earns its
  place where the concept needs that coverage.
  Kid words and picture words are free in
  problem setups, stories and titles; when the lesson talks math (reasoning,
  rules, solutions) it uses the math words. Moving from everyday or impressionistic
  words to a mathematical model is often the hard part, so lessons keep both and
  show the move from one to the other.
- Indexing: see "Indexing from 0 or from 1, counting from 1" below. It matters.
- Lambdas: Module 1, Part 1.1 writes rules as $\lambda x.\, 2x$ and in Python as
  `double = lambda x: 2 * x`, next to the `def` version. Naming a lambda is on purpose
  (a rule is a value you can name); ignore PEP 8's E731 in the lessons, and exempt
  the notebooks from it if a style checker is ever added.

## Named theorems

A theorem the course states gets a short name, and a lesson writes it in bold as
**Theorem: ordering of Lp norms.**, in plain text with no math, so a reader can search a page
for it. A well-known name keeps its "The" and its capitals, **Theorem: The Triangle Inequality (for vector
addition).**, **Theorem: The Equivalence of Norms.**; a minor, obvious or course-made one is short and
lowercase, without "The": **Theorem: ordering of Lp norms.** (user, 2026-12-29: "use "The" if it is a well
known and used name. without The if it is minor/obvious/our-own"). Never number theorems ("theorem 0"): a numbered list of facts
restarts in every section, and the number means nothing outside it. Every later mention
writes the same words, "Theorem: ordering of Lp norms", in lessons, teacher guides, bank
problems and keys, so a search finds them all; a bank problem also states the fact itself,
since it must read on its own (user, 2026-12-29: "Can we give them short names "ordering of
lp-norms" if they don't have normal names? and the bolded name can be searched for "Theorem:
ordering of lp-norms""; "if it's a identifiable/searcheable theorem, it should say "Theroem:
such and such" when referring to it"). Module 0's theorems: ordering of Lp norms and one
nonzero slot (Part 0.3); The Equivalence of Norms, scaling a norm, and The Triangle Inequality (for vector addition)
(Deep 7; user, 2026-12-29: "yes, you'd use "Theorem: The Triangle Inequality(for vector addition)"", which
settles scratch (163); coins M 0.2.11 and M 0.3.10 stay silent about it). Module 0 also has
the sign rule (Part 0.4, under its heading "The sign rule"), and teacher guide 00 names the theorems on random
cosines (one vector is enough; mean 0 and variance one over n; the exact density; almost normal; The
Concentration of Measure (on the sphere); exponentially many nearly orthogonal vectors). Module 3: three
vectors in the plane are dependent (Part 3.5), round trips and dependence, and the zero vector makes a list
dependent ("The names for this"). Module 4: exactly one address (Part 4.0). Modules 1, 2 and 5 state no
named theorem: the properties of vector addition (Part 0.2) and the rules of the matrix product (Part 5.9)
keep their official sentences (Words, "associative, distributive, commutative"), the Pythagorean theorem is
school math (`docs/assumed-knowledge/`), and the Check yourself questions and Explore problems that ask for a
theorem ($[3, 1, 1]$, $[3, 5, 1]$, $[4, 1, 1]$) do not name it, so as not to give the answer away (review of
2026-12-29).

## Indexing from 0 or from 1, counting from 1

The course indexes in **two** ways, and kids must always know which one is in play
(decided 2026-11-22). An ordinal that picks one thing out of a list (Module 0, Part 0.2,
coin M 0.1.0, Python's `knight[0]`, entry 1 of a vector) is an **index**, and it is
*indexing*, not counting (user, 2026-12-08); "count" means only how many ("a vector of 5
entries"). Make a big deal of it: in the lessons it has its own section with exercises
early in Module 0 (scratch (143)), every place where both meet says which is which, and
the lessons say often that two ways of indexing exist and that indexing from 0 is the
more common one.

| What | Indexed from | Examples |
| --- | --- | --- |
| Chapters, sections, subsections: modules, parts, Mastery Coins, Deep End problems, the third number of a `%%your_turn` name | **0** | Module 0; Part 0.0, 0.1, …; M 0.1.0, M 0.1.1, …; Deep 0, Deep 1, …; `%%your_turn 0.2.0` |
| Python (and NumPy) indexing | **0** | `knight[0]` is the first number; the last of 5 is `knight[4]` |
| Math (LaTeX): entries and subscripts | **1** | entry 1 is the first number; $v_1$, $a_k$, $\lVert \mathbf{v} \rVert_p$'s $v_1, \dots, v_n$ |
| Rows and columns of a matrix, in math and in `draw_product(A, B, entry=(i, j))` | **1** | row 1, column 1 is Python's `M[0, 0]`; $m_{1,1}$; $A_{1\cdot}$, $B_{\cdot 1}$; the pictures say "row 1", "column 1" |

- So entry $i$ is Python's `[i - 1]`, and Python's `[i]` is entry $i + 1$. Say so
  wherever code reaches into a vector that the math names by entries.
- In Module 0's indexing section (the one subsection that hammers this in),
  convert only with real small numbers, never a letter: $v_1$ is `v[0]`, $v_2$ is
  `v[1]`, $v_3$ is `v[2]`, and back (`v[2]` is $v_3$), drilled until it is easy.
  Elsewhere, letters are fine (Part 0.4's $a_1 b_1 + \dots + a_k b_k$).
- The memory hook for kids (user, 2026-12-08): "If we say *Part* (or chapter, section,
  coin), that is indexing from 0. If we say *entry*, that is indexing from 1. Python
  indexes from 0."
- Numbered list items are indexed from 0 too (decided 2026-11-22, "consistency is
  important"): the questions of a Deep End problem, the proficiency check, a
  "Your turn" list, the teacher guide's worked examples. Write `0.` for the first
  item. Markdown keeps the start, checked 2026-11-22: Quarto's HTML gets
  `<ol start="0">`, the PDF `\setcounter{enumi}{-1}`, and Jupyter's renderer
  (marked) writes `start="0"`, which JupyterLab's sanitizer keeps. Colab is untested.
- `check-coins` and `check-your-turn` enforce it: in each part the coins
  (`M 0.1.0`, `M 0.1.1`, …) and the `%%your_turn` names (`0.2.0`, `0.2.1`, …)
  are indexed from 0, in order. Bronze coins are 0 to 4, silver 5 to 7, gold 8 and up.
