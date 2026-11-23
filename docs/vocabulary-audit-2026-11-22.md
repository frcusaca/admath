<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Vocabulary audit: kid words and linear algebra terms (2026-11-22)

A read-only audit by a subagent (Claude Opus 5.5) of `notebooks/00`–`04` and
teacher guide 00, after the user said: "It is a linear algebra teaching tool,
right? we're trying to teach linear algebra." Kid words stay as bridges, but
the standard term is introduced (bold, plain words, where the idea first
appears) and then used. Scratch items (160)–(167) track the work. Cell ids
refer to the notebooks as of commit 02aae6b. Notebooks: M0–M4, TG = teacher
guide 00.

Already done before this audit landed: scalar and scalar multiplication
(Part 0.2), unit vector and normalizing (Part 0.3; the audit's point that
"normalize" was never defined is fixed), zero vector (Part 0.2, used in M0–M4).

## Contradictions (decide first)

1. **"dimension" has two meanings.** M0 `how-many-slots`: "the number of
   slots"; M4 `f461c843`: "the number of moves in a basis"; M4 Check yourself
   `376aede8` asks for the "dimension of that line" $y = 3x$ (M0's meaning
   gives 2; the answer is 1). AGENTS.md's Words table has only M0's meaning.
2. **Matrices as rows or columns.** AGENTS.md rule 2 and TG: "a matrix is a
   stack of row vectors". M1 Deep 0 `d2b11e2f`, M3 Deep 1 `12458624` and Deep 3,
   M4 `373c772f`, `af8366a0` ("Each column of the table is one move"),
   `ebb9bbee` build tables with `np.column_stack` (what `np.linalg.solve` needs
   for weights).
3. **Triangle inequality named or not.** TG and M 0.3.10's notes keep it
   unnamed on purpose; the new rule says name it.
4. **"normalize"** (fixed since: Part 0.3 defines normalizing). Still note:
   "normalized inner product" is a second meaning of the word.

## Stand-ins

| # | Kid word, as used | Standard term(s) | Introduced? Consistent? | Where and how | Pri |
| --- | --- | --- | --- | --- | --- |
| 1 | "home", "start at home, [0, 0]" (M0 `two-readings`, `routes-intro`; M3 `is_home`; M4 Deep 3) | **origin** | Never in student notebooks | M0 `two-readings`: "Home is called the **origin**: where the axes cross"; "home (the origin)" once per module | high |
| 2 | "move", "drive mode", "mode a" (M1–M4) | **vector** | Bold in M0 `1cb1c85c`; M1–M4 rarely say vector; the "names for this" define span, dependent, basis "of moves" | Each "The name(s) for this" (M1 `533b8ccd`, M2 `fd5ecbb4`, M3 `9f08a116`, M4 `f461c843`): "vectors (your moves)" | high |
| 3 | "trip", "legs" | linear combination; its terms | Bold in M1 `533b8ccd`; "trip" dominates M3 | M3 `9f08a116`: "a linear combination (a trip)" | low |
| 4 | "minutes of each mode", "amounts" | **weights** / **coefficients** | Weights bold in M1 and used; "coefficient" never | M1 `533b8ccd`: "also called **coefficients**" | med |
| 5 | "staying parked" (M3 `438f6e7d`, `607b1411`, `9f08a116`) | **trivial linear combination** (all weights 0) | Never | M3 `9f08a116`: "Staying parked, all weights 0, is the **trivial** combination" | high |
| 6 | "round trip" (M3, M4 Deep 5) | **nontrivial linear dependence relation** | Only through the kid word | M3 `9f08a116`: "A round trip is a **nontrivial** linear combination that equals the zero vector" | high |
| 7 | "redundant", "wasted", "useless", "nothing new" | a vector **in the span of the others** | "redundant" bold in M3; four names | M3 `9f08a116`: "Redundant means: it is in the span of the other moves" | med |
| 8 | "independent directions", "the direction counter" (M3 Deep 1, Deep 3) | **rank** | Named, not bold | Bold it | low |
| 9 | "What is special about k compared with a?" (M2 `47cd2274`); "along the same line" (M3 Deep 4) | **scalar multiple**; **parallel** | Never | M0 Part 0.2 near `scale-picture-intro`; reuse M2 2.2, M3 Deep 4 | high |
| 10 | "the opposite" (M0 `8903a385`, `typed-out-more`, M 0.2.10) | **negative** $-\mathbf{x}$; additive inverse | Kid word only | M0 `typed-out-more`: "also called the **negative** of $\mathbf{x}$: adding them gives the zero vector" | med |
| 11 | "flips it around" (M0 `b64088aa`, `typed-out-more`) | opposite direction | Never; "flip" will clash with reflection | Add "points in the **opposite direction**" once | low |
| 12 | "slanted box" (M0 `order-picture-talk`) | **parallelogram** | Never | Same cell | med |
| 13 | "order of adding does not matter" (M0 `order-picture-talk`, M1 Part 1.4); "grouping never changes" (M0 `routes-conclusion`); M 0.2.9 | **commutative**, **associative**, **distributive** | Never in student notebooks (TG has them) | Those cells | med |
| 14 | "tip to tail", "tip", "start" | head-to-tail rule; head/tail | Fine as is | Optional | low |
| 15 | "length", "size" | **norm** (magnitude) | Norm bold in M0 `ded4052c` as NumPy's name; "size" also means the inner product's absolute value in 0.4 | `ded4052c`: "Mathematicians also call the length the **norm**"; "norm" in L_p prose | med |
| 16 | "perpendicular", "right angle" (M0 0.4 `0e70ee69`) | **orthogonal** | Perpendicular bold, used; orthogonal never | `0e70ee69` | med |
| 17 | "the shortcut is never longer" (M 0.2.11, M 0.3.10, Deep 3, Deep 7) | **triangle inequality** | Unnamed on purpose (contradiction 3) | Deep 7 `dd771c2a` or M 0.3.10 | med |
| 18 | "raw" / "normalized inner product", "line up" (M0 `863d08da`) | cosine of the angle; cosine similarity | "cosine similarity" bold as the ML class's word | Leave until trig; maybe a hover hint | low |
| 19 | "sideways" vs "top to bottom" (M0 `order-matters`) | **row vector** / **column vector** | Never | Same cell; needed before matrices | med |
| 20 | "clues" (M1 Deep 0); "finds the weights that reach the target" (M4 `af8366a0`) | **system of linear equations**; **unknowns**; solution | "system of linear inequalities" in M0 Deep 9 only | M1 Deep 0; reuse M4 `af8366a0` | high |
| 21 | "moves side by side", "table of numbers", "2D array" (M1 `d2b11e2f`, M4 `fc6746b4`) | **matrix** | Only "2D array" and "This leads to: matrices" | M4 `fc6746b4`, after contradiction 2 | high |
| 22 | "whole plane", "flat paper", "flat sheet", "all of space" | **plane**; $\mathbb{R}^2$, $\mathbb{R}^3$ | "plane" used, never defined | M2 `fd5ecbb4`; then "plane" in M3/M4 | med |
| 23 | a line / flat sheet through home with a basis (M4 `376aede8`, Deep 3) | **subspace** | Never | M4 `f461c843` or Deep 3 | med |
| 24 | "kit of moves" (M4, 14 times) | **set of vectors**; basis | Basis bold; "kit" continues after | M4 `f461c843`; say "basis" where it is one | med |
| 25 | "address" (M4 `fc6746b4`, 21 times) | **coordinates** with respect to a basis | Never; M0 bolds "x-coordinate" | M4 `fc6746b4` / `f461c843` | high |
| 26 | "Normal graph paper is built from [1, 0] and [0, 1]" (M4 `1fada9cf`); code `e1`, `e2` (`93afd649`) | **standard basis** $\mathbf{e}_1, \mathbf{e}_2$ | Never in prose; `93afd649` labels "(1,0)", "(0,1)" (breaks square brackets) | M4 `1fada9cf`; fix the labels | high |
| 27 | "slanted graph paper" (M4 4.2, Deep 4) | **coordinate grid** of a basis | Never | M4 `1fada9cf` | low |
| 28 | "When there is no address", "NumPy gave up" (M4 `e735cf3d`, `2c1a1117`) | **singular** matrix | Never (NumPy's error says it) | Once "matrix" is named | low |
| 29 | "inner-product shortcut" (M4 Deep 0) | **orthogonal basis** | Only "This leads to" | Same cell | low |
| 30 | "address translator" (M4 Deep 1) | change of basis | Named in "This leads to" | Fine | low |
| 31 | "Weights that add up to 1", "Fenced-in weights" (M1 Deep 2, M2 Deep 0) | affine / convex combination | Never | Deep End, optional | low |
| 32 | $\mathbf{p} + t\mathbf{v}$ (M0 `17ed63a9`) | parametric line | Unnamed | M1 Deep 2, optional | low |
| 33 | "Whole minutes only", "number-line cousin" (M2 Deep 1, 4) | lattice; gcd | Never | Deep End, low | low |

## Several names for one idea

vector / move / mode / arrow; origin / home / [0, 0] / start / $\mathbf{0}$;
norm / length / size / Magnitude; redundant / wasted / useless / nothing new;
kit / set of moves / list of moves; whole plane / flat paper / flat sheet;
slot / entry / element / component / coordinate (deliberate, AGENTS.md).

Defined, then dropped for the kid word: vector (M1–M4), norm (after Part
0.3), basis (kit in M4), linear combination (trip in M3).

## Where "identity" fits now

- Additive identity: M0 `routes-intro` already has $\mathbf{0} + \mathbf{v} = \mathbf{v}$; Part 0.2 now says $\mathbf{a} + \mathbf{0} = \mathbf{a}$.
- Scalar 1: the Stand up dance move, "1 times it (no change)", $1\mathbf{v} = \mathbf{v}$.
- Identity rule: $\lambda x.\, x$ in Module 1, Part 1.1.
- Standard basis and identity matrix: M4 Part 4.2 (`1fada9cf`, `93afd649`); the identity matrix itself with the matrix module (scratch (159)).

## Recommended order

1. Decisions: matrix rows or columns; dimension; triangle inequality.
2. Origin (M0), then coordinates and the standard basis (M4).
3. Trivial / nontrivial combinations; "redundant" as "in the span of the others" (M3).
4. Scalar multiple / parallel (M0 Part 0.2, reused M2, M3).
5. System of linear equations (M1 Deep 0), matrix (M4, after the decision).
6. Medium items; identity hooks; low items as time allows.

Each new term gets a row in AGENTS.md's Words table in the same commit.
