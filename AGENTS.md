<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# AGENTS.md

Instructions and a map for AI coding agents (and people) working in this
repository. Read it before changing anything; **keep it up to date** (see the
last section).

**admath** holds *Linear Algebra Circle*, a linear algebra course for advanced
5th graders taught math-circle style next to an intro ML class. Kids work in
Jupyter notebooks, mostly in Google Colab, and draw with a small library,
`vecdraw`, that ships an interactive "Angle Explorer". The notebooks also
render to a website and PDFs with Quarto.

## Main threads

Work in this repository runs in three named threads (decided 2026-11-27). Every
task, scratch item and commit belongs to one of them; say which when it is not obvious.

| Thread | What it is | Where it lives | Plan |
| --- | --- | --- | --- |
| **LA course** | Keep developing the linear algebra course: the modules, their teacher guides, the conventions in this file, `vecdraw`, `plot_tool`, the site and the tools that build it | `notebooks/`, `python/`, `explorer/`, `tools/`, the site pages | `docs/todo/scratch.todo.md`, thread "LA course" |
| **Problem Catalog** | Ingest problem collections and research to build classical linear-algebra problem catalogs: problems with solutions, graded easy to hard (prodigy, genius, math user, math major) in a shallow hierarchy, with documented algorithms that generate fresh problems | to be decided (scratch (187)); research in `docs/research/` | scratch, thread "Problem Catalog" ((185), (187)) |
| **FOE** | The Fountain of Exercises: a growing project that recommends problems from the catalogs with spaced repetition, later personalized, backing off to smaller inspiring problems when a kid is stuck | to be decided (scratch (188)) | scratch, thread "FOE" ((188)) |

The LA course thread uses the catalogs for its exercises and fresh sets; FOE draws on
the catalogs and on what the Course teaches. Kids' data in FOE stays private (scratch (188.1)).

## Rules that never bend

1. **Don't change the lessons by accident.** Math content, lesson wording and
   Mastery Coin ids (`M <module>.<part>.<n>`, e.g. `M 0.4.9`) only change when the task says so.
2. **Follow the [Style](#style) section** for notation, fonts, symbols, words,
   color and hover hints. Vectors are rows; a matrix is a stack of row vectors.
   In 3D, **z is up** (plotly's and most math books' way, decided 2026-11-22),
   except in Roblox problems, which keep Roblox Studio's numbers, where y is up (see Style, Fonts).
3. **Committed notebooks carry no outputs.** Kids predict before they run.
   `make strip` removes outputs; never let Quarto execute `notebooks/` in place.
4. **`python/src/vecdraw/__init__.py` is read by 10-year-olds.** No decorators,
   comprehensions, lambdas or type tricks in the drawing functions; plain loops,
   plain names, a comment per idea. Don't add `__all__`. This rule is about the
   library, not the lessons: a lesson may teach lambdas (Module 1 does).
5. **In the explorer, blue and orange mean only the sign of the inner product.**
6. **Ask the user first** before pushing, creating or changing remotes, publishing
   anything (site, package), changing licenses, or rewriting pushed history.
7. **Every file carries the copyright notice and its license line** (`make copyright`):
   CC BY-NC-SA 4.0 for the lessons, the CAehi.us Property License 1.0 for `inputs/`, Prosperity 3.0 for the rest.
8. **Small commits, one concern each.** Run `make check` before committing.
9. **Every commit an agent makes names the exact model that made it**, as two
   trailers at the end of the message: a `Co-Authored-By:` line with the model's
   name and version number, and a `Model:` line with the exact model id your
   harness reports. Not just "Claude" or "GPT"; the full name and version. For example:

   ```
   Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
   Model: claude-opus-5-5
   ```

   If the model changes partway through a task, each commit names the model that
   wrote it. If you cannot find out your exact model id, write `Model: unknown`
   instead of guessing. Commits are made with the repository's noreply address
   (`git config user.email`, see SECURITY.md SEC-006), never a personal one.
10. **Use open source liberally.** Borrow freely from open-source and openly
   licensed material: ideas, architectures, organizations of a subject, and
   code, for the math content and for the tools that build the course
   (decided 2026-11-20). A person filters what comes in for accuracy and for
   whether we want it. Keep each source's license and credit: note it in
   `LICENSE.md`'s "Third-party material" (or a `THIRD_PARTY_NOTICES.md` next
   to the code) and in the commit message. Our code is under Prosperity 3.0
   and the lessons under CC BY-NC-SA 4.0, so permissive sources (MIT, BSD,
   Apache, CC BY, CC0, SIL OFL) can be copied in with their notice; copyleft
   sources (GPL, LGPL, CC BY-SA) usually cannot be mixed in. Ask the user
   before copying those (rule 6 covers license changes).

## Style

**What to write** (problems first, then the question they force, the slow way, the
structure, and only then the theorem) is in `docs/COURSE_DESIGN.md`. This section
is **how it must look**.

How the lessons write math and talk to kids. It applies to the notebooks, the
teacher guides, the site pages and anything the explorer shows. New content
follows it. Old content that breaks it is a bug: fix it in its own commit
(after asking, if it changes lesson wording). When the user sets a new
convention, add it here in the same commit.

### Fonts (LaTeX)

| What | Written | Looks like |
| --- | --- | --- |
| A vector or a point | `\mathbf{a}`, `\mathbf{P}` | bold upright |
| Its unit vector (length 1) | `\hat{\mathbf{a}}` | bold with a hat |
| A number (a scalar), a scale factor, time | `c`, `d`, `t` | thin italics |
| A coordinate or an axis | `x`, `y`, `z`, as in `[x, y]` | thin italics, never bold |
| A written-out vector or point, Modules 0 to 4 | `[3, 4]` | plain numbers in square brackets with commas, like Python's `np.array([3, 4])` |
| A written-out row vector, from Module 5 on | `\begin{bmatrix} 3 & 4 \end{bmatrix}` | a 1-row matrix: a grid in tall square brackets, no commas; in code `np.array([[3, 4]])` |
| A matrix | `A`, `B`, `M` | a plain italic capital, never bold (bold stays for vectors) |
| A written-out matrix | `\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}` | a grid in tall square brackets; a column vector is a 1-column one |
| An entry of a matrix $M$ | `m_{i,j}` | a thin small letter with the row and the column below it, row first, counting from 1: the upper left entry is `m_{1,1}`, Python's `M[0, 0]` |
| Row $i$ and column $j$ of a matrix (Module 5 on) | `M_{i\cdot}`, `M_{\cdot j}` | the matrix's letter with a centered dot below it where "every column" or "every row" goes (Symbols); the entry in row $i$, column $j$ of $AB$ is `\langle A_{i\cdot}, B_{\cdot j} \rangle`, written so every time: no short names such as $\mathbf{r}_i$, $\mathbf{c}_j$ (user, 2026-11-26) |
| Inner product | `\langle \mathbf{a}, \mathbf{b} \rangle` | angle brackets |
| Length | `\lVert \mathbf{a} \rVert` | double bars |

- The same letter can be both: `x` is a coordinate in `[x, y]` but a vector in
  "find the vector $\mathbf{x}$". Decide from the sentence, never by search and replace.
- In Part 0.2's build-up ("5 apples", `5x`, `cx + dy`), `x` and `y` are *things*,
  so they stay thin; they turn bold when the lesson says they are vectors.
- Kids writing by hand draw a small arrow over a vector letter instead of bold.
- Matrices given as numbers are shown as the grid, never only as a letter (user,
  2026-11-25: "in the material render the matrix, not the letter M"), above all in
  exercises; a letter is a name for a grid already shown. From Module 5 on, Part 5.0
  says once, plainly, that the course now writes row vectors as 1-row matrices;
  Modules 0 to 4 keep their commas.
- Which way is up in 3D (decided 2026-11-22): in the course's own 3D pictures and math,
  $[x, y, z]$ has **z up**, as in plotly and most math books. Roblox problems keep Roblox
  Studio's numbers, where **y is up** (Studio must agree with the lesson), and say so
  ("The slots are $[x, y, z]$, and $y$ is up"). Module 0 says once, with two pictures of
  the same list $[3, 2, 4]$, that the two worlds put "up" in different slots. A 3D picture
  of a Roblox scene labels its axes the Roblox way.

### Symbols

- **No raised dot and no times cross for multiplication**, in math or text:
  not `\cdot`, `\times`, `·` or `×`. Both get their own meanings later (the dot and
  cross products), and kids who already use them for ordinary multiplication
  would mix them up. `check-latex` fails on them; code spans are exempt.
- A number times a number: `(3)(4)`. A number times a vector: `2\mathbf{a}` or
  `2[3, 4]`. Two lengths: `\lVert \mathbf{a} \rVert \, \lVert \mathbf{b} \rVert`.
  Division: `\div` or `\frac{}{}`. Read `5x` aloud as "five x".
- Python's `*` is the only multiplication star, and only in code. Say so
  where code first scales a vector (`2 * a`).
- Vectors and points are written with square brackets, like Python: `[3, 4]`,
  never `(3, 4)` (decided 2026-11-20). Parentheses stay for grouping, for
  multiplying numbers and for function calls. From Module 5 on, a row vector is
  written as a 1-row matrix, `\begin{bmatrix} 3 & 4 \end{bmatrix}` (Fonts).
- The matrix product is written side by side, `AB`, with nothing between, like `5x`;
  a row vector times a matrix is `\mathbf{v}A`, the vector on the left (most books
  use columns and write `A\mathbf{x}`). A number times a matrix: `2A`. In code the
  product is first `np.matmul(A, B)`, built from inner products where it first appears
  (Part 5.1), and then `A @ B`, the same thing written shorter, which the course uses from
  then on (user, 2026-11-27); say that `A * B` is element-wise.
- Lists of slot names are written in square brackets, the same shape as the numbers
  they name: [strength, stealth, armor, magic, luck] next to $[9, 3, 8, 1, 5]$.
  In plain prose, never put such a list directly before `(` or `[`: Markdown reads it as a link.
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
  `12 ÷ ((4)(4.24))`.

### Words

| Word | Meaning in this course | Where it is introduced |
| --- | --- | --- |
| slot | one position in a vector; the everyday word, used in the introduction (Part 0.0) and wherever relaxed talk is enough | Part 0.0 |
| element | the number in a slot; the math word | Part 0.0 |
| entry, entry $i$ | a position in a vector named by its number, counted from the front **starting at 1**: the first number in a vector is entry 1, so "entry 5 of $\mathbf{v}$" is its fifth number. Entry 1 is Python's `[0]`; say so where code reaches into a vector. Subscripts count the same way: $v_1$ is entry 1. Memory hook: "If we say *Part*, that is counting from 0. If we say *entry*, that is counting from 1." The course moves from "slot" toward "entry", gradually: say both once where a module first leans on slots ("the first slot, or entry 1 of the vector"), then use "entry" more and more (user, 2026-11-27) | Part 0.0, "Position names: reaching into vectors" |
| -component, -coordinate | the precise, formal name for one entry by what it means: the **x-coordinate** (also **x-component**) of $[x, y]$; the **strength-component** of the Knight vector $\mathbf{k}$. Relaxed talk, "the strength of Knight $\mathbf{k}$", means the same thing | Part 0.0, "Position names: reaching into vectors" |
| scalar, scalar multiplication | a scalar is a single number, the kind that scales a vector (as opposed to a vector, a list of numbers); multiplying a vector by a scalar, $2\mathbf{a}$ or `2 * a`, is scalar multiplication. Use the words where a lesson scales a vector or names weights | Part 0.2, the Scaling paragraph |
| scalar multiple | $c\mathbf{a}$, a scalar times $\mathbf{a}$ ($2\mathbf{a}$, $-1\mathbf{a}$, $0\mathbf{a}$); drawn from the origin it lies along the same line as $\mathbf{a}$, which Module 3 calls **parallel** | Part 0.2, right after the scaling picture; practiced again with the broken rover, Module 2, Part 2.2 |
| negative, additive inverse | $-\mathbf{x}$, read "negative x": every entry with its sign flipped, the same move backwards; also called the **additive inverse** of $\mathbf{x}$, because $\mathbf{x} + (-\mathbf{x}) = \mathbf{0}$. In reasoning say "the negative", not "the opposite" | Part 0.2, "A few more, typed out the same way", then after a Try it |
| identity (not yet) | the zero vector changes nothing when added, $\mathbf{a} + \mathbf{0} = \mathbf{a}$, and Module 0 says so without a name. "Identity" gets a whole section of its own that introduces the name, in Module 0 or, more formally, with the inverse (user, 2026-11-27; scratch (184), (159)); until then no lesson names it | not yet |
| parallelogram | a shape with four sides in which opposite sides point the same way and are just as long; the trips $\mathbf{a}$ then $\mathbf{b}$ and $\mathbf{b}$ then $\mathbf{a}$ run along its sides and meet at $\mathbf{a} + \mathbf{b}$ (the kids' "slanted box") | Part 0.2, under the order picture |
| length, norm | $\lVert \mathbf{a} \rVert$, read "the length of a" or "the norm of a": square, add, square root. **Norm** is the math word (NumPy's `np.linalg.norm`, Roblox's `Magnitude`); say it again next to length, as with orthogonal and perpendicular (scratch (165)). The $L_p$ norms are its family | Part 0.3 |
| unit vector, normalize | a vector of length 1, written $\hat{\mathbf{a}}$ ("a hat"); dividing a vector by its length to get one is normalizing it. Say "unit vector", not "length-1 vector" or "hat version" | Part 0.3 |
| origin | the point $[0, 0]$ (or $[0, 0, 0]$) where the axes cross, the kids' "home"; in code `np.array([0, 0])`, in Roblox Studio `Vector3.new(0, 0, 0)`. "Home" stays in captions, code comments and stories; reasoning says "the origin". Module 3's robots call their home the **base** | Part 0.1, the caption of the first picture |
| row vector, column vector | a vector written sideways, $[3, 4]$, is a **row vector**; written top to bottom it is a **column vector**. It is the same vector either way, and the course writes rows (rule 2), as Python prints them. From Module 5 on a column vector is a 1-column matrix (next rows) | Part 0.0, "Names matter because the order matters" |
| zero vector | the vector whose every entry is 0, written $\mathbf{0}$; as a move it goes nowhere, as a point it is the origin. Say "the zero vector" where $[0, 0]$ means that | Part 0.2, after $0[7, 2] = [0, 0]$ |
| acute, right, obtuse, straight angle | an angle less than $90^\circ$, exactly $90^\circ$, between $90^\circ$ and $180^\circ$, and exactly $180^\circ$. Use the words wherever an inner product's sign or a view angle is read (positive inner product: acute; zero: right; negative: obtuse) | Part 0.4, the sign table |
| orthogonal | perpendicular: two vectors whose inner product is 0, a right angle. Say both words, again and again (scratch (165)) | Part 0.4, after the sign table |
| element-wise | adjective: one element at a time, each with its partner in the same slot (adding, subtracting, scaling); for matrices, each entry with the entry in the same row and column, as NumPy's `A * B` and `A + B` do | Part 0.0, "A new word"; matrices in Module 5, Part 5.8 |
| matrix, row, column, shape | a **matrix** is a table of numbers in rows and columns, a stack of row vectors of the same length (rule 2); a **row** goes across, a **column** goes down; its **shape**, said rows first, is "$m$-by-$n$" ("2-by-3"), and kids type it as a list, `[2, 3]` (NumPy writes `(2, 3)`) | Module 5, Part 5.0 |
| entry of a matrix | named by its row and its column, the row first, both counting from 1: row 2, column 3 is $m_{2,3}$ in math and Python's `M[1, 2]`; a whole row is $M_{2\cdot}$, `M[1, :]`, a whole column $M_{\cdot 3}$, `M[:, 2]` (Symbols) | Module 5, Part 5.0 (entries, in a "Remember..." box), Part 5.1 (rows and columns, in another) |
| column vector, 1-row matrix | a **column vector** is a matrix with one column; a row vector written as a matrix is a 1-row matrix (Fonts) | Module 5, Part 5.0 |
| product (of matrices), compatible | row $i$ of the left matrix and column $j$ of the right one give their inner product, $\langle A_{i\cdot}, B_{\cdot j} \rangle$, in row $i$, column $j$ of $AB$ (always written so, no short names); in code `np.matmul(A, B)`, then `A @ B` (Symbols); an $m$-by-$k$ times a $k$-by-$n$ is $m$-by-$n$, the shapes written above the matrices and the answer's above the pair, always with "by"; shapes that fit are **compatible**, other shapes "incompatible" | Module 5, Parts 5.1 and 5.5 |
| square, diagonal | a **square** matrix has as many rows as columns; its **diagonal** runs from the top left corner to the bottom right one. Module 5 says "the matrix with 1s on its diagonal" and never yet names it: identity, inverse, triangular, permutation, eigenvector and eigenvalue wait for the special matrices (scratch (159)) | Module 5, Parts 5.4 and 5.6 |
| associative, distributive, commutative | a rule is **associative** when grouping does not matter, $(AB)C = A(BC)$; **distributive** when a product spreads over a sum, $A(B + C) = AB + AC$; **commutative** when order does not matter, $(3)(4) = (4)(3)$. Vector addition is commutative and associative, and scalar multiplication distributes over vector addition, $c(\mathbf{a} + \mathbf{b}) = c\mathbf{a} + c\mathbf{b}$; each comes with its number version ($3 + 4 = 4 + 3$). For matrices each is shown on an example and checked with `@` before it is named, and then said in its official sentence (Official names, then plain use): "matrix multiplication is associative", "matrix multiplication distributes over matrix addition" ("over", never "into"), "scalar multiplication distributes over matrix addition", $c(M + N) = cM + cN$, "matrix addition is commutative", "matrix multiplication is not commutative". Part 5.9 ends with a table of every rule, in words and in symbols | Part 0.2 for vectors (the order picture, "Many routes, one place", the distributive rule before the $2(\mathbf{a} + \mathbf{b})$ cell and in M 0.2.9); Module 5, Part 5.9 for matrices |
| stays on its line, comes back unchanged | a row $\mathbf{v}$ that is not the zero vector **stays on its line** under a square matrix $M$ when $\mathbf{v}M$ is a number times $\mathbf{v}$ (on the same line through $\mathbf{0}$: maybe flipped, stretched, shrunk, or shrunk all the way to $\mathbf{0}$); it **comes back unchanged** when $\mathbf{v}M = \mathbf{v}$. Never "a row the matrix does not turn" (user, 2026-11-26). The eigenvector idea, unnamed until the special matrices | Module 5, Part 5.7 |
| dimension | the number of slots; not "space" | Part 0.0 |
| plane | the graph paper made endless in every direction: every spot $[x, y]$, written $\mathbb{R}^2$ ("R two": $\mathbb{R}$ for the real numbers, 2 for the number of slots). "Flat sheet, or a plane" for a while where the idea is new (user, 2026-11-27), then just "plane"; older text that says "flat sheet" or "flat paper" alone is updated to that, in 2D and for a plane in 3D (scratch (176), decided) | Module 2, "The name for this" |
| inner product | $\langle \mathbf{a}, \mathbf{b} \rangle$; the only name the course uses. "Dot product", the centered dot and the times sign appear once, in Part 0.4's note on other books' names and symbols (`np.dot` stays in code) | Part 0.4 |
| move / point | a vector is a move, a point is a place; both are bold | Part 0.1 |
| robot move: known move, supply move, exploration move; kit | a vector a robot rides, for any minutes, forward or back, so it can take the robot anywhere along its line through the base. Always with a word in front, never a bare "move" and never "mode" (user, 2026-11-24), because *to move* is also the verb: the rover of Modules 1 and 2 has **known moves** $\mathbf{a}$, $\mathbf{b}$; in Module 3 the supply robot has **supply moves** $\mathbf{s}_1, \mathbf{s}_2$ and each explorer one **exploration move** $\mathbf{e}$; "robot move" is the general name (defined in Module 3, Part 3.0, informally, with examples). A robot's moves are its **tool kit** (Module 3, Parts 3.0 to 3.5: mix and match the tools), which Part 3.5 renames its **move kit** (user, 2026-11-24), so Module 4's "Kit of Moves" is obvious | Module 1, Part 1.0 (known move); Module 3, Part 3.0 (robot move, supply move, exploration move, kit) |
| linear combination, weights, coefficients | a sum of vectors, each scaled by a scalar: $c\mathbf{a} + d\mathbf{b}$, in Python `c * a + d * b`. The scalars are its **weights**, also called its **coefficients**; the lessons reason with "weights". Every trip of the rover is a linear combination of its known moves (the story says minutes, the math says weights). With more vectors, $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_k\mathbf{v}_k$, counting from 1 | Module 1, Part 1.0; gathered in Module 1's "The names for this" |
| system of linear equations, unknowns, solution | equations that must all be true at the same time, in which the unknowns are only scaled and added; the **unknowns** are the letters being looked for, the **solution** the numbers that make every equation true. Finding the weights of a linear combination that reaches a spot is solving one: one equation per entry, the weights as its unknowns ($c + 3d = 7$, $2c + d = 4$). Books often call the unknowns $x$ and $y$; Module 1 keeps $c$ and $d$ | Module 1, Part 1.2 |
| elimination | solving a system by hand: combine two equations so that one unknown disappears, solve for the other, then go back | Module 1, Deep 0 |
| rule, identity rule | a **rule** takes values in and gives one back: $\lambda x.\, 2x$ in math, `lambda x: 2 * x` or a `def` in Python (Lambdas, below). The **identity rule** (or identity function), $\lambda x.\, x$, gives back exactly what it gets: the rule that changes nothing, as adding $\mathbf{0}$ and multiplying by 1 change nothing. The identity matrix waits for the special matrices (scratch (159)) | Module 1, Part 1.1 |
| prodigy, genius, math user (math minor), math major | the four grades of exercises and exercise sets, **easiest to hardest** in that order (user, 2026-11-25); "math minor" is another name for "math user". Named after people in math's history: a **prodigy** understands early (the easiest problems, quick once the idea is seen); a **genius** brings depth and determination (problems that need sustained attention and knowledge); a **math user** has systematic mastery of the tools and applies them, modeling situations, also in other subjects such as statistics; a **math major** specializes, advances the field, and needs creativity (the hardest problems). How they map onto the coins' bronze, silver and gold, "Beyond the coins" and the Deep End is not decided yet (scratch (185)) | not yet in a lesson |
| heading | always say which: **heading in the direction of** $\mathbf{v}$ (any length); **heading toward** a point $\mathbf{Q}$ (from $\mathbf{P}$, the direction of $\mathbf{Q} - \mathbf{P}$); **the heading**, the unit vector for a direction, $\frac{\mathbf{Q} - \mathbf{P}}{\lVert \mathbf{Q} - \mathbf{P} \rVert}$ when heading toward $\mathbf{Q}$. Say once that a captain's heading is a compass angle and that people also call a velocity a heading; never call a vector that may be shorter than 1 "the heading" (Deep 8 calls it `go`) | Part 0.1, Part 0.3 |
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
- Counting: see "Counting from 0, counting from 1" below. It matters.
- Lambdas: Module 1, Part 1.1 writes rules as $\lambda x.\, 2x$ and in Python as
  `double = lambda x: 2 * x`, next to the `def` version. Naming a lambda is on purpose
  (a rule is a value you can name); ignore PEP 8's E731 in the lessons, and exempt
  the notebooks from it if a style checker is ever added.
- Mastery Coins: `### Mastery Coins 0.3`, then each coin as its own heading
  `#### M 0.3.0` with the problem below it (`check-coins` enforces the shape).
- Coin templates (Module 0, decided 2026-11-22): each coin sits in its own markdown
  cell, followed by its own code cell, a template to try or check the answer: the
  call that fits the problem, `___` where the kid's answer goes, labeled prints, and
  a first line `# Fill in every ___ before you run this cell.` Bronze templates are
  nearly complete, silver ones shorter, gold ones only a start; never give the
  answer away in the template's shape. A coin with no cell says **(on paper)** at
  the start of its problem. `check-coins` enforces the layout in the parts listed in
  its `TEMPLATE_PARTS`; teacher guide 00's "Check the key" fills every template's
  blanks from `TEMPLATE_ANSWERS`, runs it (and its commented "To check" lines), and
  fails if a template breaks.
- Extra material that is not on the coin track goes in a
  `### Beyond the coins: …` section after the part's coins, with its answers
  in the teacher guide and checked in its "Check the key" cell.
- "Predict, then run": text before a code cell asks for a prediction. Two
  magics can hold the answer back (`vecdraw/_predict.py`, loaded by the setup
  cell): `%guess_first 2 * a` asks for a guess on the first run and shows the
  value on the next; `%%your_turn 0.5.0` on a "Your turn" cell runs it only once
  the kid has changed the code. The name is module, part, and which "Your turn"
  of that part it is, counting from 0; never a cell number. Use them only where they help.
- "Your turn": an exercise inside a part is followed by its own code cell, the
  kid's workspace, never an instruction to edit an example further up. In
  Modules 0 and 1 that cell starts as a copy of the example (the seven-segment
  cell already draws a 7 to change into a 4); later, a skeleton with `# change me` marks.

### Counting from 0, counting from 1

The course counts in **two** ways, and kids must always know which one is in
play (decided 2026-11-22). Make a big deal of it: in the lessons it has its own
section with exercises early in Module 0 (scratch list (143)), and every place
where both meet says which is which.

| What | Counts from | Examples |
| --- | --- | --- |
| Chapters, sections, subsections: modules, parts, Mastery Coins, Deep End problems, the third number of a `%%your_turn` name | **0** | Module 0; Part 0.0, 0.1, …; M 0.1.0, M 0.1.1, …; Deep 0, Deep 1, …; `%%your_turn 0.2.0` |
| Python (and NumPy) indexing | **0** | `knight[0]` is the first number; the last of 5 is `knight[4]` |
| Math (LaTeX): entries and subscripts | **1** | entry 1 is the first number; $v_1$, $a_k$, $\lVert \mathbf{v} \rVert_p$'s $v_1, \dots, v_n$ |
| Rows and columns of a matrix, in math and in `draw_product(A, B, entry=(i, j))` | **1** | row 1, column 1 is Python's `M[0, 0]`; $m_{1,1}$; $A_{1\cdot}$, $B_{\cdot 1}$; the pictures say "row 1", "column 1" |

- So entry $i$ is Python's `[i - 1]`, and Python's `[i]` is entry $i + 1$. Say so
  wherever code reaches into a vector that the math names by entries.
- In Module 0's counting section (the one subsection that hammers this in),
  convert only with real small numbers, never a letter: $v_1$ is `v[0]`, $v_2$ is
  `v[1]`, $v_3$ is `v[2]`, and back (`v[2]` is $v_3$), drilled until it is easy.
  Elsewhere, letters are fine (Part 0.4's $a_1 b_1 + \dots + a_k b_k$).
- The memory hook for kids: "If we say *Part* (or chapter, section, coin), that is
  counting from 0. If we say *entry*, that is counting from 1. Python counts from 0."
- Numbered list items count from 0 too (decided 2026-11-22, "consistency is
  important"): the questions of a Deep End problem, the proficiency check, a
  "Your turn" list, the teacher guide's worked examples. Write `0.` for the first
  item. Markdown keeps the start, checked 2026-11-22: Quarto's HTML gets
  `<ol start="0">`, the PDF `\setcounter{enumi}{-1}`, and Jupyter's renderer
  (marked) writes `start="0"`, which JupyterLab's sanitizer keeps. Colab is untested.
- `check-coins` and `check-your-turn` enforce it: in each part the coins
  (`M 0.1.0`, `M 0.1.1`, …) and the `%%your_turn` names (`0.2.0`, `0.2.1`, …)
  count from 0, in order. Bronze coins are 0 to 4, silver 5 to 7, gold 8 and up.

### Doing: something to do every few paragraphs

Kids learn by doing, so the lessons never make them read for long (decided 2026-11-22).

- In Modules 0 to 2, an **active bit** comes at least every 3 paragraphs, and after
  almost every new idea; later modules need fewer. Each takes a minute or two and is
  about the idea just shown, silly or serious.
- Each kind has a fixed bold label at the start of its paragraph, so `check-active`
  can count them: **Try it.** (a code cell of 1 to 3 lines, often `%guess_first`),
  **On paper.** (draw, sort, circle, fill in), **Stand up.** (move or point with your
  body), **With a partner.** (a quick game), **Silly time.** (a funny twist on the
  same idea). **Stand up.** is for the first sections only, where moving the body
  builds intuition for vectors, above all in 3D; once the concepts are established
  (after Module 0, and the 3D pictures of Module 3), stop using it (user,
  2026-11-27). No "Talk about it." either: use **With a partner.** or a Check
  yourself cell instead. "**Your turn.**" and the Mastery Coins count too. The label is an
  invitation, not an order (Prose).
- **Check yourself $[m, p, n]$.** (decided 2026-11-22): a question whose answer a kid
  writes down and a teacher may check gets an id, a vector counting from 0 like
  everything else: module, part, and which question of that part. The kid answers in
  the code cell right below, which starts with the same id as code,
  `Check_Yourself = [1, 1, 0]`, so the id travels with the answer in the notebook a
  kid hands in. The cell takes the answers in blanks and prints each next to
  Python's own (`print("f(3): you said", my_f_of_3, "  Python says", f(3))`); a
  yes-or-no answer is `True` or `False`. Prefer this to **On paper.** whenever the
  answer can be typed (user, 2026-11-22: being active mostly means producing answers
  in cells); keep **On paper.** for drawing, sorting and circling. The end-of-module
  "Check yourself" questions use the same ids, numbered with the part they check, in
  one sequence per part. A module's warm-up ("## Warm-up", before Part $m$.0) opens
  Part $m$.0's sequence: its questions take part number 0 and come first, and Part
  $m$.0's own ids follow them (Module 1's warm-up is $[1, 0, 0]$, Part 1.0's first
  question $[1, 0, 1]$). `check-your-turn` enforces label, first line, order and
  uniqueness.
- **Silent exercises** (user, 2026-11-26). An exercise may foreshadow an idea that a
  later lesson names (a decomposition, rows that depend on each other, a special
  matrix): it shows the idea and may ask the kid to derive, compute or discover
  things about it; it does everything but name it or formally define it ("silent
  about the decomposition to come"). Exercises are the only place
  where the course stays silent on purpose; everywhere else it names things
  (Words, "Official names, then plain use"). The teacher guide marks each silent
  exercise and says what it foreshadows. The Deep End need not be silent: its
  "*This leads to: ...*" lines point to the future section by name, without
  introducing the concept there (user, 2026-11-27). A name inside a coin is fine;
  when in doubt, link to the section that defines it.
- No promises a kid has to hold in their head: not "you will see that in a moment",
  "Part 0.2 tells you why", "later" or "next time". Show it right there, or leave it out.
- `check-active` reports reading runs longer than 3 paragraphs in Modules 0 to 2
  (the Deep End is not counted); it only warns for now.
- **Prints.** A code cell has 1 or 2 prints. With 3 or more, every print starts with
  a label that says what it shows, `print("3 * 5 is", 3 * 5)`, so a kid can match
  each output line to its question. Often it is better to split the cell (one
  prediction each). `check-active` fails on unlabeled prints in the modules listed
  in its `STRICT_PRINTS` (each module joins once it is done) and warns elsewhere.
- **The blank, `___`.** An exercise's skeleton keeps the print's label and leaves
  `___` (three underscores) where the kid's answer goes:
  `print("3 * 5 is", ___)   # fill in the blank: 3 * 5`, with a first line
  `# Fill in every ___ before you run this cell.` The setup cell defines `___`
  (`vecdraw/_blank.py`): an unfilled cell runs and prints "(This is an empty blank.
  Find the ___ in your code, delete it, and type your answer in its place.)", and
  every vecdraw function answers it the same way. Put `___` where a whole answer
  goes, not inside a longer expression. `check-your-turn` allows it only in an
  exercise's cell (after a "Your turn", a **Try it.** or a coin, or in a
  `%%your_turn` cell); the answers live in the teacher guide.

- **Tools built for later.** When a kid builds something in one part that a later part
  uses (Module 3, Part 3.3's `supply(c, d)`), the building cell ends with checks,
  `check_tool("supply", supply(1, 1), [6, 3])`, a few unit tests with different inputs
  (pick ones the skeleton fails), and the text says what the checks are. Each later
  cell that uses the tool starts with `needs_tool("supply", "Part 3.3")`, so a kid who
  skipped or broke the tool sees a red message right where it matters, saying which
  part to finish (decided 2026-11-22). In a build both only print, since nobody fills
  the skeleton in; a later cell's output in a build can then be wrong, so prefer
  lesson-made rules (a lambda) in cells whose output the site must show.

### The Admath worksheet problem bank

The modules are **the book**, where kids are taught; the **Admath worksheet problem bank** (the
worksheet problem bank, or the bank, for short) next to each module is where they work and explore
(user, 2026-12-05, named 2026-12-07; design: `docs/superpowers/specs/2026-12-05-worksheets-design.md`). It is ours, not to be confused with The
CAheius Matrix Problems, the user's private collection. `notebooks/part_N_problem_bank.ipynb` holds
Module N's practice problems, and `notebooks/part_N_problem_bank_teacher_key.ipynb` their answers,
on the teacher site only. `check-problem-bank` enforces the shape. The word **worksheets** is kept
for the generated homework that draws its problems from the bank, the Admath worksheet assignments
(next section): build the bank so that it can feed them.

- The bank teaches nothing new. Every problem is new: its numbers and its situation differ from
  the book's and from every other problem's. It needs only what the book has taught by its
  section (a problem in section a.b.c may use anything taught up to and including a.b.c, never
  later), with friendly numbers (whole numbers first; lengths that come out whole).
- **Every problem stands on its own**, so a generator can lift it alone into a worksheet: no
  "the previous problem", "the same vectors as above" or a setup shared by several problems; its
  text names all its numbers, and its code cell defines everything it uses.
- Its sections are the book's **deepest sections**: in each `## Part m.p`, the Part's opening
  text before its first `###` heading is sub-section 0, and the `###` headings inside the Part
  (not "Mastery Coins" headings or the coins under them, not "About this notebook") are
  sub-sections 1, 2, ... in order. A section's id is `a.b.c`, module, part and sub-section, all
  counting from 0. The bank repeats each `## Part m.p: Title` heading and gives every deepest
  section a heading with its id and the book's title, `### 0.4.0: The inner product: sign and size`
  (the opening takes the Part's title), `### 0.4.2: The sign rule`, each opening with one line
  that points back ("Book: Part 0.4, "The sign rule".").
- Each deepest section holds 12 to 36 problems (user, 2026-12-07: "1-3 dozens"), more in early
  sections and core skills, since every later worksheet reviews them; varied in setting,
  dimension and kind, easy staircases first and harder starred ones after. As a module goes on,
  its problems use more and more of the earlier sections too.
- **Keep feeding the bank** (user, 2026-12-07: "always integrate interesting new problems"):
  whenever a lesson is extended or a new source brings an interesting problem idea, add new
  problems to the bank's section that teaches the skill, in the same commit or the next, and
  regenerate the assignments (`make assignments`). Ideas only from outside sources, never their
  wording or numbers.
- Problem ids: `#### P a.b.c.n`, n counting from 0 within the section; one problem per heading, in
  a markdown cell of its own. Stars follow the id, escaped so Markdown shows them:
  `#### P 0.4.2.13 \*` for more recall or work, `\*\*` for much more. Most problems have none.
- Three kinds, each named at the start of its problem, each followed by a code cell:
  **(on paper)**, whose cell is a typed answer, `# Fill in every ___ before you run this cell.`
  and labeled prints of blanks, **never printing Python's own answer** (that would give it away);
  **(code)**, a short skeleton with `___` or `# change me`; and **Explore.**, an open problem with
  an empty cell, where the key says what a kid should notice. Print labels start with the
  problem's id: `print("P 0.4.2.13, the inner product:", ___)`.
- The key repeats the bank's headings, with a table `| Problem | Answer | Notes |` in each deepest
  section, one row per id. At its top: how many problems, how many starred, the count per
  section, and "Ideas from the collection: N" with their numbers. In the Notes, **"Also uses:
  0.2.0, 0.3.0."** names the earlier sections whose skills a problem needs besides its own (the
  worksheet generator and the teacher use it; `check-problem-bank` checks that each id is a
  section of the bank before the problem's own). The notes credit each idea borrowed from The
  CAheius Matrix Problems ("Idea from The CAheius Matrix Problems 1.3.1.1"; chapters 1 to 3 only,
  ideas restated, never wording) and mark silent exercises. Before its "Check the key" cell come
  the key's data cells, a few per Part (`ANSWERS`, `WANTS`, `AFTER` and more numbers the Answer
  column states); the "Check the key" cell fills each problem cell's blanks from `ANSWERS`, runs
  it, compares, and ends with "All N checks passed.".

### The Admath worksheet assignments

The **Admath worksheet assignments** hand the bank out as homework (user, 2026-12-07; design:
`docs/superpowers/specs/2026-12-07-worksheet-assignments-design.md`): one assignment for each
deepest section a.b.c of the book, `## Assignment a.b.c: Title`, with **Old**, review problems
drawn from every section before a.b.c in the whole course, and **New**, problems of a.b.c spread
through its staircase. `notebooks/part_N_worksheet_assignments.ipynb` holds Module N's, and
`notebooks/part_N_worksheet_assignments_teacher_key.ipynb` their key (teacher site only).

- **Generated, never edited by hand.** `make assignments` (`tools/make_assignments.py`) writes them
  from the bank and its key; run it after any change to the bank, and commit what it writes.
  `make check-assignments` fails when a committed one differs from a fresh run. The seed and the
  sizes (6 Old, 6 New) are in `tools/assignments.toml`.
- **The draw.** Each bank problem p has a use count k, and each Old pick is drawn with weight
  e^(-k), so problems not used yet come first and a section is drawn as often as it has
  problems; New picks count as uses. NumPy's `RandomState` keeps the stream the same forever.
  Old is shown oldest section first, then in bank order.
- **What changes in a copied problem.** Its id, `P a.b.c.n`, becomes `A a.b.c.n` (counting from 0
  through Old, then New), in its heading and in its print labels; a "Beyond the coins" problem
  gets one star more than in the bank; a starred problem in Old ends with
  `*Hint: this uses Part 0.3, "Beyond the coins: other ways to measure size".*`. Everything
  else is the bank's, word for word, so a problem's wording is fixed in the bank.
- The key has one table per assignment, `| Problem | Bank id | Answer | Notes |`, with the bank
  key's Answer and Notes, and a "Check the key" cell that checks every row's order and section.

### Prose

The lessons are English prose that happens to contain a second language of
pictures, math and code. Write them the way a good book for kids is written:
easy to read quickly, clear about what it is saying, and pleasant to read.

- An opening or topic sentence first tells the reader what is coming: what the
  notebook, section or paragraph is about, or what they will be able to do.
  Grabbing attention (a question, a puzzle, a surprise) is one good way to do
  that, not the only one and not a must.
- One idea per paragraph. Start from what the reader already knows and then add
  the new thing (given before new).
- Signpost the way: say how a section connects to the last one ("In Part 0.1 ...,
  now ..."), and keep the items of a list in the same grammatical shape.
- Close a section with a concluding sentence when it helps the idea land: say
  what was learned, or where it leads. Not every paragraph needs one.
- Invite, don't command. "Before you run a cell, guess what it will do" is an
  invitation; "The one rule: predict, then run" is an order. Keep the
  prediction prompt that comes before code cells, but phrase it as an invitation.
- Short sentences and plain words, as everywhere in the course; connect them,
  so that the paragraph reads as one thought and not as a list of facts.
- Prefer American spelling (user, 2026-12-07): practice, color, center, -ize
  (recognize, organize), labeled, modeling, catalog, neighbor. This holds for
  the lessons, docs, our own license (the CAehi.us Property License), and code:
  names, files, settings, comments and messages ("code definitely should be
  American English", user, 2026-12-07). Only direct quotes, titles of others'
  works and others' license texts (CC BY-NC-SA, Prosperity) keep their own spelling.
- Prefer American idioms and colloquialisms too (user, 2026-12-07), as a rule and
  as a correction: a period, not a full stop; check mark and checked off, not tick
  and ticked; parentheses, not round brackets (brackets are `[ ]`); math, not maths;
  arithmetic or problems, not sums (a sum is still the answer to an addition);
  a store, not a shop, where Americans would say so; elevator, not lift; school
  year, not term or semester (user, 2026-12-07: semesters and trimesters begin in
  earnest in American middle school); 5th grade, not year 5; students or kids, not
  pupils; points or a grade, not marks; eraser, vacation, apartment, allowance;
  toward, not towards; finicky, not fiddly; $ in made-up prices. The same
  exceptions as for spelling: direct quotes, others' titles and others' license
  texts stay as they are.
- Vary "work out" (user, 2026-12-07): it is a school-system phrase, and the
  lessons should sound more and more like real conversations among
  mathematicians. Pick the word the sentence needs: **compute** or **calculate**
  a number from given numbers (an inner product, a length); **derive** a formula,
  a rule or a general fact, where a kid really builds one; **figure out** a
  puzzle or a missing piece; **solve** an equation or a system; **find** a
  vector, a point or weights. "Work out" may stay where it reads best.
- **Every kid can understand the question.** Even when a fifth grader cannot
  solve a problem, they should mostly understand what it asks. Hard questions
  (gold coins, "Beyond the coins", the Deep End) get a picture, a worked example
  with other numbers, or simpler words where the asking itself is the hard part.

### Color

- Color is never the only signal. Every colored thing also has a word, a
  number, a sign, a shape or a position that says the same.
- **In the explorer, blue and orange mean only the sign of an inner product**
  (rule 5), and nothing else there may use them. Elsewhere, don't use them to
  *mean* anything new. `vecdraw`'s arrow palette starts with blue and orange,
  but there they only tell arrows apart. Decoration (such as the `<<` / `>>`
  strip) avoids them.
- Arrow colors in `vecdraw` come from the Okabe–Ito palette (`COLORS`), which
  stays distinct for color-blind viewers. They only tell arrows apart.
- The `<<` / `>>` navigation colors are decoration; the arrows and names carry it.
- Exception, by decision (2026-11-18): lessons about color itself (mixing
  light: Module 1 Deep 1, Module 2 Deep 3) stay as they are, in plain RGB,
  made for most kids. Don't add color-blind variants to them unless asked.
- Accessibility (Section 508, WCAG) is a big open TO-DO; see the README. Don't
  call the course accessible or 508 compliant. New work should not make it harder.

### Big math

To show a formula large, so kids can see a detail (the centered dot of $M_{2\cdot}$
sits halfway up the small 2), put it alone in a centered box:

```html
<div class="big-math" style="font-size: 300%; text-align: center">

$M_{2\cdot} \qquad M_{\cdot 3}$

</div>
```

Jupyter and Colab show the styled `<div>`; `stage_site.py` turns it into a Quarto div
with the class `big-math`, which `site.css` makes large on the site. The PDF shows the
formula at its normal size (LaTeX's size commands are not allowed inside math).

### Hover hints

A hint is extra help, never the only place something is said: touch screens
cannot hover, and the PDF drops it.

```html
<span title="A pizza order is [pepperoni, mushroom, olive]. Check the table above." style="text-decoration: underline dotted; cursor: help">pizza orders</span>
```

The dotted underline shows there is something to hover over. Keep the words
inside the span exactly as the sentence needs them without the span.

Only this exact shape (`title` first) is recognized: for the website and the
PDFs, `stage_site.py` turns each hint into a Quarto footnote (a hint whose note
already appeared on the page points back at that footnote's number instead of
making a copy), which pops up on
hover on the site and is a real footnote in the PDF. Jupyter and Colab keep the
hover version. Don't put `"` inside the note.

### "Remember..." boxes

A "Remember..." box holds one fact that kids must not lose, said in a sentence or two,
with its math and its Python side by side (decided 2026-11-26; Module 5 has the first
two: $m_{1,1}$ is `M[0, 0]`; $M_{i\cdot}$ is `M[i - 1, :]` and $M_{\cdot j}$ is `M[:, j - 1]`).
It is loud on purpose: dark olive text, #3B3B00, on hot pink, #FF69B4 (the user's colors;
contrast 4.38, a little under WCAG's 4.5 for small text, so keep the words short and never
let the box be the only place a fact is said). It is a styled `<div>` in a markdown cell,
with blank lines around its words so Jupyter reads them as markdown:

```html
<div class="remember" style="background-color: #FF69B4; color: #3B3B00; padding: 0.5em 1em; border-radius: 0.5em">

**Remember...** In math, the upper left entry of $M$ is $m_{1,1}$. In Python it is `M[0, 0]`.

</div>
```

Only this shape (`class="remember"` first, the words starting with `**Remember...**`) is
recognized: for the website and the PDFs, `stage_site.py` turns each box into a Quarto
callout titled "Remember..." (the PDF would drop the raw HTML). Jupyter keeps the styled
box; Colab is untested (it may drop `style`, leaving plain text, which still reads).

## Commands

`make` lists every target. The ones you need most:

| Command | What it does |
| --- | --- |
| `make setup` | Create `.venv/`, `node_modules/`, `.tools/` (Quarto, TinyTeX) and build the explorer. Idempotent. |
| `make check` | **Everything that can fail.** Run before every commit (~80 s, needs Chrome). |
| `make test` | Unit and browser tests only: `test-python`, `test-tools`, `test-live-preview`, `test-explorer`, `test-e2e`. |
| `make explorer` | Typecheck and build the explorer; copies the IIFE into `python/`. |
| `make notebooks` | Execute every notebook (nothing written back). |
| `make stage` / `make site` / `make teacher` / `make pdf` | Stage executed copies in `.build/site/`, render `_site/`, `_site-teacher/`, PDFs. |
| `make preview-watch` / `make preview-watch-teacher` | **Live preview** (`notebook-live-preview/`): stages into `.build/preview/` (teacher: `.build/preview-teacher/`), re-executes each notebook that changes, keeps `quarto preview` running there. Safe beside `make check`. Quarto arguments: `ARGS="--port 4444 --no-browser"`. |
| `make preview` / `make preview-teacher` | One-shot Quarto preview of `.build/site/` (re-run after an edit; collides with a running `make check`). |
| `make colab` | Zip the student notebooks, the problem bank and the worksheet assignments into `dist/colab/`. |
| `make assignments` | Generate the worksheet assignments and their keys from the problem bank; run it after any change to the bank (`make check-assignments` fails until you do). |
| `make sync-setup` | Write `course.toml` into every setup cell, the chapter navigation and the Prosperity license. |
| `make strip` | Remove notebook outputs (and fix `---` rules Quarto misreads). |
| `make copyright` | Add or correct copyright and license lines in every file. |
| `make test-site` | Smoke-test the rendered sites (after `make site teacher`). |
| `make clean` / `make distclean` | Remove build output / also `.venv`, `node_modules`, `.tools`. |
| `make help` | List the targets. |

`make check` runs, in order: `check-copyright`, `check-agents`, `check-gitignore`,
`check-security`, `check-clean`, `check-setup`, `check-coins`, `check-your-turn`, `check-problem-bank`, `check-assignments`, `check-active`, `check-latex`,
`check-static`, `test-python`, `test-tools`, `test-live-preview`, `test-explorer`, `test-e2e`,
`site`, `teacher`, `test-site`, then `check-clean` again. Other targets:
`setup-python`, `setup-node`, `setup-quarto`, `audit` (= `check-security`).

Use the repo's tools, not system ones: `.venv/bin/python`, `npm -w explorer`,
`.tools/quarto/bin/quarto`. The Makefile sets `QUARTO_PYTHON` and puts TinyTeX first on `PATH`.

## Map

### Top level

| Path | What it is |
| --- | --- |
| `notebooks/` | **Source of truth for the course.** `NN_<name>.ipynb` student notebooks (`00`–`05`), the modules, also called **the book**; `NN_teacher_guide.ipynb` teacher guides, one per student notebook (`00`–`05`); `part_N_problem_bank.ipynb`, the Admath worksheet problem bank, practice problems for Module N (Style, "The Admath worksheet problem bank"), and `part_N_problem_bank_teacher_key.ipynb`, its answer key (teacher site only); `part_N_worksheet_assignments.ipynb`, the Admath worksheet assignments drawn from the bank, one per deepest section (Style, "The Admath worksheet assignments"), and `part_N_worksheet_assignments_teacher_key.ipynb`, their key (teacher site only), both **generated** by `make assignments`. License CC BY-NC-SA 4.0. |
| `python/` | The `vecdraw` package, and next to it `plot_tool` (pictures you can turn), in one wheel (pip-installable; Colab installs it from git). |
| `explorer/` | The Angle Explorer: strict TypeScript, ES modules, no framework. |
| `tools/` | Checks and build helpers, run through `make`. |
| `docs/` | `docs/COURSE_DESIGN.md`: **how to write lesson material** (problems first, theorems as shortcuts; read it before adding content). `docs/PLAN.md`: the original restructuring plan and its deviations (history). `docs/superpowers/specs/`: designs agreed with the user, one file per feature, named by date. `docs/research/`: catalogs of research the user brings in (findings, recommendations, verified references, relevance to the course), one file per source, named by date. `docs/todo/*.todo.md`: todo lists (e.g. `scratch.todo.md`, work-in-progress brainstorming of small lesson changes), kept in two parts (restructured 2026-11-27): `# Current (next id N)`, appended to, holds only what is live (main threads, the decisions waiting for the user, one line per open item by thread, the remaining work packages, then each open item's full text); and a prepend-only `# Log`, newest first, holds all history (dated entries, every done item's full text, superseded plans). Ids are never reused; a done item's text moves from Current to the Log. **`docs/` is internal: never link it from, copy it into, or quote it in student or teacher material** (a site test checks nothing from it is published). |
| `notebook-live-preview/` | A live `quarto preview` for projects whose notebooks stay output-free (generic, not course-specific): package in `src/notebook_live_preview/`, tests in `tests/`, `README.md`, and `docs/` (specification, use cases, design with the Quarto experiments, execution plan, a drafted, **unposted** Quarto feature request). The course's settings are `tools/live_preview.toml`. Internal like `docs/`: never published (a site test checks). |
| `notebook-i18n/` | The planned translation tool for notebooks (generic, not course-specific; no code yet): `README.md`, and its research and design documents in `docs/`. Generated documents for the project go there. See "Other versions of the lessons (i18n)". |
| `inputs/` | The user's notes and inputs, filed by date: `inputs/YYYY/MM/DD/descriptive_name.md` (e.g. `inputs/2026/11/20/alt-lingo-comics.md`), sometimes whole folders of research. **Costly research stays out of this public repository** (user, 2026-11-28): The CAheius Matrix Problems (two LaTeX volumes of problems with solutions, and their research) live in the user's private CAeHius repository, `math/the_caheius_matrix_problems/`, and `docs/research/2026-11-28-the-caheius-matrix-problems.md` catalogs them. **Only chapters 1 to 3 may be used, cited or discussed** (user, 2026-11-29): the rest awaits the user's inspection. Ask the user before adding anything large or costly here. Every file carries the notice in its own comment lines (`%` in `.tex`), except tables (`.tsv`) and PDFs, which cannot: a `COPYRIGHT.md` in their folder or a parent folder up to `inputs/YYYY/MM/DD/` covers them (`make copyright` writes it). License: the CAehi.us Property License 1.0 (`LicenseRef-CAehi-Property-1.0`, decided 2026-11-28): all rights reserved except non-commercial research with citation; problems quoted from other sources stay their authors'. Internal like `docs/`: never linked from, copied into or quoted in student or teacher material, and never published (a site test checks). |
| `course.toml` | The one course-wide setting: repository URL and ref Colab installs from. |
| `Makefile` | The single entry point. |
| `_quarto.yml` | Shared Quarto settings; **holds no file lists** (profiles append to lists). |
| `_quarto-student.yml` | Default profile `student`: student site → `_site/`, the modules, the problem bank and the worksheet assignments, never teacher guides or any key (`!notebooks/*teacher*.ipynb`). |
| `_quarto-teacher.yml` | Profile `teacher`: teacher guides and the keys of the problem bank and the worksheet assignments → `_site-teacher/`. |
| `index.qmd`, `angle-explorer.qmd`, `teacher.qmd` | Site pages (CC BY-NC-SA 4.0). `index.qmd` builds the notebook table and Colab links from `course.toml`, with each module's problem bank and worksheet assignments in the last two columns. |
| `package.json`, `package-lock.json` | npm workspace root (`explorer` + KaTeX/markdown-it for the LaTeX check). |
| `requirements.txt` | Python libraries to run the notebooks (kept equal to `python/pyproject.toml` by a test). |
| `requirements-dev.txt` | `requirements.txt` plus test and notebook tools (installed by `make setup`). |
| `.nvmrc` | Recommended Node version (26). |
| `.gitignore` | Curated; tested by `tools/check_gitignore.py`. No end-of-line comments. |
| `site.css` | The site's styles for lesson boxes: "Remember..." callouts in hot pink and big math (`.big-math`); `stage_site.py` gives the notebooks' styled `<div>`s these classes. |
| `README.md` | For anyone opening the repo: what it is, quick start, requirements, licenses. |
| `maintainer.readme.md` | The human maintainer's manual: add, change, build, deploy, troubleshoot. |
| `SECURITY.md` | Security record: every finding (SEC-NNN) and how we monitor. |
| `AGENTS.md` | This file. `CLAUDE.md` only imports it. |
| `LICENSE.md` | Which license covers what. `LICENSES/` holds the texts (never edit by hand). |

Generated and ignored (never commit): `.venv/`, `node_modules/`, `.tools/`,
`.build/`, `_site/`, `_site-teacher/`, `dist/`, `explorer/dist/`, caches.

### `python/` (vecdraw and plot_tool)

| Path | What it is |
| --- | --- |
| `src/vecdraw/__init__.py` | The drawing library kids read (`new_grid`, `draw_vector`, `draw_arrow`, `draw_path`, `draw_point`, `draw_dots`, `draw_skewed_grid`, `draw_digit`, `draw_histogram`, `draw_matrix`, `draw_product`, `angle_between`, `show`, `COLORS`). `draw_matrix` and `draw_product` draw matrices as grids of numbers in brackets, each row in a thin box named "row 1", "row 2", ... on its left and each column in one named "column 1", ... slanted above it; `draw_matrix(M, row=i, column=j)` lights up row i and column j in yellow with their math names $M_{i\cdot}$, $M_{\cdot j}$; `draw_product(A, B, entry=(i, j))` lights up row i, column j and the box they fill, counting from 1, and names each box $\langle A_{i\cdot}, B_{\cdot j} \rangle$ (Module 5). Both take the names the lesson uses, `draw_matrix(party, name="M")`, `draw_product(row, M, names=("row", "M"))` (user, 2026-11-27: "Names should match when talking about the same thing"); a one-letter name is slanted, a longer one upright. |
| `src/vecdraw/_blank.py` | The blank `___` for exercises: one object (`BLANK`, tested with `is`) that prints "(This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)"; arithmetic on it stays a blank. `_predict.py` puts it in the notebook as `___`; every drawing function in `__init__.py` answers it with the same reminder instead of an error. |
| `src/vecdraw/_tools.py` | Unit tests for tools a kid builds in one part and uses later: `check_tool(name, got, want)` (end of the building cell: a ✓, or a short red "Stopped: Not finished yet ..." that stops the cell) and `needs_tool(name, "Part 3.3")` (top of a later cell that uses it). Loaded by `_predict.py` with the blank; builds only print. |
| `src/vecdraw/_predict.py` | The `%guess_first` and `%%your_turn` magics, loaded with `%reload_ext vecdraw._predict`. Private name on purpose (see Gotchas). Builds set `VECDRAW_ALWAYS_RUN=1` to show every answer. |
| `src/vecdraw/explore.py` | `explore_angles(*vectors, names=None)`: displays an object whose mimebundle has `text/html` (embedded explorer) and `image/png` (matplotlib fallback for PDF). |
| `src/vecdraw/static/angle-explorer.iife.js` | **Generated** by `make explorer`; committed so `pip install git+…` needs no Node. `check-static` compares it with a fresh build. |
| `src/plot_tool/__init__.py` | `plot_tool`: ready-made pictures you can turn with the mouse (plotly), **not** part of vecdraw (rule 4 is about vecdraw; plot_tool is plain and commented, but not written for kids to change). One module per lesson part that uses a picture, named after it. |
| `src/plot_tool/_figure.py` | `TurnablePicture`: the value every picture returns. Its mimebundle has `text/html` (plotly, turnable), `image/png` (matplotlib still, for the PDF) and `text/plain` (one sentence). plotly's program (about 5 MB) goes inline into the first picture of a Python session and later pictures reuse it; in Colab it always comes from plotly's CDN. |
| `src/plot_tool/module0/part1.py` | `which_way_is_up(vector)`: the same list drawn with z up (ours) and y up (Roblox), Part 0.1. |
| `src/plot_tool/module1/part5.py` | `robot_picture(a, b, charger, c_values, d_values, stop_c, stop_d)`: the searching robot's map and its 3D memory, Part 1.5. |
| `src/plot_tool/module3/part6.py` | `supply_range(s1, s2, explorers, names=None)`: the range (span) two supply moves reach in 3D, a sheet of range (slanted grid at whole minutes) and a stretch of each explorer's line, with a tilted and an edge-on view (buttons); the still shows both, Part 3.6. |
| `pyproject.toml`, `LICENSE.md`, `README.md`, `tests/` | Packaging (hatchling; the wheel's `packages` lists both `src/vecdraw` and `src/plot_tool`), license copy shipped in the wheel (synced), tests (`conftest.py` puts this checkout's `src/` first). |

### `explorer/` (Angle Explorer)

| Path | What it is |
| --- | --- |
| `src/math.ts` | Pure vector math: inner product, length, normalized value, signed angle, turn direction. |
| `src/format.ts`, `src/state.ts`, `src/hit.ts`, `src/geometry.ts`, `src/numpy.ts` | Formatting and `esc()`, state and every user action, pointer hit tests, SVG coordinates, "Copy as NumPy". All pure and unit-tested (`*.test.ts`). |
| `src/render/` | HTML/SVG string builders for the plot, readout, curve and tables. Escape every caller-supplied string. |
| `src/ui/` | `styles.css` (in the shadow root), `template.ts` (markup), `fonts.ts` (inlined OFL fonts). |
| `src/mount.ts` | `mountAngleExplorer(element, options)`: Shadow DOM, events, Spin animation, focus handling. |
| `src/index.ts`, `src/standalone.ts`, `src/copyright.ts`, `src/env.d.ts` | Library exports, standalone page entry, notice/license constants, Vite types. |
| `reference/angle-explorer.original.html` | The original page: the pixel-parity baseline. |
| `e2e/`, `e2e-site/` | Playwright tests (explorer; rendered site) using the installed Chrome. |
| `scripts/` | `postbuild.mjs` (names outputs, copies the IIFE to `python/`), `serve.mjs` (static server for site tests). |
| `index.html`, `vite.config.ts`, `tsconfig*.json`, `playwright*.config.ts`, `package.json`, `THIRD_PARTY_NOTICES.md` | Build and test configuration; font credits. |

Builds (`explorer/dist/`, ignored): `standalone/angle-explorer.html` (everything
inlined), `lib/angle-explorer.js` (ES module), `lib/angle-explorer.iife.js`, `types/`.

### `tools/`

| Script | What it does | Make target |
| --- | --- | --- |
| `nbutil.py` | Shared helpers: load/save notebooks in Jupyter's format, list student/teacher notebooks, the problem bank (`problem_bank_notebooks()`) and its keys (`problem_bank_keys()`), the worksheet assignments (`assignment_notebooks()`) and theirs (`assignment_keys()`); `all_notebooks()` is all of them. | – |
| `run_notebooks.py` | Execute notebooks; teacher guides and every key (problem bank, assignments) must print "All N checks passed."; `--write DIR` saves executed copies. | `notebooks` |
| `stage_site.py` | Copy the Quarto project to `.build/site/` and execute the notebooks there; point `<<`/`>>` (and a problem bank's or assignments notebook's link back to its book) at the site's pages, turn hover hints into footnotes and "Remember..." boxes into callouts. `--notebook SRC --into DIR` does that for one notebook (the live preview's executor). | `stage` |
| `live_preview.toml` | The course's settings for `notebook-live-preview`: what to execute, copy and watch, the stage folders, the `teacher` variant, and what goes stale when a notebook is added, removed, renamed or retitled (`listing_pages`: `index.qmd`; `restage_neighbors`: the `<<`/`>>` strips). | `preview-watch`, `preview-watch-teacher` |
| `check_clean.py` | No outputs in notebooks; `---` rules followed by a blank line (`--fix`). | `check-clean`, `strip` |
| `check_coins.py` | Each Mastery Coin has exactly one answer-key row, and the reverse. | `check-coins` |
| `check_your_turn.py` | Each "Your turn" is followed by a code cell; each `%%your_turn` has a valid, unique name; "Run all" never needs a name only a skipped cell makes; the blank `___` appears only in an exercise's cell. | `check-your-turn` |
| `check_problem_bank.py` | Each problem bank notebook's sections mirror its book's deepest sections (each Part's opening and its `###` headings, as `### a.b.c: Title`); problem ids `P a.b.c.n` are well formed, count from 0 in their section and appear once; each problem names its kind and has a code cell (an (on paper) cell prints only labels and blanks); each problem has exactly one key row, and its "Also uses:" names only earlier sections. | `check-problem-bank` |
| `assignments.py`, `assignments.toml` | The Admath worksheet assignments' library: read the worksheet problem bank and its key (`read_bank`), pick each section's New problems (`new_picks`) and draw its Old ones from every earlier section with weights e^(-uses) (`draw`, NumPy's `RandomState`); the settings file holds the seed and the sizes. | – |
| `make_assignments.py` | Write the Admath worksheet assignments and their keys from the worksheet problem bank, one draw through every module (`--check`: the committed ones match a fresh run, and no problem needs a section after its assignment; `--print-summary`: how often each bank problem is used). | `assignments`, `check-assignments` |
| `check_active.py` | Reading runs longer than 3 paragraphs in Modules 0 to 2 (warns; `--strict` fails); code cells with 3 or more prints need a label on each (fails in `STRICT_PRINTS` modules, the problem bank and the assignments). | `check-active` |
| `check_latex.mjs` | Every `$…$`/`$$…$$` parses with KaTeX (strict); no product signs, except `\cdot` in exactly `_{i\cdot}` / `_{\cdot j}`. | `check-latex` |
| `sync_setup.py` | Write the setup cells and the `<<` / `>>` chapter navigation (cells `nav-top`, `nav-bottom`) from `course.toml` (`--check`); a problem bank or assignments notebook gets the same setup cells and one link, back to its book (`make_assignments.py` writes them the same way). | `sync-setup`, `check-setup` |
| `copyright.py` | Copyright + SPDX license line in every file, in its comment syntax (`.tex` too); `.tsv` and `.pdf` files, allowed only under `inputs/YYYY/MM/DD/`, are covered by the nearest `COPYRIGHT.md` up to that folder (`--fix` writes it); `inputs/` gets `LicenseRef-CAehi-Property-1.0` (`PROPERTY`); syncs license copies with `course.toml`. | `copyright`, `check-copyright` |
| `check_gitignore.py` | Junk is ignored, source is not, nothing committed is ignored. | `check-gitignore` |
| `check_security.py` | `npm audit` + `pip-audit` advisories must all be tracked in `SECURITY.md`. | `check-security` |
| `check_agents.py` | This file mentions every top-level entry, tool script and `make` target. | `check-agents` |
| `bundle_colab.py` | Student notebooks, the problem bank and the worksheet assignments (never keys) → `dist/colab/admath-notebooks.zip`. | `colab` |
| `install_quarto.sh`, `install_tinytex.sh` | Pinned Quarto and TinyTeX into `.tools/`. | `setup-quarto` |
| `tests/` | pytest for the tools: every check must fail when it should. | `test-tools` |

## How the pieces connect

- **`course.toml` → everything that names the repository.** `make sync-setup`
  writes the URL and ref into each student notebook's setup cell and into the
  Prosperity license's "Source Code:" line; `index.qmd` builds Colab links from it.
- **Chapter navigation.** `sync_setup.py` writes a `<<` previous / next `>>` strip
  after each student notebook's title and before its footer, linking to the
  neighbors in Colab, in a new tab. `stage_site.py` rewrites the links to the
  `.html` pages for the site; the PDF drops the strip (raw HTML). Never edit the
  strip by hand; never use blue or orange for it (they mean the sign of $\langle a, b \rangle$).
- **Copyright in notebooks.** `copyright.py` keeps a `<small>` notice line at
  the end of each notebook's first cell (covering the whole notebook) and the
  footer cell. The rest of the title cell is lesson wording: don't touch it.
- **Explorer → Python.** `make explorer` builds `explorer/dist/lib/angle-explorer.iife.js`
  and copies it into `python/src/vecdraw/static/`. `explore_angles` embeds that
  file in notebook outputs. Commit the copy with the explorer change (`check-static`).
- **Notebooks → site.** `tools/stage_site.py` copies the project into `.build/site/`
  and executes the notebooks there; Quarto renders that copy, and `make site`
  moves `_site/` back. The sources are never executed in place.
- **Notebooks → live preview.** `notebook-live-preview` (configured by
  `tools/live_preview.toml`) keeps its own staged copy in `.build/preview/`
  and remembers what it built in `.build/preview.work/state.json`. Every
  second it hashes the watched files; a changed notebook is executed with
  `tools/stage_site.py --notebook` (the same runner and site rewrites as
  `make stage`) and renamed into the stage, where `quarto preview` re-renders
  it and reloads the browser. A change under `python/src/vecdraw/` or `python/src/plot_tool/` re-executes
  every notebook. When a notebook is added, removed or renamed, or its title
  (the first line of its first cell) changes, it re-executes the notebooks next
  to it (their `<<`/`>>` strips name it) and then stages `index.qmd` again, with
  a comment line naming the list at its end, since its table lists the staged
  notebooks when it renders. Never point it at `.build/site/`.
- **Setup cell in Colab:** `%pip install "vecdraw @ git+<url>@<ref>#subdirectory=python"`.
  Locally it puts `python/src` on `sys.path` instead. Either way `plot_tool` comes along
  (same wheel, same folder); a lesson imports its picture where it uses it,
  `from plot_tool.module1.part5 import robot_picture`. Either way it ends with
  `%reload_ext vecdraw._predict` (written by `make sync-setup`).

## Other versions of the lessons (i18n)

Alternate versions of the lessons, such as the comic and the brain-rot
registers (ideas in `inputs/2026/11/20/`), and other languages, are handled
as **translations (i18n)**, decided 2026-11-20. The first test languages are
**Chinese**, **brain-rot** and **Arabic** (a right-to-left script). Status:
planned, not built yet (scratch list).

- The English notebooks in `notebooks/` stay the only source of truth. Nobody
  edits a translated copy by hand.
- Translations live in a translation database, one entry per paragraph, list
  item, heading or table row of a markdown cell, keyed by notebook, cell id and
  position, with a fingerprint of the English text it was made from. A changed
  fingerprint marks the translation stale.
- Math, code, links, cell ids, Mastery Coin ids, `%%your_turn` names and the
  markers the checks look for are never translated: they are masked as
  placeholders, and every translation must give them back unchanged.
- A tool generates the translated notebooks from the English and the database.
  The generated copies are committed (so Colab links work) and checked to be up
  to date, like the explorer's built file.
- The tool is factored out as its own generic package, `notebook-i18n`: nothing
  course-specific in it; the course's rules (what to mask, which markers) come
  from a configuration file. It builds on gettext PO semantics through `polib`,
  and freely copies ideas and permissively licensed code from open-source
  i18n tools (rule 10), such as mdbook-i18n-helpers and sphinx-intl.
  No existing package does this for notebooks (`nbtranslate` was checked on
  2026-11-20: line-based, no masking, broken on the v4 notebook format).
- Cell ids stay the same across versions, so a later version can link "the same
  spot in another version".

## Where to make common changes

| Task | Where | Then |
| --- | --- | --- |
| Edit a lesson | `notebooks/NN_*.ipynb` | `make strip && make check` |
| Add a module | New `notebooks/NN_name.ipynb` + `NN_teacher_guide.ipynb` (maintainer guide §5) | `make sync-setup && make check` |
| Change drawing functions | `python/src/vecdraw/__init__.py` (rule 4) | `make test-python` |
| Add a picture you can turn (3D above all) | `python/src/plot_tool/module<N>/part<P>.py`: a function returning `TurnablePicture` with a plotly figure and a matplotlib still; tests in `python/tests/test_plot_tool.py`; flat 2D pictures stay with vecdraw | `make test-python`, then `make site` and look at the page and the PDF |
| Change the explorer | `explorer/src/…`; math in `math.ts` with tests | `make explorer`, commit the `python/…/static` copy |
| Change site layout or footers | `_quarto.yml`, profiles, `*.qmd` | `make site teacher test-site` |
| New dependency | `python/pyproject.toml` **and** `requirements.txt`, or `explorer/package.json` (exact version) | `make check` |
| New file type or folder | Add a rule in `tools/copyright.py`; add paths to `tools/check_gitignore.py` lists | `make check` |
| Security finding | New `SEC-NNN` entry in `SECURITY.md` | `make check-security` |

## Gotchas (learned the hard way)

- **Quarto writes outputs back into an `.ipynb` it executes.** Hence the staging;
  don't add `execute: enabled: true` to `_quarto.yml`. No option avoids it
  (`freeze`, `cache`, `--output-dir` were tried, 2026-11-22; see
  `notebook-live-preview/docs/design.md`, experiments A and D).
- **`quarto preview` misses files that change during its first render,** before
  it prints "Watching files for changes"; fetching the page does not help,
  touching the file does. `notebook-live-preview` touches what it staged once
  that line appears (design.md, experiment E).
- **`quarto preview` re-renders a page only if its content changed since the
  watcher last rendered it:** a touch works once, then never again, and the server
  then serves an empty "Quarto Render Error" page. A new input is not watched at
  all; its page is rendered when first requested. So the live preview refreshes
  `index.qmd` by writing new content (design.md, experiment F; 2026-11-27).
- **`MPLBACKEND=Agg` must not reach notebook kernels.** The Makefile exports it
  (no plot windows for tests and tools), but a kernel that inherits it never
  turns on the inline backend: `plt.show()` warns "FigureCanvasAgg is
  non-interactive" and **no figures** reach the executed notebooks or the site.
  `run_notebooks.py` removes it from the kernel's environment; any new code that
  starts a kernel must do the same. A site test fails if lesson pages lose their figures.
- **Quarto profiles append to the base config's lists.** Keep file lists in the profiles only.
- **In a sidebar's `contents` list, a bare `- auto` is a page named "auto".** Write `- auto: "*"` to list every page after the Home link (each profile starts its sidebar with its own Home link; 2026-12-06). A site test checks every page's sidebar starts with it.
- **Quarto rewrote `<table>` markup inside the explorer's embedded `<script>`.**
  `html-table-processing: none` in `_quarto.yml` prevents it; `make test-site` catches it.
- **A markdown cell starting with `---` followed by text is read as YAML** by Pandoc. `make strip` adds the blank line.
- **The minifier drops `/*!` banners;** the explorer uses Rolldown's `postBanner`.
- **Imports in `explorer/vite.config.ts` need their file extension** (`./src/copyright.ts`);
  Vite's coming native config loader rejects extensionless ones.
- **`.gitignore` has no end-of-line comments**: a `#` after a pattern becomes part of it.
- **Shell pipelines in the Makefile run with `pipefail`;** don't add a blanket `|| true` (it hid failures once).
- **`from vecdraw import *` copies every public name, loaded submodules too.**
  Rule 4 forbids `__all__`, so a submodule called `predict` would appear among the
  kids' variables. Helper modules that kids should not trip over start with `_`.
- **A build has no kid to guess.** `run_notebooks.py` sets `VECDRAW_ALWAYS_RUN=1`
  in the kernel, so `%guess_first` and `%%your_turn` cells run and the site shows answers.
- **A build has no kid to wait either.** tqdm's progress bars write to stderr, and without
  ipywidgets `tqdm.auto` warns "IProgress not found" with this computer's path to tqdm.
  `run_notebooks.py` sets `TQDM_DISABLE=1` and filters that warning, so no bar reaches a page.
- **Kernels use TCP on 127.0.0.1;** IPC fails on paths longer than 108 characters (SECURITY.md SEC-009).
- **The system TeX Live may be unable to load fonts in LuaLaTeX;** PDFs use TinyTeX in `.tools/`.
- **The parity e2e test is skipped offline** (the reference page loads Google Fonts).
- **A git worktree that links the main checkout's `.venv` imports the main checkout's
  vecdraw** (the editable install is a `.pth` line naming `/…/admath/python/src`).
  `python/tests/conftest.py` puts the worktree's own `python/src` first; notebooks
  find it through the setup cell. Any other tool that imports vecdraw or plot_tool
  from a worktree must do the same.
- **plotly's 3D markers have no triangles,** and text in a 3D scene trace may not show
  (a label on a translucent sheet vanished, 2026-11-22). plot_tool draws ▼ and ▲ as
  text glyphs and writes labels as scene annotations (`layout.scene.annotations`),
  which always show. A gl3d scene clips its own axis titles: leave room with the
  camera's `eye` and `center`. Turn off `scrollZoom`, or the page cannot scroll past a 3D picture.
- **Quarto moves any notebook output that holds plotly's program to the top of the page,**
  as a library (its `isPlotlyLibrary` spots plotly's copyright header). A picture in that
  same output went above the page title (2026-11-24). plot_tool shows the program as its
  own output just before the first picture (`_send_program_alone`); a site test checks
  every picture stays below the title.
- **The PDF font has no ▼ ▲ ● □:** LuaLaTeX drops them from lesson text without an error
  (seen 2026-11-22). Where a shape carries meaning, say it in words too ("a triangle pointing down ▼").
  Pictures are not affected: matplotlib draws its own glyphs into the PNG.
- **The blank `___` cannot index a NumPy array** (`knight[___]` raises `IndexError`,
  and nothing in `_blank.py` can change that without giving a wrong answer). Ask for
  the slot as a value, `slot = ___`, and put the indexing in a commented "To check"
  line the kid uncomments: `# print("knight[slot] is", knight[slot])`.
- **The blank `___` also breaks NumPy and Python functions:** `np.arccos(___)` and `abs(___)` raise an
  error, though `___ + 1` stays a blank. Put the blank where the whole expression goes
  (`angle = ___`), as the problem bank's cells do.
- **A code cell of many pages breaks the PDF:** LaTeX stops with "Dimension too large" (a framed
  box taller than TeX can measure; seen 2026-12-07 with the problem bank key's one big check cell).
  Split long generated cells, as the bank's key splits its data by Part.

- **`check_tool`'s red message uses IPython's `set_custom_exc`,** which holds one handler
  per shell: `_predict.py` registers it for `NotFinishedYet` only. Another
  `set_custom_exc` call would replace it.

## Keep this file up to date

AGENTS.md is part of the code. **In the same commit** as the change:

- Add, move, rename or remove a top-level file or folder, an `explorer/` or
  `python/` module, or a `tools/` script → update the map.
- Add or change a `make` target or what `make check` runs → update "Commands".
- Learn something that cost you time → add it to "Gotchas".
- Change a rule or convention (only when the user asks) → update the rules.
- Find a security problem → add it to `SECURITY.md`, not here.

`make check-agents` (part of `make check`) fails when a top-level entry, a
`tools/` script or a `make` target is not mentioned in this file. It can't check
that descriptions are still true: read the section you touched before committing.
