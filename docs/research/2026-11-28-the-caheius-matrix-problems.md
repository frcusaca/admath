<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Catalog: The CAehi.us Matrix Math Problem Bank, formerly The CAheius Matrix Problems (2026-11-28)

A catalog of The CAehi.us Matrix Math Problem Bank (its name since 2026-12-24; called The CAheius Matrix Problems before, and kept so in older text below), the user's large problem collection, with what it
gives the course and how agents may use it. Written by the main session (Claude Opus
5.5) on 2026-11-28, **a draft being worked out with the user** (section 3 and 4 change as
the user answers). Threads: Problem Catalog ((185), (187)) and LA course ((184)).
Internal, like everything in `docs/`: never link it from, copy it into or quote it in
student or teacher material.

Numbering counts from 0, as everywhere in the course.

**Scope: chapters 1 to 3 only** (user, 2026-11-29: "the main problem is the CAheius Matrix Problem
collection still needs human inspection, we haven't read over the thousands of pages yet. But I am pretty
confident the basic Linear Algebra chapters are fine (chapters 1-3). We can talk about those chapters and
avoid mentioning other chapters for now"). Agents use, cite and discuss only chapters 1 to 3, and treat
even those as not yet inspected by a person. The later chapters wait for the user's inspection; don't name
them, cite them or draw problems from them until the user says so.

## Name and version (2026-12-24)

User, 2026-12-24: the early edition and the book "are meant to be same... "The CAheius Matrix Math Problem Bank.""; the spelling: "CAehius"; then: "you can use domain name style, we do owm the domain caehi.us". So the collection is **The CAehi.us Matrix Math Problem Bank**. The bank keys credit it by name and version only, never with a link: "Ideas from The CAehi.us Matrix Math Problem Bank v <version>: ...", and each borrowed idea as "Idea from The CAehi.us Matrix Math Problem Bank 1.1.1.32" (chapter.part.section.item in the full book). The collection itself never enters this repository ("don't include the entire problem bank in this repo").

**The version** is a SHA-256 of the full book's sources, so that the numbers and page references the keys cite "corresponds to the specific version of the document" (user, 2026-12-24). Computed in the book's source folder (`research/book/`, here a copy at `/yolo/book/`), over every `.tex` and `.tsv` file, sorted by path in byte order, concatenated:

```sh
find . \( -name '*.tex' -o -name '*.tsv' \) | LC_ALL=C sort | xargs cat | sha256sum
```

The copy the banks used (2026-12-15, 246 `.tex` and 2 `.tsv` files) gives `11ed8551a89566a7a73e1b43a372ffb5527fb67cdab69074ab183d8a142945a7`. A new edition gets a new version; then the keys' numbers must be checked against it before the version in the keys changes.

## 0. Source

The CAheius Matrix Problems live in the user's private CAeHius repository, folder `math/the_caheius_matrix_problems/` (moved out of this repository's `inputs/2026/11/28/` on 2026-11-28, where they had got their notices; kept out of this public repository). About 29 MB, under the CAehi.us Property License 1.0. Paths below are relative to that folder.
Thousands of pages of exercises with solutions, the output of a multi-round research project run with AI research agents (about twenty
section researchers, then auditors and an organizer), briefed by the user as "a teacher who is
collecting interesting, challenging problems to structure lessons for a first-year university
linear algebra course, with stretch material that goes beyond it".

| Path | What it is |
| --- | --- |
| `linear_algebra_problems_by_chapter.pdf` | Volume 1, the problems, by chapter (rendered `research/book/problems.tex`) |
| `linear_algebra_companion_by_chapter.pdf` | Volume 2, the companion: hints, answers, full solutions, discussion, a source line, "Also in" labels, the former number |
| `linear_algebra_problems.tex` | An early, short edition with one-line hints and a study order close to MIT 18.06, numbered section.item; no bank problem cites its numbers. Its SHA-256, for the record (user, 2026-12-24: "record the tex file's sha256 hash as a version for the document"): `b896cd056a10c818df7f502f0d98160911a6e80241a19ee6bbbcbfe64255e9bc` (49841 bytes, the copy of 2026-12-15) |
| `research/book/` | The LaTeX sources of both volumes: `preamble.tex`, `problems.tex`, `companion.tex`, `front_study_order.tex`, one folder per chapter (`chNN_*/`: `chapter.tex`, `partN.tex`, `sC_P_S_*_problems.tex` / `_solutions.tex`), back matter (concordance, index, references), `CONCORDANCE.tsv` (old number to new) |
| `research/out/` | The working fragments, one research slug each (`sNN_<area>_problems.tex`, `_solutions.tex`, `_coverage.md`, `_named.tsv`, `_home.tsv`), before they were organized into chapters |
| `research/TAXONOMY.tsv` | The hierarchy: chapters, parts, their sections, each with a one-sentence descriptor of what kind of question belongs there |
| `research/CATALOG.md` | Every problem: label, title, difficulty, stage, in an older working numbering (`research/book/CONCORDANCE.tsv` maps it to the book's) |
| `research/NAMED_INDEX.tsv` | Named results, matrices, algorithms and theorems, each pointing to problems |
| `research/SOURCES*.tsv`, `FETCH_LOG.tsv`, `SEARCH_LOG.tsv` | Where each problem comes from (textbooks, courses, papers, "our own construction") and the research trail |
| `research/BRIEF*.md`, `AUDIT.md`, `INSPIRATION.md`, `ORGANIZE*.md`, `GAPS.md`, `PENDING_AUDITS.md`, `notes_for_agents.md` | The briefs given to the research, audit, sourcing and organizing agents, their reports, the gaps left, and audits that were **never launched** |
| `research/*.py`, `check.sh` | The scripts that assembled and checked the volumes (they assume `/home/claude/research`) |

## 1. What is in it

- **Chapters 1 to 3, the basic linear algebra** (the book's own counts of problems homed in each section;
  the stage is the earliest point of a standard course, close to MIT 18.06, at which a problem can be assigned:
  1 elimination, inverses, LU; 2 spaces, independence, basis; 3 the four subspaces, rank; 4 maps, change of
  basis; 5 orthogonality, least squares, QR; 6 determinants; 7 eigenvalues; 8 symmetric and positive definite;
  9 SVD and norms):
  1. **Foundations: systems, spaces and maps**, 237 problems.
     - Part 1.1, systems and spaces: 1.1.1 linear systems, elimination and matrix algebra (36, stages 1 to 3);
       1.1.2 vector spaces, independence, span, basis and dimension (35, stages 2 to 7); 1.1.3 the four
       subspaces and rank (22, stages 3 to 6); 1.1.4 linear transformations and change of basis (33, stages 4 to 6).
     - Part 1.2: 1.2.1 determinants (32); 1.2.2 eigenvalues and eigenvectors (28).
     - Part 1.3: 1.3.1 inner products, orthogonality and projections (30, stages 3 to 6); 1.3.2 least squares (21).
  2. **Matrix factorizations**, 133 problems: 2.1.1 LU, LDL$^{\mathsf T}$ and Cholesky (13); 2.1.2 Gram-Schmidt and
     QR (14); 2.2.1 diagonalization and canonical forms (19); 2.2.2 the spectral theorem and positive definite
     matrices (36); 2.2.3 the SVD, polar decomposition, pseudoinverse (41); 2.3.1 rank and structured
     factorizations (10).
  3. **Special and structured matrices**, 68 problems: 3.1.1 structured matrix families from real systems (38,
     stages 1 to 8; Markov "migration" matrices, magic squares and others); 3.2.1 nonnegative matrices and
     Perron-Frobenius (19); 3.2.2 sign patterns (11).
- **Two tags on every problem**: the stage above, and a **difficulty** (routine, moderate, challenging,
  enrichment).
- **Multi-label.** Each problem has one home section; many also carry secondary labels ("Also in"), and some
  ideas appear on purpose more than once, as a theorem in one place and as a model of a real system in another.
  Within the scope, follow "Also in" labels only to sections of chapters 1 to 3.
- **The brief's two aims for every exercise** (the user's words, `research/BRIEF.md`): build **modeling
  intuition** (why this matrix or structure shows up in a real system) and **dexterity** with matrices,
  vectors and spaces. Matrix inequalities were asked for on purpose, as "extremely important".
- **Conventions.** Standard university notation: columns, $A\mathbf{x} = \mathbf{b}$, $A^{\mathsf T}$ for
  the transpose, $(b_1, b_2, b_3)$ for vectors. Our course writes rows, $\mathbf{w}A = \mathbf{b}$, and square
  brackets (AGENTS.md rule 2, Style); nothing can be used as written.
- **Known quality limits.** Written by AI agents; `PENDING_AUDITS.md` lists audits never launched (several
  areas note many problems "no source"); `GAPS.md` lists topics found nowhere. Treat every solution as
  unverified until a person or a check confirms it. The LaTeX build is being checked (scratch (189)).

## 2. Rights

- The collection, its organization, its solutions and discussion: the user's. The user (2026-11-28): "I want
  to retain all rights for commercial and educational use. But scientists may use it to do research and cite
  it properly." And: "That input was produced using a lot of token credits. I'd like to reserve commercial
  rights, also limit use by educational institutions except for research." So: all rights reserved, with one
  grant, non-commercial scientific research with citation. License text: drafted, to be agreed (scratch (189)).
- Problems quoted or adapted from other sources (textbook exercises, other collections) remain
  their authors'. Each is credited in its `\source{}` line. The course takes **ideas** from them (rule 10),
  never their wording, and credits the source in the teacher guide.

## 3. What it gives the course (draft, to agree with the user)

The user (2026-11-28): the broad spectrum of fields "can aid in planning out course work to maximize learning
and retention of useful matrix algebra skills", and "we want to be able to talk about future problems, give
hints at, for example Markov chains... the availability of compute really makes a lot of subjects very
accessible even for little kids. They don't have to learn to draw a circle inscribed in a square, and then
throw darts... they can just write the program for it. So it definitely is a goal of our project to
accelerate learning of matrix math, with full knowledge of where and how we use them (and how to operate them
on computer) everywhere; the organization of knowledge, motivating examples, connections, illustrations,
etc. becomes more accelerated and more cohesive." And: "probably don't rush into shallow integration. We can
add problems to our problems gradually as we figure out what works and what doesn't."

0. **A map of where matrix math is used.** Chapters 1 to 3 and their secondary labels show which ideas carry the
   most of the field (elimination, the four subspaces, orthogonality and projection, eigenvalues, positive
   definiteness, inequalities, factorizations). The course orders and spaces its skills by that weight: what
   most of mathematics and its uses stand on comes first and comes back most (FOE's spaced repetition).
1. **Where each skill leads.** Every module can say, with a picture or a short program, where its skill is
   used: a Markov chain is a row vector times a matrix, again and again (Module 5's product); PageRank, a game's
   rotating sprite, a recipe's cost, a circuit. These are the Deep End's "*This leads to:*" lines and the
   teacher guide's "where this goes" notes, made concrete. Not lessons yet: pointers, previews and hints.
2. **Compute first, where compute makes a subject reachable.** A kid who can multiply matrices in NumPy can
   run a Markov chain for 1,000 steps, estimate $\pi$ with random darts, or watch a power iteration find the
   direction that "stays on its line", long before the theory. Within the scope, chapters 1 to 3 hold such
   models (traffic, tomography in miniature, Markov migration matrices, magic squares); the other experiments
   are our own ideas until the later chapters are inspected.
3. **Skeletons for our own problems.** For each section of a module, the collection's problems at the matching
   stage name the ideas worth practicing. We write **our own** problems, at a 5th grader's size, with friendly
   numbers and rows, and a generator for fresh sets ((185)); the collection's version is a reference, credited.
4. **A ladder for the four grades.** Its difficulty and stage tags give a rough ladder for prodigy, genius, math
   user, math major (to agree, (185)).
5. **Connections.** The secondary labels and "Also in" lists show the same idea in different guises (a theorem,
   a model, an algorithm); the course can show one idea in two guises on purpose, as the collection does.

## 4. Instructions for agents that use it (draft)

0. Read sections 0 to 3 of this file first (above all the scope: chapters 1 to 3 only), and the module or catalog item you are working for.
1. Find candidates through the structure, not by reading everything: `TAXONOMY.tsv` for the section,
   the chapter files (`research/book/ch01_*` to `ch03_*`) for its problems with their stage and difficulty, `NAMED_INDEX.tsv` for a
   named result, the companion for the solution.
2. Never copy a problem's wording into course material. Restate the idea in the course's style (AGENTS.md:
   rows, square brackets, no product signs, official names, then plain use), at the course's size; record the
   collection's number (for example 1.1.1.3) and its source line in the teacher guide or the catalog entry.
3. Check every answer you use yourself (Python, a teacher guide's Check the key); the collection's solutions are
   unverified.
4. Integrate gradually (user, 2026-11-28): propose a few problems, try them, keep what works. No bulk imports.
5. Leave the collection unchanged. Never copy it, or large parts of it, into this public repository.
