<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->
# Assumed knowledge: the math the course does not teach

**Status: alpha quality** (user, 2026-12-14). A first full draft, written with
agents and checked by script for order and uniqueness, not yet read line by line:
expect wrong placements, gaps and repeats. **License: the CAehi.us Property License
1.0** (all rights reserved, except non-commercial research with citation; see
`LICENSES/LicenseRef-CAehi-Property-1.0.md`), the course's most restrictive, for this
whole folder (user, 2026-12-14: "Please slap on our most restrictive license on this,
call it "alpha quality"").

This folder holds: this file (what the list is and how to use it), `skills.md` (the
list, one skill per line with its code) and `research.md` (how it was built, the
sources, and what to review).

The course teaches linear algebra. The math underneath it, and the math a problem may
carry inside it, is assumed and listed in `skills.md`, one skill per line, each with a number.

The user's words (2026-12-14), in order: "assume the kid knows how to do fraction
multiplication to fractions and variables, exponentiation and related arithematic
rules, assume they can deal with square roots/cuberoots of numbers and work with
polynomials combining like terms, distributing, factoring. Again, we can pile on these
eleemnts up to advanced highschool algebra as we progress later into each problem
bank."; "if it makes you more comfortable we can actually make a list of assumed
knowledge", "rougly in common-core order"; "give a code to harder problems, (this one
needs level 4123 to be just linear algebra exercise)"; "include common things like
number theory, combinatorics, (math context style all-of-math type things) mixed into
common-core sequencing the numbering just has to roughly correspond"; "problems are
linearized roughly in order of introduction, mix competition style math like advancing
elements of combinatorics, probability, into common core subjects. We can probably even
do AMC8 is everything below 1000, AMC10 is everything below 1200,... You can
individually list the mathematical skills, even give examples, but typically I would
expect for advanced linear algebra question banks, that the knowledge is assumed
student is aware of evertyhing <= numerial_level"; "problem normally cites evernting <=
a number"; "please demarcate Common core levels corresponding to numerical numbers, so
we can understand them more easily"; "that scale, you're not stuck at the number range
it sits at right now. at this point you still have to list each skills, (representing
parts of whole, calculate whole from part...) right? actually list math skills. I think
it might be more than a few thousand line items."; "College level, there's usually
pretty standard set of analysis, number theory, logic, proof, courses leading to
algbraic analysis, more advanced geometry, differential equastions,e tc. etc."; "number
scale can grow"; "I would recommend aiming to get to 1,000,000 for completion of 4th
year college majoring in mathematics."; "There canbe normaltive levels, like say,
"K20843" is meant to be equal to common core, such and such, as well as for the math
contests, and college years. so that number would just mean that specific idea "of
knowing everything up to and including commoncore 10", and our best guess is below or
at least around that number."; "we can also put our skills from our course into this
list please, Linear algebra usually 1st or 2nd year college math course, with much of
first 4 chapters already taught in algebra 2 in highschool.... we can list our
part/section number in the math skill list for reference."; and "it's okay for part 5
to require K12303 but matrix multiplication is listed at K21232, because at the
problem, you've read the chapter(k21232), the other number just says what else you
need to all know."

## Codes

Every skill has one code, `K` and a number, such as `K 03215`; the numbers rise down
the whole file, so a bigger code is a skill that is usually met later or is harder.
Skills are ordered roughly as they are introduced: the Common Core State Standards for
Mathematics (grade, then domain, such as 5.NF for grade 5, Number and Operations,
Fractions), with contest skills (number theory, counting, probability, geometry,
puzzles and proof habits, marked "(contest)") mixed in by difficulty, then the usual
college mathematics major, year by year, up to `K 1000000`. The gaps between codes
leave room: a new skill takes a free number between its neighbors, and codes are never
renumbered once a key cites one.

**Citing a code.** A problem names one number in the Notes of its key row, next to
"Also uses:": **"Assumes: K ≤ 11800."** It means the kid knows every skill numbered up
to and including that code; with it, the problem is just a linear algebra exercise.
It is our best guess, and the problem should need about that much, not more. Cite the
highest skill the problem leans on; a problem that needs nothing past early arithmetic
may leave it out. `check-problem-bank` checks that the number is a code in `skills.md`.

**What it does not count.** The course's own book is not part of the citation: at a
problem, the kid has read the book up to the problem's section, and "Also uses:" names
the earlier sections it leans on. So a Part 5 problem may cite `K ≤ 12303` although the
matrix product it practices sits far higher in this list. The course's own skills are
listed here anyway, where the usual curriculum puts them, tagged with the course's
section, such as "(course 0.2.1)", for reference: linear algebra is usually a first- or
second-year college course, with much of its first chapters already in Algebra II.

**Milestones.** Some codes name a level instead of one skill, so a key can cite a
level: `K 11999` means "everything through Common Core grade 10, and AMC 10".

| Milestone | Everything up to and including |
| --- | --- |
| K 00499 | Common Core grade 2 |
| K 00999 | Common Core grade 3 |
| K 01999 | Common Core grade 4 |
| K 03499 | Common Core grade 5 |
| K 04699 | Common Core grade 6 |
| K 06399 | Common Core grade 7 |
| K 09999 | Common Core grade 8, and AMC 8 |
| K 10999 | Common Core grade 9 (Algebra I) |
| K 11999 | Common Core grade 10 (Geometry), and AMC 10 |
| K 12999 | Common Core grade 11 (Algebra II) |
| K 13999 | Common Core grade 12 (Precalculus), and AMC 12 |
| K 15999 | AIME |
| K 199999 | the first year of a college mathematics major |
| K 449999 | the second year |
| K 749999 | the third year |
| K 1000000 | a complete college mathematics major |

**How to use the levels.** A bank's first sections lean on what is below 10000 (up to
AMC 8). The 10000s are piled on as a bank goes on, more in each module's later
sections. The 12000s and up come in later modules, in starred problems, in "Beyond the
coins" and in the Deep End; a problem may carry a higher idea inside it, such as
modular arithmetic (`docs/COURSE_DESIGN.md`, "Precision grows on purpose"). The grade
only places a skill: our kids are advanced elementary school math learners, and the user decides what they
know. When a lesson or a problem needs something that is not here, add it (after
asking the user) or teach it in the book.
