<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->
# Assumed knowledge: how the list was made

**Alpha quality.** This file records how `skills.md` was built on 2026-12-14, what it
rests on, and what a careful review should look at first.

## Sources

- **Common Core State Standards for Mathematics** (kindergarten to grade 8, and the
  high-school conceptual categories: Number and Quantity, Algebra, Functions,
  Geometry, Statistics and Probability). Standard codes in parentheses, such as
  (5.NF.B.4) or (HSA-APR.A.1), name the standard a skill comes from. They were written
  from general knowledge of the standards, not copied from the standards' text, and
  are not yet checked one by one.
- **Math contests**: the topics usually expected for AMC 8, AMC 10, AMC 12 and AIME,
  marked "(contest)". The contests publish no official syllabus; the placement is
  the usual one in contest preparation, by difficulty.
- **The usual undergraduate mathematics major**, course by course and year by year,
  as most programs order it; programs differ (Galois theory, for one, is often a
  third-year course).
- **The course itself**: Modules 0 to 5 in `notebooks/`, each skill tagged with its
  section, "(course 0.2.0)", in the section ids of the problem bank (AGENTS.md).

No text was copied from any source; every skill is written in the course's own words,
with its own examples.

## Method

1. The user set the scale step by step (their words are in `README.md`): one linear
   list, contest math mixed into Common Core order, AMC 8 below 10000 and AMC 10 below
   12000, a college mathematics major up to 1000000, milestone codes for grades,
   contests and college years, and the course's own skills listed where the usual
   curriculum puts them.
2. Seven agents (Claude Sonnet 5.5) each wrote one band: kindergarten to grade 4;
   grades 5 and 6; grades 7 and 8 with the rest of AMC 8; Algebra I and Geometry;
   Algebra II and Precalculus; AIME; the college major.
3. The main session (Claude Opus 5.5) merged them, dropped the AIME band's short
   college edge in favor of the full college band, added the milestones, and checked
   by script that the codes rise strictly and are unique (4882 entries).
4. One more agent added the course's own skills (112, tagged with their sections) and
   66 skills of a first linear algebra course that the course does not teach yet,
   tagged "(linear algebra, not in the course yet)", on free codes between
   neighbors (5060 entries).

## Known gaps and what to review first

- **Spacing is uneven.** Kindergarten to grade 2 step by 5; grades 3 and 4 by 3;
  Algebra I and Geometry by 2, so only one free code sits between some neighbors
  there; college courses by 50 or more. A crowded stretch may need a skill placed
  next to, not between, its neighbors.
- **Some contest topics sit later than their difficulty** in Algebra I and Geometry:
  counting from permutations on, binomial coefficients and probability are under
  Geometry, so "K ≤ 10999" does not include combinations.
- **Repeats across bands** were avoided by instruction, not checked line by line;
  two-step equations and some probability appear near both sides of the grade 6/7
  boundary.
- **Standard codes** are from memory and not verified against the official text.
- **Example answers** were worked by hand by the agents and spot-checked only.
- **The course's own skills** in Module 5's gallery are silent exercises; their
  entries say so. Span, independence and dimension carry "(course 2, The name for
  this)"-style tags, since they are named outside a Part.
- **Codes are not frozen yet.** Until a bank key cites a code, the list may still be
  renumbered as a whole; after that, codes never change (`README.md`).
