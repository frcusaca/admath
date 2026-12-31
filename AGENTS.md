<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# AGENTS.md

Instructions and a map for AI coding agents (and people) working in this
repository. Read it before changing anything; **keep it up to date** (see the
last section).

**admath** holds *Linear Algebra Circle*, a linear algebra course for advanced
elementary school math learners (user, 2026-12-18: "advanced 4th graders can start, but we need
to word it carefully"), taught math-circle style next to an intro ML class. Kids need solid
arithmetic, fractions included: the course computes with fractions all the way to matrix
products and matrices that undo each other. Kids work in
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
2. **Follow the conventions** in `docs/conventions.md` (notation, symbols, words,
   indexing) and the [Style](#style) section (doing, prose, color, boxes, hover hints).
   **Vectors are columns** (decided 2026-12-08), as in most books; a row is a transpose,
   $\mathbf{v}^\top$; a table of data stacks one sample per row. In code a vector is a flat
   array, `np.array([3, 4])`, read as a column; the inner product is `np.dot(a, b)`.
   In 3D, **z is up** (plotly's and most math books' way, decided 2026-11-22),
   except in Roblox problems, which keep Roblox Studio's numbers, where y is up
   (`docs/conventions.md`, Fonts).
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
   CC BY-NC-SA 4.0 for the lessons, the CAehi.us Property License 1.0 for `inputs/` and `docs/assumed-knowledge/`, Prosperity 3.0 for the rest.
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

## Talking to the user

**Every short reference you give the user is resolved in the same reply** (user, 2026-12-29).
When a reply names things by a code or id, such as "decisions Q1 to Q10", "scratch (218)",
"decision 31", "P 0.4.2.10", "cell `18f6701d`", "sections A22, FQ5", add what each one is:

- One short line per reference: the id, a few plain words on what it is, and where it lives
  (the file path, plus the heading or cell id). Keep it terse.
- Put the lines in a small table or list **before** the prose when the reply is mainly a report,
  a question or a request: the summary the user reads last stays on screen, and the table is
  there when they scroll back. Put it **after** the prose when the reply presents a document or
  a deliverable, as its reference list.
- Never send a bare id the user would have to look up. If the reply cites many, the table can
  name only the ones it relies on.

## Style

**What to write** (problems first, then the question they force, the slow way, the
structure, and only then the theorem) is in `docs/COURSE_DESIGN.md`. This section
is **how it must look**.

How the lessons look and how they talk to kids. It applies to the notebooks, the
teacher guides, the site pages and anything the explorer shows. New content
follows it. Old content that breaks it is a bug: fix it in its own commit
(after asking, if it changes lesson wording). When the user sets a new
convention, add it here in the same commit.

### Notation, symbols, words and indexing: `docs/conventions.md`

How the course writes vectors, matrices and symbols, the words it uses and how it
indexes are in **`docs/conventions.md`** (moved there from this section on 2026-12-08):
vectors are columns and a row is a transpose; fonts; no product signs; the Words table;
"Named theorems" ("Theorem: ordering of Lp norms", never "theorem 0"); "Indexing from 0 or from 1, counting from 1". Read it before writing or converting lesson
material, and record a new notation, word or indexing convention there, in the same
commit. Like the rest of `docs/`, it is internal: lessons never link to it.

### Coins, templates and exercises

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
- "Predict, then run": text before a code cell asks for a prediction. Three
  magics can hold the answer back (`vecdraw/_predict.py`, loaded by the setup
  cell): `%guess_first 2 * a` asks for a guess on the first run and shows the
  value on the next; `%%guess_first`, the first line of a plain prediction cell, runs
  the whole cell on its first run with its prints and pictures hidden (so Run all stays
  honest: a mistake in the cell still shows and stops there) and asks for the guess, and
  the next run of the same code shows everything; `%%your_turn 0.5.0` on a "Your turn" cell runs it only once
  the kid has changed the code. The name is module, part, and which "Your turn"
  of that part it is, indexed from 0; never a cell number. `%%guess_first` goes on
  examples only, never on an exercise (no `___`, no `%%your_turn`, not a coin template,
  not a cell the text asks the kid to change); `check-your-turn` enforces its place.
  Each module's top strip invites a restart and run all before reading (Colab:
  **Runtime > Restart session and run all**; Jupyter: **Kernel > Restart Kernel and Run
  All Cells**; user, 2026-12-28: "did we every implement a cell-wide '%%guess-first' to
  match our semantics of loading a chapter into colab/jupyter, performing run-all-cells
  before reading? That should happen."), so every guess-first cell has had its hidden
  first run and waits for a guess. Use them only where they help.
- **A `%%guess_first` cell keeps its names to itself** (user, 2026-12-28: "we should
  explictly say that nothing outside of '%%guess_first' should depend on what's defined
  inside a '%%guess_first' cells, not even another %%guess_first cell."). No later cell,
  not even another `%%guess_first` cell, an exercise or a coin template, reads a name a
  `%%guess_first` cell binds (an assignment, `+=`, a `for` loop's name, `def`, `class`,
  `import`, a lambda), unless that later cell, or a plain cell between them, sets it
  again first. The rule is one-way (user, 2026-12-28: "But %%guess_first cell CAN depend
  on definitions made outside of it in a normal cell."): a `%%guess_first` cell may read
  what plain cells, the setup cell included, set. So put the values and tools that later
  cells need in a plain cell right above the guess cell (`east`, `north` in Part 0.1's
  `axis-walk-legs`; `line_of` in Part 3.0's `explorer-line-tool`), and keep in the guess
  cell only what the prediction is about; or let each later cell set what it uses.
  Commented "To check" lines do not count. `check-your-turn` enforces it.
- "Your turn": an exercise inside a part is followed by its own code cell, the
  kid's workspace, never an instruction to edit an example further up. In
  Modules 0 and 1 that cell starts as a copy of the example (the seven-segment
  cell already draws a 7 to change into a 4); later, a skeleton with `# change me` marks.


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
  writes down and a teacher may check gets an id, a vector indexed from 0 like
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
  (`docs/conventions.md`, Words, "Official names, then plain use"). The teacher guide marks each silent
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
  part to finish (decided 2026-11-22). So that a restart and run all reaches the end, the first
  run of a cell's code only shows the red message and goes on; from the second run of the same
  code on, the cell stops (scratch (220)). In a build both only print, since nobody fills
  the skeleton in; a later cell's output in a build can then be wrong, so prefer
  lesson-made rules (a lambda) in cells whose output the site must show.

### The Admath worksheet problem bank

The modules are **the book**, where kids are taught; the **Admath worksheet problem bank** (the
worksheet problem bank, or the bank, for short) next to each module is where they work and explore
(user, 2026-12-05, named 2026-12-07; design: `docs/superpowers/specs/2026-12-05-worksheets-design.md`). It is ours, not to be confused with The
CAehi.us Matrix Math Problem Bank (formerly called The CAheius Matrix Problems), the user's private collection. `notebooks/part_N_problem_bank.ipynb` holds
Module N's practice problems, and `notebooks/part_N_problem_bank_teacher_key.ipynb` their answers,
on the teacher site only. `check-problem-bank` enforces the shape. The word **worksheets** is kept
for the generated homework that draws its problems from the bank, the Admath worksheet assignments
(next section): build the bank so that it can feed them.

- The bank teaches nothing new. Every problem is new: its numbers and its situation differ from
  the book's and from every other problem's. It needs only what the book has taught by its
  section (a problem in section a.b.c may use anything taught up to and including a.b.c, never
  later). Numbers climb a staircase: friendly whole numbers first (lengths that come out
  whole), then fractions, radicals and polynomials as a section goes on, and precision traps on
  purpose, units above all in the early sections, each named in the key's Notes (user,
  2026-12-14; `docs/COURSE_DESIGN.md`, "Precision grows on purpose"). School algebra
  (fractions with letters, exponents, square and cube roots, polynomials: like terms,
  distributing, factoring) is assumed, not taught, and may be piled on up to advanced
  high-school algebra; "nothing new" is about the course's linear algebra. The list is
  `docs/assumed-knowledge/` (the list is `skills.md`): one line of skills with a number each, roughly in order of
  introduction, contest math mixed in (below 10000: up to AMC 8; below 12000: AMC 10; ...; 1000000: a college math major), with milestone codes for each grade, contest and college year (`K 11999`: everything through grade 10 and AMC 10). A
  harder problem's key Notes say **"Assumes: K ≤ 11800."**: the kid knows everything numbered
  up to that code, and with it the problem is just a linear algebra exercise. It counts only
  the math outside the book: the book up to the problem's section is known from reading it, so
  a Part 5 problem may cite `K ≤ 12303` although the matrix product sits higher in the list,
  where the list also shows the course's own skills, tagged "(course 0.2.1)".
- **Every problem stands on its own**, so a generator can lift it alone into a worksheet: no
  "the previous problem", "the same vectors as above" or a setup shared by several problems; its
  text names all its numbers, and its code cell defines everything it uses. Nor does it lean on a
  label only the book gives, "theorem 0", "the book's rover", "as in the book's last coin",
  "Check yourself [0, 3, 2]", "the table above": it says the fact itself, and names a theorem
  only by its searchable name, "Theorem: ordering of Lp norms" (`docs/conventions.md`, "Named theorems"), $\lVert \mathbf{v}
  \rVert_\infty \le \lVert \mathbf{v} \rVert_2 \le \lVert \mathbf{v} \rVert_1$ (user, 2026-12-29: A 0.3.1.8 "mentions
  a "theorem 0" which caused confusion, we need to find a way to improve the readability of the
  problems"). `check-problem-bank` flags these words.
- Its sections are the book's **deepest sections**: in each `## Part m.p`, the Part's opening
  text before its first `###` heading is sub-section 0, and the `###` headings inside the Part
  (not "Mastery Coins" headings or the coins under them, not "About this notebook") are
  sub-sections 1, 2, ... in order. A section's id is `a.b.c`, module, part and sub-section, all
  indexed from 0. The bank repeats each `## Part m.p: Title` heading and gives every deepest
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
- Problem ids: `#### P a.b.c.n`, n indexed from 0 within the section; one problem per heading, in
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
  section of a bank (this module's or an earlier one's) before the problem's own). The notes credit each idea borrowed from The
  CAehi.us Matrix Math Problem Bank ("Idea from The CAehi.us Matrix Math Problem Bank 1.3.1.1", its number
  there; chapters 1 to 3 only, ideas restated, never wording) and mark silent exercises. The key's top
  names it with its version, "Ideas from The CAehi.us Matrix Math Problem Bank v <SHA-256>: 14 problems built
  on 8 of its problems (...)", and says the other problems are our own, built on the book and on ideas common
  to public problem sets. Name and version only, never a link (user, 2026-12-24: "you can use domain name
  style, we do owm the domain caehi.us"); the collection itself never enters this repository. The version
  pins its numbering; how to compute it is in `docs/research/2026-11-28-the-caheius-matrix-problems.md`. Before its "Check the key" cell come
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
- **What changes in a copied problem.** Its id, `P a.b.c.n`, becomes `A a.b.c.n` (indexed from 0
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
- **Every kid can understand the question.** Even when a kid at the young end of
  the audience (advanced elementary school) cannot solve a problem, they should mostly understand what it asks. Hard questions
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
- 3D axes may wear the CAD colors, x red, y green, z blue (user, 2026-12-13:
  "we can use colored axes per CAD convention"), always with their names written.
  The hand model (`right_hand_model()`) and `right_hand_rule()` use them (user,
  2026-12-14: "right hand rule axes should take CAD colors"); there blue means only the
  z axis. `which_way_is_up()`'s axes are still ink.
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
| `make check` | **Everything that can fail.** Run before every commit (~80 s, needs Chrome, or `chrome-headless-shell` on `PATH`). |
| `make test` | Unit and browser tests only: `test-python`, `test-tools`, `test-live-preview`, `test-explorer`, `test-e2e`. |
| `make explorer` | Typecheck and build the explorer; copies the IIFE into `python/`. |
| `make notebooks` | Execute every notebook (nothing written back). |
| `make stage` / `make site` / `make teacher` / `make pdf` | Stage executed copies in `.build/site/`, render `_site/`, `_site-teacher/`, PDFs. `make stage` (so also `site`, `teacher`, `pdf`, `preview`) and the live previews first build the explorer's standalone page when it is missing or older than `explorer/` sources (`EXPLORER_PAGE`, a file target); no separate `make explorer` needed. |
| `make preview-watch` / `make preview-watch-teacher` | **Live preview** (`notebook-live-preview/`): stages into `.build/preview/` (teacher: `.build/preview-teacher/`), re-executes each notebook that changes, keeps `quarto preview` running there. Safe beside `make check`. Fixed ports: student 34961, teacher 34962 (`PREVIEW_PORT=`, `PREVIEW_TEACHER_PORT=`); more Quarto arguments: `ARGS="--no-browser"`. |
| `make preview` / `make preview-teacher` | One-shot Quarto preview of `.build/site/` on the same ports (re-run after an edit; collides with a running `make check`). |
| `make version` | Print the course version, `v0.6.3` ("The version number"). `make stage` and `make preview-watch` write it into the footers. |
| `make publish` | **Publish the student site to GitHub Pages**, only when the user chooses to (user, 2026-12-29: "we can set a version and updated when we wish to publish to githubpage"; rule 6 still applies: ask first): builds and tests both sites, then `tools/publish_pages.py` pushes `_site/` as one commit on branch `gh-pages` ("Publish the student site vX.Y.Z", naming its source commit) and tags the source commit `pages/vX.Y.Z`. Refuses unless the tree is clean, HEAD is on GitHub and `_site/` shows HEAD's version. Never the teacher site. GitHub serves it once Settings > Pages is "Deploy from a branch: gh-pages, / (root)". |
| `make colab` | Zip the student notebooks, the problem bank and the worksheet assignments into `dist/colab/`. |
| `make assignments` | Generate the worksheet assignments and their keys from the problem bank; run it after any change to the bank (`make check-assignments` fails until you do). |
| `make appendix` | Generate the book's appendix of assumed knowledge (teacher site) from `docs/assumed-knowledge/`; run it after any change there (`make check-appendix` fails until you do). |
| `make sync-setup` | Write `course.toml` into every setup cell, the chapter navigation and the Prosperity license. |
| `make strip` | Remove notebook outputs (and fix `---` rules Quarto misreads). |
| `make copyright` | Add or correct copyright and license lines in every file. |
| `make test-site` | Smoke-test the rendered sites (after `make site teacher`). |
| `make clean` / `make distclean` | Remove build output / also `.venv`, `node_modules`, `.tools`. |
| `make help` | List the targets. |

`make check` runs, in order: `check-copyright`, `check-agents`, `check-gitignore`,
`check-security`, `check-clean`, `check-setup`, `check-coins`, `check-your-turn`, `check-problem-bank`, `check-assignments`, `check-appendix`, `check-active`, `check-latex`, `check-columns`,
`check-static`, `test-python`, `test-tools`, `test-live-preview`, `test-explorer`, `test-e2e`,
`site`, `teacher`, `test-site`, then `check-clean` again. Other targets:
`setup-python`, `setup-node`, `setup-quarto`, `audit` (= `check-security`).

Use the repo's tools, not system ones: `.venv/bin/python`, `npm -w explorer`,
`.tools/quarto/bin/quarto`. The Makefile sets `QUARTO_PYTHON` and puts TinyTeX first on `PATH`.

## Map

### Top level

| Path | What it is |
| --- | --- |
| `notebooks/` | **Source of truth for the course.** `NN_<name>.ipynb` student notebooks (`00`–`05`), the modules, also called **the book**; `NN_teacher_guide.ipynb` teacher guides, one per student notebook (`00`–`05`); `part_N_problem_bank.ipynb`, the Admath worksheet problem bank, practice problems for Module N (Style, "The Admath worksheet problem bank"), and `part_N_problem_bank_teacher_key.ipynb`, its answer key (teacher site only); `part_N_worksheet_assignments.ipynb`, the Admath worksheet assignments drawn from the bank, one per deepest section (Style, "The Admath worksheet assignments"), and `part_N_worksheet_assignments_teacher_key.ipynb`, their key (teacher site only), both **generated** by `make assignments`; `assumed_knowledge_teacher_appendix.ipynb`, the book's appendix of assumed knowledge, **generated** by `make appendix` from `docs/assumed-knowledge/` (teacher site only, markdown only, under the CAehi.us Property License 1.0; the one place `docs/` material is shown, by the user's decision of 2026-12-14). License CC BY-NC-SA 4.0, except the appendix. |
| `python/` | The `vecdraw` package, and next to it `plot_tool` (pictures you can turn), in one wheel (pip-installable; Colab installs it from git). |
| `explorer/` | The Angle Explorer: strict TypeScript, ES modules, no framework. |
| `tools/` | Checks and build helpers, run through `make`. |
| `docs/` | `docs/COURSE_DESIGN.md`: **how to write lesson material** (problems first, theorems as shortcuts; read it before adding content). `docs/conventions.md`: **how the course writes math**: vectors are columns, fonts, symbols, the Words table, indexing from 0 and from 1 (rule 2; read it before writing or converting lesson material). `docs/assumed-knowledge/` (alpha quality, under the CAehi.us Property License 1.0: `README.md` how to cite, `skills.md` the list, `research.md` how it was made): the school and contest math the course assumes and does not teach, one numbered line of skills roughly in order of introduction (below 10000: up to AMC 8; 10000s: AMC 10; up to 1000000 for a college math major; milestone codes for grades, contests and college years), which a bank key cites as "Assumes: K ≤ 11800." (user, 2026-12-14). `docs/PLAN.md`: the original restructuring plan and its deviations (history). `docs/superpowers/specs/`: designs agreed with the user, one file per feature, named by date. `docs/research/`: catalogs of research the user brings in (findings, recommendations, verified references, relevance to the course), one file per source, named by date. `docs/todo/*.todo.md`: todo lists (e.g. `scratch.todo.md`, work-in-progress brainstorming of small lesson changes), kept in two parts (restructured 2026-11-27): `# Current (next id N)`, appended to, holds only what is live (main threads, the decisions waiting for the user, one line per open item by thread, the remaining work packages, then each open item's full text); and a prepend-only `# Log`, newest first, holds all history (dated entries, every done item's full text, superseded plans). Ids are never reused; a done item's text moves from Current to the Log. **`docs/` is internal: never link it from, copy it into, or quote it in student or teacher material** (a site test checks nothing from it is published). |
| `notebook-live-preview/` | A live `quarto preview` for projects whose notebooks stay output-free (generic, not course-specific): package in `src/notebook_live_preview/`, tests in `tests/`, `README.md`, and `docs/` (specification, use cases, design with the Quarto experiments, execution plan, a drafted, **unposted** Quarto feature request). The course's settings are `tools/live_preview.toml`. Internal like `docs/`: never published (a site test checks). |
| `notebook-i18n/` | The planned translation tool for notebooks (generic, not course-specific; no code yet): `README.md`, and its research and design documents in `docs/`. Generated documents for the project go there. See "Other versions of the lessons (i18n)". |
| `inputs/` | The user's notes and inputs, filed by date: `inputs/YYYY/MM/DD/descriptive_name.md` (e.g. `inputs/2026/11/20/alt-lingo-comics.md`), sometimes whole folders of research. **Costly research stays out of this public repository** (user, 2026-11-28): The CAehi.us Matrix Math Problem Bank (formerly The CAheius Matrix Problems; two LaTeX volumes of problems with solutions, and their research) live in the user's private CAeHius repository, `math/the_caheius_matrix_problems/`, and `docs/research/2026-11-28-the-caheius-matrix-problems.md` catalogs them. **Only chapters 1 to 3 may be used, cited or discussed** (user, 2026-11-29): the rest awaits the user's inspection. Ask the user before adding anything large or costly here. Every file carries the notice in its own comment lines (`%` in `.tex`), except tables (`.tsv`), PDFs and pictures (`.png`, `.jpg`, `.gif`), which cannot: a `COPYRIGHT.md` in their folder or a parent folder up to `inputs/YYYY/MM/DD/` covers them (`make copyright` writes it). License: the CAehi.us Property License 1.0 (`LicenseRef-CAehi-Property-1.0`, decided 2026-11-28): all rights reserved except non-commercial research with citation; problems quoted from other sources stay their authors'. Internal like `docs/`: never linked from, copied into or quoted in student or teacher material, and never published (a site test checks). |
| `course.toml` | The one course-wide setting file: repository URL and ref Colab installs from, and the course version's major and minor numbers (`[version]`). |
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
| `site.css` | The site's styles: "Remember..." callouts in hot pink and big math (`.big-math`), which `stage_site.py` gives the notebooks' styled `<div>`s; code and printed output at 0.8rem, long output lines wrapped, prose, code cells and their output, pictures and tables all capped at one reading width, 50rem, so their right edges line up (user, 2026-12-30: "their mismatching width is jarring"; "same goes for code blocks and tables"; only the speed bumps span the column; `_quarto.yml`: `grid: body-width: 1500px`, at most; the table of contents on the left, no right margin column; every `###` sub-part always listed, `toc-expand: true`, scratch (228), user, 2026-12-27: "I'd like sub-parts to be visible and clickable in the lhs panel in the webview"; the docked sidebar holding it is sticky with its own scroll bar; the `a11y` code colors; scratch (211)). A site test checks that no output scrolls sideways at 1440px and that text, code, pictures and tables stay within 50rem. Before every `##` and `###` heading a large section sign, 2.6 times the text, in deep aubergine (#2A0B3F; light lilac in dark mode), and before each Mastery Coins heading a gold coin, our own SVG (`stage_site.py` gives those headings the class `coins`); site only (scratch (224); user, 2026-12-16). |
| `site-speedbump.html` | The website's speed bump (scratch (225), rebuilt as (230); user, 2026-12-27: "insert a hidden frame, 100% wide, whereby when the mouse enters that area, that it captures the mouse and scrolls several pages before the inner page is exhausted"; 2026-12-29, a sticky panel pinned through a stretch of page; rebuilt 2026-12-30: "the red bars are very fat, is there anyway to capture them as they enter the screen and display(or move scroll) so that they're located at the bottom of the screen as we wait for next section to come onto screen? right now, it's a centered red box as we wait, which kind of .... not suggestive of "hey, you better read all of that above""; "(I want to see text/images above the bumpers)"; "I noticed a white page scroll in the current bumper impl", the old empty stretch, now gone): a script and its `<style>`, put at the top of each page's body by `_quarto.yml` (`include-before-body`; `site-progress.html` stays in `include-after-body`), that puts in each bump as soon as its heading has loaded (a `MutationObserver`, a last pass at `DOMContentLoaded`): a slim striped bar the column's full width, and nothing else, no empty page height (user, 2026-12-30: "If we're confident of the capture, we can narrow the red and orange speed bumps to a one or two line (and then use a brighter red to increase visibility)"). **part**, before each `##` Part (but the page's first, under the title and setup), about two lines tall, bright red and charcoal stripes (#FF1F1F; #E01818 in dark mode); **small**, before each Mastery Coins heading and, in the six modules only, each "Beyond the coins" `###`, the Deep End (`# The Deep End`), each `## Deep N` but the first (right under the Deep End's bump) and every other `##` after the first Part (the cheat sheet, the proficiency check, "The names for this", "Check yourself", ...; not Quarto's footnotes), about one line, yellow and charcoal. Never blue or orange (yellow, not the orange the user also offered); the words sit on a solid chip, dark on white (about 17 to 1). The hold: when a wheel or touch scroll down brings a bar's bottom to the window's bottom, the page is held there, so the end of the section just read fills the screen above it; the root's `overflow: hidden` (class `speed-bump-held`; `scrollbar-gutter: stable` keeps the layout still) plus a scroll listener that puts the page back, since Chrome makes a gesture's later wheel steps uncancelable. While held, scrolling down spends the bump instead of moving the page: `TIERS` at the top of the script, a Part 3.75 screens of wheel travel, a small one 1.5, and a gesture (wheel steps with no pause of `GAP`, 250 ms; one touch) spends at most a third of a Part (all of a small one), the gesture that brought the bar down nothing; so a Part takes four flicks (one long fling never passes), a small one two, as the old tiers did. A progress bar in the bump's own color fills along the bar's top edge while held, full once it lets go (user, 2026-12-30: "bumpers can please also trigger an equally colored progress bar please"), and the sign says the percent left (user, 2026-12-30: "(% of bumper remaining being the text)"): "Speed bump: 67% left · Get ready for Parts 0.2 to 0.6" (user, 2026-12-30: "Get ready for Parts 0.2 to 0.6", the last Part from the table of contents) to "Here comes Part 0.2: <title>"; "Speed bump: 100% left · Before Mastery Coins 0.2" (or "Before Deep 3: Is the shortcut ever longer?") to "Here comes Mastery Coins 0.2". A hold that spends nothing for `IDLE_MAX` (1.5 s) lets go, so nobody is trapped; the bump keeps what was spent, and the next gesture down at the bar is held again (a gesture still going at the cap may pass). Only the wheel and touch are held: keys, the scroll bar, links and find-in-page pass as always, and a key or mouse button ends any hold. Scrolling up is never held and ends a hold (user, 2026-12-30: "don't block the other way, when scrolling up, these shouldn't bump speeds"); a reader who goes back up more than a screen above a bar finds it whole again. Decoration: `aria-hidden`, no animation. Site only; `explorer/e2e-site/speedbump.spec.ts` tests it. The problem bank and the assignments get no bumps (user, 2026-12-30: "Problem bank and assignments do NOT need speed bumps"). |
| `site-width.html` | Site only, put first in each page's body by `_quarto.yml` (`include-before-body`): a "Page width:" dropdown at the top of the text, "Narrow, left" (the default), "Narrow, centered" or "Full width" (user, 2026-12-30: "we can put a selection at the top of the page to use a default width (left/center justified choosable) and then also a full-width version"; "let's just use words dropdown for simplicity"), kept in `localStorage` and set on `<html>` as `width-narrow-left`, `width-narrow-center` or `width-full` before the page is drawn; `site.css` does the rest (centering the 50rem blocks, or lifting the cap). `stage_site.py` (`FILES`) copies it. |
| `site-progress.html` | Site only, put after each page's body by `_quarto.yml` (scratch (229); user, 2026-12-27: "it would be nice to show how much there is left in a section. as well as in exercises it would be nice to get a hint as to number of problems"): on problem bank and assignments pages every `##` and `###` heading and its table of contents entry says how many problems it holds, "(18 problems)" (`h4`s `P a.b.c.n` / `A a.b.c.n`), and in the book every Mastery Coins heading "(11 coins)"; one thin bar says how much of the `##` Part being read is still below the window, "69% of Part 0.4 below" in words (the Part named by its number, "Assignment 0.4.2" or "Deep 3" likewise, else the heading up to its colon, "Cheat sheet"; hidden above the first `##` section; aubergine, lilac in dark mode; no screen count, user, 2026-12-30: "the \"20 screens\" part is misleading. Might as well just use 95% left and status bar"), measured from the Part heading to its section's end, which is just before the next Part's speed bump, and leaving out the small bumps inside the Part. The bar sits at the top of the table of contents, just under "On this page" and outside its list: sticky, with the sidebar's background (and a shadow of it over the sidebar's top padding while stuck), so it stays at the top of the table of contents' window while the list scrolls under it (user, 2026-12-30: "It looks completely fine on part 0.4, but not in part 0.0 which has many subsections. I think the right solution is for the progress bar to just be located at the top outside of the box so it doesn't move, and label it \"xx% part below\""); `pointer-events: none`. The table of contents follows the reader (user, 2026-12-30: "at load, the left nav bar should show the current section and that %-- left message [...] As we scroll, it should move up smoothly so that the next section is where it is once we arrive at it"): the entry of the section being read (any `##` or `###` entry, the last whose heading has reached the top of the window, where a link or a load with `#section` puts it) sits a quarter of the way down the table of contents' own window, also on a load with `#section`; its scrollTop is interpolated between that entry's place and the next one's by the reader's progress through the section, so it slides without jumps; a jump (a link, a load) glides over a few frames, at once under `prefers-reduced-motion`. If the reader scrolls the table of contents and the current entry stays in view, where they left it becomes the place, and the next entry arrives there (user, 2026-12-30: "if I scroll the left bar some where and current section is on screen, then that's the place where next section scrolls to not top 1/4"); out of view, the place is a quarter down again. A slide-rule highlight (user, 2026-12-30: "Add the slide-rule style highlighter over current section, again scrolling smoothly to next section if possible"), a faint aubergine glass band (lilac in dark mode) with thin lines at top and bottom, `pointer-events: none`, lies over the entry being read, sized to it; the entry's band fades out and the next entry's fades in by the same progress, at most two lit (user, 2026-12-30: "since the text have different heights, it might be better to alpha fade the highlighted section one down to zero and the other up to, whatever transparency background should be"). Only the table of contents scrolls, never the page; it looks again after the load, the speed bumps and Quarto's own sidebar scroll, so ours wins. Plain JS with its own `<style>`. `stage_site.py` (`FILES`) and `tools/live_preview.toml` (`site-*.html`) copy it into the stage. |
| `README.md` | For anyone opening the repo: what it is and who it is for, the link to the published site on GitHub Pages (`https://frcusaca.github.io/admath/`, `make publish`; user, 2026-12-30), a table of "Open in Colab" links to every module, its problem bank and its homework (checked by `tools/tests/test_readme.py`), quick start, requirements, licenses. |
| `maintainer.readme.md` | The human maintainer's manual: add, change, build, deploy, troubleshoot. |
| `SECURITY.md` | Security record: every finding (SEC-NNN) and how we monitor. |
| `AGENTS.md` | This file. `CLAUDE.md` only imports it. |
| `LICENSE.md` | Which license covers what. `LICENSES/` holds the texts (never edit by hand). |

Generated and ignored (never commit): `_version.yml` (the footers' version), `.venv/`, `node_modules/`, `.tools/`,
`.build/`, `_site/`, `_site-teacher/`, `dist/`, `explorer/dist/`, caches.

### `python/` (vecdraw and plot_tool)

| Path | What it is |
| --- | --- |
| `src/vecdraw/__init__.py` | The drawing library kids read (`new_grid`, `draw_vector`, `draw_arrow`, `draw_path`, `draw_point`, `draw_dots`, `draw_skewed_grid`, `draw_digit`, `draw_histogram`, `draw_word_counts`, `draw_matrix`, `draw_product`, `angle_between`, `show`, `COLORS`). `draw_matrix` and `draw_product` draw matrices as grids of numbers in brackets, each row in a thin box named "row 1", "row 2", ... on its left and each column in one named "column 1", ... slanted above it; `draw_matrix(M, row=i, column=j)` lights up row i and column j in yellow with their math names $M_{i\cdot}$, $M_{\cdot j}$; `draw_product(A, B, entry=(i, j))` lights up row i, column j and the box they fill, indexed from 1, and names each box $\langle A_{i\cdot}, B_{\cdot j} \rangle$ (Module 5); a flat vector on the right, `draw_product(M, v)`, stands up as a column and its boxes read $\langle M_{i\cdot}, \mathbf{v} \rangle$. Both take the names the lesson uses, `draw_matrix(party, name="M")`, `draw_product(M, v, names=("M", "v"))` (user, 2026-11-27: "Names should match when talking about the same thing"); a one-letter name is slanted, a longer one upright. `draw_vector` and `draw_arrow` take an optional `label_prefix` ("p +"), written first in a dash-dot box before the solid label, to show a copy of a vector put down at a point (Part 0.1). `draw_word_counts(vectors, words, groups, names=None, more=False)` draws word-count vectors (bags of words) side by side as tall columns of numbered boxes, each with a gray bar on one shared scale (from the middle when an entry is negative), the words on the left and each group of words, `[["fish words", 2], ...]`, as a light band with its name written in it (Okabe–Ito green, reddish purple, yellow; never blue or orange); `more=True` puts dots above and below each column to say the vectors go on (Part 0.2's three writers, M 0.2.12 to M 0.2.16, and M 0.3.11; scratch (218)). |
| `src/vecdraw/_blank.py` | The blank `___` for exercises: one object (`BLANK`, tested with `is`) that prints "(This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)"; arithmetic on it stays a blank. `_predict.py` puts it in the notebook as `___`; every drawing function in `__init__.py` answers it with the same reminder instead of an error. |
| `src/vecdraw/_tools.py` | Unit tests for tools a kid builds in one part and uses later: `check_tool(name, got, want)` (end of the building cell: a ✓, or a short red "Stopped: Not finished yet ..." that stops the cell) and `needs_tool(name, "Part 3.3")` (top of a later cell that uses it). The first run of a cell's code only prints the red message, once, and goes on, so Run all gets past an unbuilt tool; from the second run of the same code on, it stops. Loaded by `_predict.py` with the blank; builds only print. |
| `src/vecdraw/_predict.py` | The `%guess_first` magics (line: one expression; cell, `%%guess_first`: the whole cell runs hidden on its first run, output captured, figures closed, plot_tool's plotly-program flag restored, an error still shown and stopping the cell through `CellStopped`) and `%%your_turn`, loaded with `%reload_ext vecdraw._predict`, which also registers a `pre_run_cell` hook (once, unregistered on reload) that tells `_tools` which cell runs. Private name on purpose (see Gotchas). Builds set `VECDRAW_ALWAYS_RUN=1` to show every answer. |
| `src/vecdraw/explore.py` | `explore_angles(*vectors, names=None)`: displays an object whose mimebundle has `text/html` (embedded explorer) and `image/png` (matplotlib fallback for PDF). |
| `src/vecdraw/static/angle-explorer.iife.js` | **Generated** by `make explorer`; committed so `pip install git+…` needs no Node. `check-static` compares it with a fresh build. |
| `src/plot_tool/__init__.py` | `plot_tool`: ready-made pictures you can turn with the mouse (plotly), **not** part of vecdraw (rule 4 is about vecdraw; plot_tool is plain and commented, but not written for kids to change). One module per lesson part that uses a picture, named after it. |
| `src/plot_tool/_figure.py` | `TurnablePicture`: the value every picture returns. Its mimebundle has `text/html` (plotly, turnable), `image/png` (matplotlib still, for the PDF) and `text/plain` (one sentence). plotly's program (about 5 MB) goes inline into the first picture of a Python session and later pictures reuse it; in Colab it always comes from plotly's CDN. |
| `src/plot_tool/static/three.min.js`, `THIRD_PARTY_NOTICES.md` | **Vendored** three.js r128 (MIT, 603 KB), the npm package `three` at exact version 0.128.0 in the root `package.json` (so `npm audit` covers it), copied in whole; `check-static` and `tools/tests/test_three.py` fail if it differs from `node_modules/three`. The notice and MIT text sit next to it and in `LICENSE.md`. `tools/copyright.py` leaves it alone (`VENDORED`) and checks that it keeps its license line. No CDN, so the hand model works offline (user, 2026-12-11). |
| `src/plot_tool/module0/part1.py` | `which_way_is_up(vector)`: the same list drawn with z up (ours) and y up (Roblox), Part 0.1; `right_hand_rule()`: three sets of axes (ours, Roblox's, one with z flipped) with a curved arrow from x to y and the right thumb, to show which are right-handed, Part 0.1; its axes in the CAD colors, the hand model's `AXIS_COLORS` (x red, y green, z blue, by name, so Roblox's up axis is green). |
| `src/plot_tool/module0/hand_model.py`, `static/right_hand_model.js` | `right_hand_model(mode="fingers", hand="right", view="iso", height=420, controls=True, caption=True)` (importable from `module0.part1`), Part 0.1: the user's three.js hand on z-up axes (point rule, curl rule, right and left hand, views, drag to turn; ported from `inputs/2026/12/11/right_hand_rule.py`, relicensed with the user's permission). Its value has the three mimebundle parts: `text/html` is an `<iframe srcdoc>` holding a small page of its own, with the vendored three.js (about 0.6 MB) and the model's program inline (**each model carries its own copy**: a separate document cannot share the notebook's, so a lesson shows few models; no CDN, works offline and in Colab); `image/png` is a matplotlib still for the PDF (axes, the fingers' curve and the thumb, named in words); `text/plain` one sentence. It opens on the palm, from the octant where x is negative and y and z positive (azimuth 135°, elevation 35.26°; the left hand's 3D view is the mirrored octant, (-x, -y, +z), since its palm faces -y), and the PDF still is drawn from the same view (scratch (212)). Axes in the CAD colors, x red, y green, z blue (the user's shades, decided 2026-12-13), with their names written; the curl arrow reddish purple, as in `right_hand_rule()`, whose axes share these colors. |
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
| `nbutil.py` | Shared helpers: load/save notebooks in Jupyter's format, list student/teacher notebooks, the problem bank (`problem_bank_notebooks()`) and its keys (`problem_bank_keys()`), the worksheet assignments (`assignment_notebooks()`) and theirs (`assignment_keys()`), the appendices (`appendix_notebooks()`, `*_appendix.ipynb`; `run_notebooks.py` asks no "Check the key" of them); `all_notebooks()` is all of them. | – |
| `run_notebooks.py` | Execute notebooks, four at a time (`NOTEBOOK_JOBS`, default 4; user, 2026-12-16: "slighly parallelize"); teacher guides and every key (problem bank, assignments) must print "All N checks passed."; `--write DIR` saves executed copies. | `notebooks` |
| `stage_site.py` | Copy the Quarto project to `.build/site/` and execute the notebooks there; point `<<`/`>>` and keep the skip-the-setup line (and a problem bank's or assignments notebook's link back to its book) at the site's pages, turn hover hints into footnotes and "Remember..." boxes into callouts, and mark Mastery Coins headings `{.coins}`. `--notebook SRC --into DIR` does that for one notebook (the live preview's executor). | `stage` |
| `live_preview.toml` | The course's settings for `notebook-live-preview`: what to execute, copy and watch, the stage folders, the `teacher` variant, and what goes stale when a notebook is added, removed, renamed or retitled (`listing_pages`: `index.qmd`; `restage_neighbors`: the `<<`/`>>` strips). | `preview-watch`, `preview-watch-teacher` |
| `check_clean.py` | No outputs in notebooks; `---` rules followed by a blank line (`--fix`). | `check-clean`, `strip` |
| `check_coins.py` | Each Mastery Coin has exactly one answer-key row, and the reverse. | `check-coins` |
| `check_your_turn.py` | Each "Your turn" is followed by a code cell; each `%%your_turn` has a valid, unique name; "Run all" never needs a name only a skipped cell makes; the blank `___` appears only in an exercise's cell; `%%guess_first` only as a cell's first line and never in an exercise's cell; no later cell reads a name a `%%guess_first` cell binds unless it, or a plain cell between, sets it again first (Python's `ast`, in order, statement by statement; a `%guess_first` line counts as its expression; a guess cell may read plain cells' names). | `check-your-turn` |
| `check_problem_bank.py` | Each problem bank notebook's sections mirror its book's deepest sections (each Part's opening and its `###` headings, as `### a.b.c: Title`); problem ids `P a.b.c.n` are well formed, are indexed from 0 in their section and appear once; each problem names its kind and has a code cell (an (on paper) cell prints only labels and blanks); each problem has exactly one key row, and its "Also uses:" names only earlier sections (of any module's bank), and its "Assumes: K ≤ N." a code of `docs/assumed-knowledge/` (the list is `skills.md`); no problem leans on a label only the book gives (`BOOK_LABEL`: "theorem 0", "the book's", "of the book", "Check yourself [", "the table above", "at the start of Part 0.5"). | `check-problem-bank` |
| `assignments.py`, `assignments.toml` | The Admath worksheet assignments' library: read the worksheet problem bank and its key (`read_bank`), pick each section's New problems (`new_picks`) and draw its Old ones from every earlier section with weights e^(-uses) (`draw`, NumPy's `RandomState`); the settings file holds the seed and the sizes. | – |
| `make_assignments.py` | Write the Admath worksheet assignments and their keys from the worksheet problem bank, one draw through every module, then `sync_setup.place_skip` adds the skip-the-setup line and anchor (`--check`: the committed ones match a fresh run, and no problem needs a section after its assignment; `--print-summary`: how often each bank problem is used). | `assignments`, `check-assignments` |
| `make_appendix.py` | Write `notebooks/assumed_knowledge_teacher_appendix.ipynb` from `docs/assumed-knowledge/` (README.md and skills.md, Markdown with LaTeX, the source of truth): a title cell, the README, one markdown cell per heading of the list (each marked for `check-columns`), the Property License footer; `--check`: the committed one matches a fresh run. | `appendix`, `check-appendix` |
| `check_active.py` | Reading runs longer than 3 paragraphs in Modules 0 to 2 (warns; `--strict` fails); code cells with 3 or more prints need a label on each (fails in `STRICT_PRINTS` modules, the problem bank and the assignments). | `check-active` |
| `check_latex.mjs` | Every `$…$`/`$$…$$` parses with KaTeX (strict); no product signs, except `\cdot` in exactly `_{i\cdot}` / `_{\cdot j}`; no hat on a bold vector (the unit vector is a bold 1 with the vector as subscript, `docs/conventions.md`, Fonts), except in a cell whose first line is `<!-- check-latex: hat shown on purpose -->` (Part 0.3's one sentence on what other books write). | `check-latex` |
| `columnize.py` | The guard that keeps vectors columns (scratch (194); `docs/conventions.md`, "Vectors are columns"): finds every written-out sideways vector in a notebook's markdown math, numbers, letters, `\dots` or entries with units, `[3, 4]`, `[x, y]`, `[400 \text{ m}, 60 \text{ s}]`, and every list of slot names in plain prose, `[goldfish, snails, plants]` (scratch (207); links, code, hover titles and math are not prose), with its cell id, its kind (display, inline, heading, table, grid, prose) and its context (`--report`, the default); `--check` does the same and exits 1 if there is any (`make check-columns`); `--display` rewrites only the display-math ones into tall `bmatrix` columns, with `\left\langle`/`\left\lVert` around them (a vector inside a matrix or array, kind grid, may be a row and is only reported). Never touches code cells, code spans, hover-hint titles, links, `\texttt{}`, intervals (`\in [0, 1]`, "over", "leaves", "in", ...), indexes `v[1, 2]`, lists of bold vectors, Roblox numbers, Part 0.4's marked cell, Check yourself ids `[m, p, n]` (module m; student notebooks: in a cell about Check yourself; teacher guides: anywhere), or a cell whose first line is `<!-- check-columns: rows on purpose -->`. | `check-columns` |
| `sync_setup.py` | Write the setup cells, the `<<` / `>>` chapter navigation (cells `nav-top`, `nav-bottom`) and the skip-the-setup line (in `nav-top`) with its `<a id="start"></a>` anchor cell (`start`) from `course.toml` (`--check`); a problem bank or assignments notebook gets the same setup cells and one link, back to its book (`make_assignments.py` writes them the same way); and, in the six modules only, the "Before you read" line between the top strip and the skip line, inviting a restart and run all (`RUN_ALL_HTML`; the site leaves it out). | `sync-setup`, `check-setup` |
| `copyright.py` | Copyright + SPDX license line in every file, in its comment syntax (`.tex` too); `.tsv`, `.pdf` and picture (`.png`, `.jpg`, `.gif`) files, allowed only under `inputs/YYYY/MM/DD/`, are covered by the nearest `COPYRIGHT.md` up to that folder (`--fix` writes it); `inputs/` gets `LicenseRef-CAehi-Property-1.0` (`PROPERTY`), and a notebook there names it in its title and footer lines; syncs license copies with `course.toml`. | `copyright`, `check-copyright` |
| `check_gitignore.py` | Junk is ignored, source is not, nothing committed is ignored. | `check-gitignore` |
| `check_security.py` | `npm audit` + `pip-audit` advisories must all be tracked in `SECURITY.md`. | `check-security` |
| `version.py` | The course version `vMAJOR.MINOR.PATCH`: major and minor from `course.toml`, patch = `patch_base` + commits since `since`; `--write` writes `_version.yml`, which Quarto reads for the footers. | `version`, `stage`, `preview-watch` |
| `check_agents.py` | This file mentions every top-level entry, tool script and `make` target. | `check-agents` |
| `publish_pages.py` | Publish the built `_site/` to branch `gh-pages` without checking anything out (a separate index under `.build/`, `git --work-tree=_site add --force`, `commit-tree` on the last published commit, adding `.nojekyll`), push it, and tag the source commit `pages/vX.Y.Z`; refuses when the tree is dirty, HEAD is not pushed, or `_site/` shows another version (`problems()`, tested). | `publish` |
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
  In the six modules a "Before you read" line between the strip and the skip line invites a
  restart and run all (Colab and Jupyter menu names); `stage_site.py` rebuilds `nav-top` from the
  strip and the skip line only, so the site drops it, and the PDF drops raw HTML anyway.
  Under the top strip it also writes one line, "Skip the setup: jump to the Warm-up" (or `to Part 3.0`, or a quoted
  title such as "About this notebook"), a link `#start` to a markdown cell of its own, id `start`, holding
  `<a id="start"></a>`, put just before the first markdown cell after the setup block (so the lesson's cells stay
  untouched, and the site, Jupyter and Colab share one target; `make_assignments.py` calls the same
  `place_skip`). The six modules, the banks and the assignments get it; teacher guides and keys have no setup block,
  so they get neither. `stage_site.py` keeps the line. The PDF drops it with the strip (raw HTML).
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
- **A `metadata-files` file replaces a list it sets; `header-includes` is the key that adds.** `_version.yml`'s PDF footer first used `include-in-header` and wiped `_quarto.yml`'s own (copyright footer); it uses `header-includes` with `\AtBeginDocument{\ofoot*{...}}`, the version beside the page number (in the center it overlapped the long copyright line, 2026-12-11) (the order of the preamble parts is not ours to rely on). `metadata-files` is a top-level key, not under `project:`.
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
- **Create a worktree with `SKIP_SETUP=1 git worktree add ...`.** The slot's
  `post-checkout` hook (`core.hooksPath`, `farm-hook`) runs `slot-setup` on every new
  worktree, which installs into the worktree's `.venv` and `node_modules`; through a link
  to the main checkout's it rewrites those: the shared `.venv`'s editable vecdraw then
  points at the worktree (`requirements.txt` has `-e ./python`), and `import vecdraw`
  breaks everywhere once it is removed, and a linked `node_modules` was emptied (seen
  2026-12-13 and 2026-12-14). For the same reason never run `make setup` or
  `make setup-python` in a worktree that links the main `.venv`. Repair with
  `make setup-python` (and `make setup-node`) in the main checkout. Give a worktree its
  own `node_modules` (`make setup-node` there); link only `.venv` and `.tools`.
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
- **A loop, a comparison or an unpacking over a blank crashes the build** (`for c in ___`,
  `gap < best_gap`, `c, d = ___`: "'Blank' object is not iterable"), since every bank cell runs
  unfilled in `make stage`. Keep the blank a whole answer (`weights = ___`) and put the code that
  uses it under `# To check: delete the # at the start of each line below, and run the cell again.`,
  every line commented; a bank key's "Check the key" cell uncomments the lines below that marker.
- **The blank `___` also breaks NumPy and Python functions:** `np.arccos(___)` and `abs(___)` raise an
  error, though `___ + 1` stays a blank. Put the blank where the whole expression goes
  (`angle = ___`), as the problem bank's cells do.
- **A code cell of many pages breaks the PDF:** LaTeX stops with "Dimension too large" (a framed
  box taller than TeX can measure; seen 2026-12-07 with the problem bank key's one big check cell).
  Split long generated cells, as the bank's key splits its data by Part.

- **A model in an `<iframe srcdoc>` is a page of its own,** so `right_hand_model()` cannot share the notebook's three.js and carries a copy (0.6 MB; the Part 0.1 page grew to 6.3 MB). Keep one model per lesson part. The iframe's height is fixed, so it must leave room for a caption of three lines and two rows of buttons: on the site's narrow column the first guess (96 + 64 px) cut the buttons off (seen 2026-12-11). Escape only `&` and `"` in `srcdoc`; Quarto leaves the inlined scripts whole (a site test checks). Never read the site test's "no CDN" as "no network": the site's own KaTeX fonts come from jsDelivr.
- **`pkill -f <pattern>` kills its own shell** when the pattern also appears in that shell's command line. Use `ps -eo pid,args | grep "[h]ttp.server 8765" | awk '{print $1}' | xargs -r kill`. Stop only processes you started: the machine may run other people's jobs.
- **A network drop fails `test-site`** with "katex is not defined" (KaTeX comes from jsDelivr). Rerun `make test-site`, then `make check-clean`; it is not a code bug.
- **`quarto render --to pdf` run by hand** fails to load fonts with the system TeX: put TinyTeX first, `PATH="$PWD/.tools/TinyTeX/bin/x86_64-linux:$PATH"` (the Makefile does).
- **A Playwright MCP browser, if your harness has one,** opens only files under the repository and blocks `file:` URLs: serve the page with `python -m http.server` from `.playwright-mcp/` (ignored), look, then delete it.
- **The tools need Python 3.13 or newer** (`notebook-live-preview` uses `PurePath.full_match`; on 3.12, 16 of its tests fail). `uv venv --allow-existing` swaps in uv's default interpreter on every `make setup`, so a `.venv` rebuilt by hand with another Python does not stay: `setup-python` asks for `--python ">=3.13"`. uv's own downloaded Pythons live in the home folder and may vanish with it; a system Python 3.13+ survives (2026-12-13).
- **On a server, the browser tests run on `chrome-headless-shell`** (Chrome for Testing): the Playwright configs use `CHROME_PATH` when it is set, else `channel: "chrome"`, and the Makefile sets it from `PATH` when `/opt/google/chrome/chrome` is missing. No X server is needed (2026-12-13).
- **OpenBLAS starts a thread per core in every Python that imports numpy.** On a 48-core slot with a 2048-process limit, the parallel e2e workers ran out (`pthread_create failed`, an e2e test failed); the Makefile exports `OPENBLAS_NUM_THREADS=1` (2026-12-13). Chrome hit the same limit with Playwright's default of one worker per two cores (24 browsers), so `explorer/playwright.config.ts` caps it at 4 workers.
- **A hidden `%%guess_first` run must not change session state that a later shown run relies on.** plot_tool sends plotly's program only once per session, so the magic restores `_figure._plotly_program_sent` after a hidden run. In ipykernel a traceback goes straight to the front end, past `capture_output`; in a plain IPython shell it is captured, so the magic shows what it captured when the cell fails.
- **`scroll-snap-stop: always` does not stop a burst of wheel steps in Chrome** (2026-12-29, chrome-headless-shell, `page.mouse.wheel` and CDP `Input.synthesizeScrollGesture`): one burst of 40 steps ran through three `always` snap points, the same path as with `normal`; `proximity` did nothing, and `mandatory` yanked the page to a snap point when it was turned on and held it at the last one. The speed bump's speed limit holds the page in JavaScript instead (`site-speedbump.html`).
- **Quarto rewrites the left table of contents' `href`s after the page loads;** a script that looks up an entry by `a[href="#id"]` finds nothing then. Use `data-scroll-target="#id"` (2026-12-27).
- **A script put after the body runs only once the whole page has loaded,** and a big page shows its first screens long before that: Module 0's page (6.4 MB) showed Part 0.0 about 4 s before an `include-after-body` script ran (the inline scripts of Part 0.1's pictures hold the rest back), so a reader who scrolled at once was past the first speed bump before it existed (user, 2026-12-30: "for part 0, the first speed bump fails"). A script that must act on what the reader sees first goes in `include-before-body` and watches the page load (`MutationObserver`), as `site-speedbump.html` does.
- **`check_tool`'s red message uses IPython's `set_custom_exc`,** which holds one handler
  per shell: `_predict.py` registers it for `NotFinishedYet` and `CellStopped` only. Another
  `set_custom_exc` call would replace it.

## The version number

The course has a visible version, `vMAJOR.MINOR.PATCH` (user, 2026-12-10; scratch (198)),
shown in the footer of every site page (right) and every PDF page (right, beside the page number). `course.toml`'s
`[version]` holds `version = "0.7"` (major.minor), `since` (a commit's full hash) and
`patch_base`; **the patch is computed**, `patch_base` plus `git rev-list --count <since>..HEAD`
(`tools/version.py`, `make version`), so no commit edits a file to bump it. Never write a
patch number by hand. Only the user decides a minor or major bump (the main session
suggests them at milestones); it is one commit that sets `version`, `since` to the
current commit's full hash and `patch_base` to 0 (`maintainer.readme.md`). History on `jia`
must stay linear (fast-forward merges or cherry-picks), or the count differs between
machines. Without git or the commit it reads `v0.6+unknown`. The footers get it at build
time only: `make stage` and `make preview-watch` run `tools/version.py --write`, which writes
the generated, ignored `_version.yml`, listed under `metadata-files` in `_quarto.yml`.
`make test-site` checks the rendered pages show what `tools/version.py` computes.

## Keep this file up to date

AGENTS.md is part of the code. **In the same commit** as the change:

- Add, move, rename or remove a top-level file or folder, an `explorer/` or
  `python/` module, or a `tools/` script → update the map.
- Add or change a `make` target or what `make check` runs → update "Commands".
- Learn something that cost you time → add it to "Gotchas".
- Change a rule or convention (only when the user asks) → update the rules here, or
  `docs/conventions.md` for notation, symbols, words and indexing.
- Find a security problem → add it to `SECURITY.md`, not here.

`make check-agents` (part of `make check`) fails when a top-level entry, a
`tools/` script or a `make` target is not mentioned in this file. It can't check
that descriptions are still true: read the section you touched before committing.
