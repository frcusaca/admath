<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Worksheets: a workbench next to each module (design, 2026-12-05)

> **Renamed 2026-12-07: the admath problem bank.** The user, after a first skim of part 0: "let's call
> this admath problem bank (as opposed to our external research produced linear algebra problem bank)".
> The notebooks are now `notebooks/part_N_problem_bank.ipynb` and `part_N_problem_bank_teacher_key.ipynb`,
> the check `check-problem-bank` (`tools/check_problem_bank.py`). The word **worksheets** is now reserved
> for the generated incremental homework (for section a.b.c: a review of earlier sections plus new problems
> for a.b.c), which will draw its problems from the bank and is being designed with the user; the Review
> sections and their R ids below belong to it, not to the bank. Read "worksheet" below as "problem bank"
> wherever it means these notebooks.
>
> **Ids by deepest section (2026-12-07).** The bank's sections are now the book's deepest sections: each
> Part's opening (sub-section 0) and its `###` headings (1, 2, ...), headed `### a.b.c: Title`. Problems are
> `#### P a.b.c.n`, n counting from 0 within the section, so 5.1's `W m.p.n` is gone. Every problem stands on its
> own, and the key's Notes say "Also uses: 0.2.0, 0.3.0." for the earlier sections a problem needs (AGENTS.md,
> Style, "The admath problem bank").

Thread: **LA course** (scratch (191)). Worked out with the user on 2026-12-05; written by the
main session (Claude Opus 5.5). Internal, like everything in `docs/`.

## 0. Intent

The module notebooks are **the book**: the place where kids are taught and learn. The user wants a
second kind of notebook next to each one, **the worksheets**: a place where kids work and explore
(user: "this is where we separate a 'teaching/learning' environment of the book from a
'working/exploring' environment of a worksheet"). Originally "a week worth of exercises" per
module, some done on paper with the result typed in, some a little code.

So a worksheet notebook teaches nothing new. It points back to the book and gives practice:
many problems, all new, in small steps, with a few harder ones marked, and from Module 1 on a
review of everything before it, so skills come back again and again.

## 1. Goals, non-goals, anti-goals

Goals:

0. One worksheet notebook per module, `notebooks/part_N_worksheets.ipynb`, N = 0 to 5 (the user's
   name; "part N" here means Module N).
1. Inside, a **Current** section that mirrors the book: one section for each Part of Module N and
   one for each sub-section inside a Part (user: "a section for each sub- or sub-sub-section").
2. From `part_1_worksheets` on, a **Review** section before Current, on all earlier modules, so the
   notebooks grow larger module by module (user: "the homeworks grow larger, each, starting from
   part 1, has a 'review' section separate 'current' section").
3. Problem kinds: on paper with the result typed in; a little code; open "explore" problems.
4. Rough difficulty marks: `*` challenging, `**` very challenging, and so on (user: "nothing strict,
   just approximately corresponding to amount of recall+work needed").
5. **Every problem is different** (user): no problem repeats one in the book (same numbers or the
   same situation), in another worksheet, or in the same worksheet.
6. Answers in a key the kids don't see, one per module, checked by Python.

Non-goals (for now):

- Changing the book. No lesson wording, coin or Check yourself cell changes (rule 1).
- Telling the kid on the spot whether an answer is right. Worksheets are problem sets; a teacher or
  parent checks them with the key. A self-check can come later.
- Generated fresh sets (scratch (185)). A worksheet may later get one "more like these" cell, but
  nothing is built for it now.
- Mapping stars onto the four grades (prodigy … math major); stars stay informal.

Anti-goals (a failure even if it works):

- A worksheet that re-teaches: long prose, new ideas, new names. If a problem needs an idea the book
  has not given by that section, it does not belong there.
- A problem that needs a skill not taught yet, or messy numbers where the point is the idea (the
  inner-product practice's lesson, scratch (182): friendly numbers, a long gentle staircase).
- Answers that leak: in the worksheet, on the student site or in the Colab zip.
- Copying wording from The CAheius Matrix Problems, or using its chapters beyond 1 to 3.

## 2. Constraints

- AGENTS.md applies in full: Style (rows, square brackets, no product signs, official names then
  plain use, counting from 0 for ids and lists, from 1 for entries), Doing (labeled prints, the
  blank `___`, `# Fill in every ___ before you run this cell.`), Prose, Color, rule 3 (no outputs
  committed), rule 4 (vecdraw untouched unless needed), rule 7 (worksheets and keys are lessons:
  CC BY-NC-SA 4.0), rule 8 (small commits, `make check`).
- The CAheius Matrix Problems (user's private CAeHius repository, `math/the_caheius_matrix_problems/`;
  catalog `docs/research/2026-11-28-the-caheius-matrix-problems.md`): **chapters 1 to 3 only**, ideas
  only, restated at a 5th grader's size, every answer checked independently, each borrowed idea
  credited in the key with its book number (for example 1.1.1.31). Never write the local path of
  that repository into this one.
- **Profit:** every problem idea taken from the collection moves property-licensed value into the
  openly licensed course. Count them in each worksheet's key ("ideas from the collection: N") and
  report the count with each module's work.

## 3. Approaches considered

- **A. Hand-written worksheets, one key notebook per module, a new check (chosen by the user).**
  Problems written by hand, so variety and explore problems read like a person wrote them; the key
  recomputes every answer.
- B. Worksheets generated from a problem bank (data plus a writer tool, like `sync-setup`). The key
  can never drift and fresh numbers are cheap, but every problem must fit a template (explore
  problems fit badly) and the tool comes before any kid sees a worksheet. Can grow inside A later.
- C. Answers in the existing teacher guides. No new files, but Module 0's guide would roughly double.

## 4. Decided with the user

- Approach A; file name `part_N_worksheets.ipynb`; the word "worksheets".
- Sections mirror the book's Parts and their sub-sections; Review from part 1 on.
- Stars as above, informal.
- Problems: the course's own style, all new; **ideas from The CAheius Matrix Problems (chapters 1 to
  3) where they fit**. The user expects them to fit mostly the advanced end in the early modules
  ("for first few parts, they are only relevant for very advanced sections"): starred problems, not
  the everyday ones.
- Answers in a key, not checked on the spot.

## 5. The design (main session's proposals; the user may correct)

### 5.0 Files

| File | What | Where it goes |
| --- | --- | --- |
| `notebooks/part_N_worksheets.ipynb` | the worksheets for Module N | student site, Colab zip, linked from `index.qmd` next to Module N |
| `notebooks/part_N_worksheets_teacher_key.ipynb` | its answer key | teacher site only |

The key's name contains `teacher`, so the student site's `!notebooks/*teacher*.ipynb` exclusion and
`nbutil.is_teacher` keep it away from kids without a new rule. Neither name matches
`[0-9]*_*.ipynb`, so the lesson tools (navigation strip, `check-coins`, `check-your-turn`) do not
pick them up by accident; every tool that should see them is told explicitly (5.4).

### 5.1 Inside a worksheet notebook

```
# Worksheets for Module 1: Rover moves                 <- title cell, copyright line
(setup cell, written by sync-setup, as in the book)
How to use these worksheets                            <- 3 to 5 sentences, once
## Review                                              <- from part 1 on
   R 1.0, R 1.1, ...                                   <- shuffled across earlier modules
## Part 1.0: Two known moves                           <- Current: same heading as the book
   W 1.0.0, W 1.0.1, ...
### Backwards: which minutes make this spot?           <- same heading as the book's sub-section
   W 1.0.4, ...                                        <- numbering continues within the Part
## Part 1.1: Rules with names
...
```

- **Mirroring.** Every `## Part m.p` of the book, and every `###` heading inside it (Beyond the coins
  included; "Mastery Coins", "About this notebook" excluded), gets a section with the same title.
  Book sections outside the Parts (Warm-up, The names for this, Check yourself, Cheat sheet,
  Proficiency check, the Deep End) get none; their skills are practiced in the Part that taught them.
  Each section opens with one line pointing back: "Book: Part 1.0, Backwards."
- **Problem ids.** `#### W m.p.n` for Current (module, Part, n counting from 0 through the whole
  Part, sub-sections included); `#### R N.n` for worksheet N's Review problems. Stars follow the id:
  `#### W 0.4.7 \*` (escaped so Markdown shows a star). One problem per heading, the heading in its
  own markdown cell with the problem.
- **Problem kinds**, each marked at the start of the problem text:
  - **(on paper)**, then a typed answer: followed by a code cell `# Fill in every ___ before you run
    this cell.` with labeled prints of blanks (`print("W 0.3.2, the length:", ___)`), as the coin
    templates do, but **never printing Python's own answer next to it** (that would give it away).
  - **(code)**: a skeleton with `___` or `# change me`, short; the kid's code computes the answer.
  - **Explore.**: an open problem ("try three vectors of your own; what do you notice?") with an
    empty code cell; the key says what a kid should notice.
- **Size.** About 2 to 5 problems per section, more where the book builds a core skill (the inner
  product, the matrix product), each a small step from the last; roughly a week of daily 30 to 45
  minute sittings for Current. Review: about 10 problems in part 1, growing by about 4 per module
  (part 5: about 25), more from the last two modules than the older ones, shuffled, with no label
  saying which module a problem is from (the key says).
- **Stars.** Most problems unstarred; `*` for more recall or work (several steps, two ideas at once);
  `**` for the hardest; more stars allowed. In Modules 0 to 2, ideas from the collection mostly land
  in starred problems (4).

### 5.2 The key notebook

- Title, then one section per worksheet section, same headings, a table per section:
  `| Problem | Answer | Notes |`. Notes: for Review problems, the Part it reviews; for borrowed
  ideas, "Idea from The CAheius Matrix Problems 1.1.2.20" (book number only).
- A "Check the key" cell at the end, as in the teacher guides: recomputes every numeric answer with
  `same(got, want)`, fills every typed-answer cell's blanks from an `ANSWERS` table and runs it
  (it must print without error), and ends with `print(f"All {checked} checks passed.")`, which
  `run_notebooks.py` already requires of teacher notebooks.
- At the top: how many problems, how many starred, and "ideas from the collection: N".

### 5.3 The new check, `check-worksheets` (`tools/check_worksheets.py`)

Fails when:

0. a worksheet's Current sections do not match the book's Parts and `###` sub-sections, in order;
1. ids are malformed, out of order, repeated, or not counting from 0 (W per Part, R per worksheet);
2. a problem has no row in its key, or the key has a row for no problem;
3. a typed-answer cell lacks the first line or prints Python's own computation of the answer
   (heuristic: a `print` with no `___` in a problem's answer cell);
4. a part_N (N ≥ 1) has no Review, or part_0 has one.

Tests in `tools/tests/` show each failure fires. Added to `make check` after `check-your-turn`.

### 5.4 Tools that must learn about worksheets

`nbutil.py` (a `worksheet_notebooks()` and `worksheet_keys()`), `check_clean.py` (no outputs),
`sync_setup.py` (setup cell in each worksheet; no `<<`/`>>` strip, or one that links only to its
book: builder's call), `check_latex` (its Makefile file list), `check_active.py` (labeled prints),
`run_notebooks.py` (keys must pass), `stage_site.py` and both Quarto profiles (worksheets on the
student site, keys on the teacher site), `bundle_colab.py` (worksheets in the zip), `index.qmd`
(a worksheets link per module), `tools/live_preview.toml`, `copyright.py` (if it does not already
cover them), `make check-agents` and AGENTS.md (map, Commands, a short "Worksheets" note in Style:
ids, stars, kinds, no answers shown).

### 5.5 Order of work

0. Tooling and an empty skeleton for `part_0` (sections only), with `check-worksheets`; commit.
1. `part_0_worksheets` and its key, written in full. **The user reviews it before anything else is
   written**; what they change becomes the pattern.
2. Parts 1 to 5, one at a time (or in parallel worktrees once the pattern is fixed), each with its
   Review and key, each reviewed.

## 6. Left to the builder

The exact wording of "How to use these worksheets", the problems themselves within the rules above,
which collection ideas fit where (chapters 1 to 3 only), helper names in the key, how `check-worksheets`
parses headings, and the exact Makefile wiring.
