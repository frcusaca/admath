<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Current (next id 232)

<!--
How this file works (restructured 2026-11-27 at the user's request: "a '# current' section and a '# logs' section ... append #current prepend #log"):
- Two parts. "# Current" holds only what is live now. "# Log" holds all history.
- Ids are plain numbers, handed out in order and never reused; the number in "# Current (next id N)" is the next one. Steps of a big item take a dotted id, such as (187.0).
- Current is appended to: a new item gets one line at the end of its thread in "## Open items, by thread", and its full text at the end of its thread in "## Open items, details". A new decision gets the next decision number at the end of "## Decisions waiting for the user".
- The Log is prepended to: each new entry goes at its top, newest first, as "## <what>", then "*YYYY-MM-DD HH:MM* added | changed | decided | planned | done", then a short paragraph.
- When an item is done, its full text moves, checked off, to the Log's "## Done items" (under the same aspect), with a "Done YYYY-MM-DD" line naming the commits; its line leaves Current, and a Log entry says so. A done child of an open parent moves too, and the parent names it.
- Current keeps one line per open item: its id, a short title, its status, what it waits on. The details are for agents; they keep the user's words verbatim, with dated "Status" lines (the newest last) and a "Done when".
- A settled decision leaves "## Decisions waiting for the user" and is recorded in a Log entry (decision numbers are never reused either). A finished work package leaves "## Work packages" for the Log's "## Superseded plans".
- Done items keep the words of their day ("mode", "drive mode", "Notebook N", coin and Deep numbers from before (142)); today the lessons say known move, supply move, exploration move, tool kit, move kit, range (Words table in `docs/conventions.md`, moved there from AGENTS.md on 2026-12-08).
- Duplicates keep both ids; the later one is checked off as "Merged into (N)".
-->

## Main threads

Three named threads (user, 2026-11-27: "named main threads which are to continue developing the LA course, ingest problem catalog to create a classical LA style problem catalogs, and finally the large project to create a growing project for FOE"); AGENTS.md, "Main threads", describes them. Every item and package belongs to one:

- **LA course**: the modules, their words and active bits, teacher guides, Colab, tooling and translations. Work packages 1 to 9, 11 to 15, 17 and 21; most items below.
- **Problem Catalog**: (185) fresh sets and problem generators, (187) the exercise catalog, with (187.9) the user's catalog research first. Work packages 18 and 19; research in `docs/research/`.
- **FOE**: (188) the Fountain of Exercises. Work package 20, after the catalog's records exist.

## Decisions waiting for the user

Each is one question; the ids say where the details are. Numbers are kept from the plan of 2026-11-24, so items that say "decision N" still point here; settled ones (0, 1, 8, 9 in part, 12, 25 in part) are in the Log.

- **Decision 2** ((162)): Is "dimension" bridged as "Module 0's number of slots is the dimension of the space the vectors live in; Module 4 extends it to lines and sheets inside that space"?
- **Decision 4** ((173)): After its new Part 4.0, does Module 4 keep the rover with known moves or switch to Module 3's supply robot, and may Part 3.4 end "We will come back to this in Module 4, coming right up." (an exception to AGENTS.md's "No promises")?
- **Decision 5** ((172)): Which Stand up replaces the tilted book in Part 3.6: flashlight on a page, the floor and jump, straws through cardboard, the quick-check race, a Roblox build, or another? (AGENTS.md since 2026-11-27 still allows a Stand up in Module 3's 3D pictures; dropping it for a With a partner or a Check yourself is also possible.)
- **Decision 6** ((179)): Keep Module 3's title "Can the Supply Robot Follow?" and its file name `03_getting_back_home_dependence.ipynb` (renaming breaks Colab links already shared)?
- **Decision 7** ((179)): Use the `supply(c, d)` tool in more cells; bring back the Null Virus; retell Module 3's Deep End with the supply robot?
- **Decision 9, rest** ((176), (173)): "flat sheet, or a plane" is settled. Does Module 4 say "home" or "base" (it says "home" with the rover; goes with decision 4)?
- **Decision 10** ((181)): Should `draw_histogram` stay in vecdraw or move to plot_tool, and should the five random-cosine histograms share one height?
- **Decision 11** ((169)): Which grid searches stay: Module 1 Deep 0 and Deep 3, Module 2 Deep 1 and Deep 4, Module 3 Deep 0 and Deep 5, Module 4's `count_ways`?
- **Decision 14** ((110), (123)): When does `check-active --strict` fail in `make check` for Modules 0 to 2, and are Modules 3 and later checked (say, at 5 paragraphs)?
- **Decision 16** ((154)): Which 3D pictures become turnable (Module 2 Deep 2, Module 4 Deep 3), and how is a Deep End picture's plot_tool module named (`module2/deep2.py`)?
- **Decision 17** ((158)): Does the history of "scalar" go in a Beyond the coins section of Part 0.2 or in a Deep End problem?
- **Decision 18** ((150), (167)): One help appendix per notebook or a shared help notebook, and a vocabulary box before or after each part (made by a tool or by hand)?
- **Decision 20** ((148)): The nine questions of `docs/colab-work-and-save.md`, section 8: `#copy=true` links, lesson wording, a borrowed-copy check, private Colab interfaces, `%save_my_work`, where the code lives, a teacher routine, running the manual test, JupyterLite.
- **Decision 21** ((180)): Make `make preview` an alias of `preview-watch`; post the drafted Quarto request; keep the names `notebook-live-preview` and `plot_tool`; ship plotly.js's license text next to the site pages?
- **Decision 22** ((82) to (98)): The i18n phase-0 decisions in `notebook-i18n/docs/execution-plan.md`, first D-1 (PO or YAML, (85)), D-2 (package name, (83)), D-5 (language tags and folders, (84), (92)), D-7 (scope, (89)) and D-11 (brain-rot terms and glossary, (86), (87)).
- **Decision 23** ((80)): Are parts numbered as vectors, "Part $= [0, 1, 2]$"?
- **Decision 24** ((146)): May (146) be closed (the warm-up is LaTeX; the odd paste is KaTeX's hidden MathML)?
- **Decision 30** ((184)): The new order after Module 5 is linear solve, Gaussian elimination, orthogonality, subspaces (four fundamental subspaces, the left null space), factorization. Where do the special matrices ((159)) and the inverse go in it?
- **Decision 26** ((185)): The package name for problem generators, how a kid gets a fresh set (a number or a button), printable sheets with keys in the teacher site, and how many sets per skill? And how do the grades (their order and meanings are settled) map onto the coins' bronze, silver and gold, "Beyond the coins" and the Deep End?
- **Decision 27** ((187)): The shallow hierarchy (the user will show it), the problem record's file format and folder, and whether the catalog (without solutions) is published.
- **Decision 28** ((188)): The scheduling algorithm (Leitner, SM-2, FSRS), where a kid's record lives (privacy), the package name (`foe`), and what a teacher sees.

## Open items, by thread

One line per open item: id, title, status, what it waits on. Full text under "Open items, details".

### LA course

Module 0:
- (60) The "Shift + Enter" link in "About this notebook". Built; waits on (61).
- (61) Does the `run-a-cell` anchor work in Colab and JupyterLab? To test by hand (package 11).
- (158) Where the word "scalar" comes from, a going-deeper section. Short version in Part 0.2; waits on decision 17.
- (168) An orthogonality sub-part with turnable right angles in 3D. Not built; waits on decision 15.
- (181) The random-cosine histograms' heights; where `draw_histogram` lives. Waits on decision 10.

Modules 1 to 4:
- (169) Fewer exhaustive grid searches. Inventory current; waits on decision 11.
- (172) A better Stand up for Part 3.6 than the tilted book. Waits on decision 5.
- (179) Module 3's title, file name, `supply` tool, Null Virus and Deep End. Waits on decisions 6 and 7.
- (173) Module 4 opens from Module 3. Part 4.0, basis, coordinates and standard basis done (S4, 2026-11-27); waits on decision 4 (rover or supply robot; "coming right up").

Module 5 and after:
- (184) The road after Module 4. Order agreed, Module 5 built; waits on decision 25 (the null space's name); then the "*This leads to:*" pointers.
- (159) Special matrix words (identity, transpose, inverse, ...). For the next module, after Module 5; package 17.

Words:
- (160) Real linear algebra words (parent). (164) and (166) done; open children (161), (162), (163), (165), (167).
- (161) Rows or columns. Decided 2026-12-08: columns; closed 2026-12-09 with (194), all modules converted (Log).
- (162) Bridge the two meanings of "dimension". Waits on decision 2.
- (165) Medium words. Mostly done (S0 to S4); left: subspace and the low items. No decision needed (package 2).
- (167) A vocabulary box for each part. Nothing built; waits on decision 18.

Pictures:
- (151) plotly for pictures you can turn (parent). Open child (154).
- (154) More turnable pictures (Module 2 Deep 2, Module 4 Deep 3, (168)). Waits on decision 16.

Active learning:
- (110) Something to do every few paragraphs (parent). One reading run left (Module 0, `7b29b9ed`); (122) done; waits on (123) and decision 14.
- (123) Modules 3 and later: Module 4's active bits; the threshold. Module 4 has one; waits on decision 14 (package 2 for the bits).
- (145) Check yourself ids everywhere. Modules 2 and 3 done, Module 1 nearly; left: Module 0's typed On paper questions, Module 1's end list, Module 4's end list; decision 13 (warm-ups).

All modules:
- (150) An "Extra help" appendix ("Click here if this was totally confusing"). Nothing built; waits on decision 18 and (61).

Tooling:
- (148) Kids keep their work in Colab. Research done (`docs/colab-work-and-save.md`); waits on decision 20 and the hand test (package 11).
- (180) Open tooling questions (preview alias, Quarto request, names, plotly's license; tqdm and JAX in Colab). Waits on decision 21 and package 11.

Translations (i18n), all following `notebook-i18n/docs/execution-plan.md`, nothing built:
- (82) Other versions as translations (parent): Chinese, brain-rot, Arabic. Waits on decision 22.
- (83) The generic `notebook-i18n` package (phase 1A). Can start once D-2 is decided.
- (84) Course wiring: `make i18n-extract`, `i18n-build`, `check-i18n` (phase 1B). Waits on D-5, D-16.
- (85) PO or YAML (D-1). Decision.
- (86) Each lingo's term rules (D-11). Decision.
- (87) A glossary per lingo, approved by the user (D-11). Decision.
- (88) Delivery: a site per version or links (D-8). Decision.
- (89) Scope: student notebooks only, or teacher guides too (D-7). Decision.
- (90) Translate Module 0 first, then Modules 1 to 4. Waits on the tool and on the English settling.
- (92) Chinese specifics (D-14, D-5). Decision, then a render check.
- (93) Arabic specifics, right to left (D-13). Decision, then a render check.
- (94) A web UI to review new and stale segments (phase 1C). After 1A.
- (95) Survey open-source translation servers (D-10). Research.
- (96) What our UI must show (with D-10).
- (97) PO files open in Weblate, Pontoon, Poedit (feeds D-1).
- (98) Math, code and consistency in translations (phases 2 to 5; D-18, D-19).
- (91) Anchors to the same spot in another version (phase 4).

Problem bank:
- (191) The admath problem bank, a workbench next to each module (`part_N_problem_bank.ipynb`; was "worksheets", renamed 2026-12-07). Tooling and `check-problem-bank` done (191.0); part 0 written (191.1), skimmed by the user ("looks fine"); being bulked up to 1 to 3 dozen problems per deepest section (191.3). Renamed the Admath worksheet problem bank; the Admath worksheet assignments that draw from it are generated for Module 0 (191.4, `make assignments`).
- (192) Freeze worksheet assignments kids already did, so a bank change does not reshuffle them. Later; the user regenerates often for now.

Structure and fixes:
- (175) Teacher guides for Modules 1 to 4. Silent exercises listed; waits on decisions 19 and 29, and on each module's package.
- (80) Number parts as vectors? Waits on decision 23.
- (146) Module 1's warm-up is LaTeX; close? Waits on decision 24.

Column vectors and indexing (2026-12-08):
- (193) Questions from comparing the course's notation with the exams'. Kept privately; waits on the user.
- (196) Exam-style versions of the questions. Specified privately; nothing here.
- (197) Lesson additions for exam topics the course does not teach yet. To list with the user.

Version number (2026-12-08):
- (198) A visible version number. Built: v0.6.N in every site and PDF page's footer, `make version`; left: the notebooks themselves (Colab) show none.

Seven-segment display (2026-12-08):

Part 0.1 wording (2026-12-08):
- (205) Module 0's "Cheat sheet: three ways to say the same thing": define $\hat{\mathbf{a}}$ as $\mathbf{a}$ over its norm in the unit-vector row; the inner product as $a_1 b_1 + \dots + a_k b_k$ on paper and `a[0]*b[0] + ... + a[k-1]*b[k-1]` under `np.dot(a, b)`, no $\sum$ (decided 2026-12-08). Built 2026-12-09; the rendered table still to be looked at.
- (212) The right-hand model's first view: from the (-x, +y, +z) octant toward the origin, facing the palm; the PDF still drawn from the same view. Built 2026-12-13 (fd757e6), with CAD-colored axes (decision 31); waits on the user's look.
- (214) Older open items carried by the migration notes of 2026-12-12, not found elsewhere in this list. To be written up with the user.
- (216) The staircase of number kinds (whole, rational, radical, polynomial) in every bank, per module; Module 5's matrix products. Planned; school algebra assumed (user, 2026-12-14); waits on the user's answers on exact arithmetic in Python and their problem set. Blocked by (231).
- (217) Later: tools for different units and scales (normalizing, log and cube-root transforms, more from statistics and ML). Queued only.
- (218) Bag-of-words coins: three writers of very different lengths, then min-max, z-score, L1 and L2 normalizing (Parts 0.2 and 0.3). Plan proposed 2026-12-14; waits on the user's go. Book coins built 2026-12-28 (M 0.2.12 to 0.2.16, M 0.3.11, 0.3.12, a z-score section, `draw_word_counts`); their bank problems blocked by (231).
- (219) Other math inside linear algebra (mod 10/11 check digits, mod 2 Lights Out and parity, the Hill cipher mod 26) in every bank, citing its code. Queued; with (216). Blocked by (231).
- (221) The phone number in Part 0.0, expanded: segments, a 3-slot vector, area codes west to east with no pattern, single digits with a pattern (middle digit, clicks). Built in the book and guide 2026-12-15 (e3cdbcf); left: bank problems in 0.0.7. Book part built; its bank problems blocked by (231).
- (220) A "Run all" warm-up for the predict magics: a `%%guess_first` cell magic, and an instruction "If you don't see Ready, Run All Cells". Built 2026-12-28: `%%guess_first` on 92 cells, the Run all invitation, check_tool's first run warns; nothing reads a guess cell's names (check-your-turn). Waits on the user's look.
- (231) Integrate the updated CAehi.us Matrix Math Problem Bank when it arrives. Blocks every augmentation and restructuring of problems: (216), (219), the bank parts of (218) and (221), the review of the Module 3 to 5 banks, Module 5's four bank defaults. Waits on the user's new edition.

### Problem Catalog

- (185) Problem generators and fresh exercise sets; the grades prodigy, genius, math user, math major. Brainstorm, grades settled; waits on decision 26.
- (187) The exercise catalog: (187.9) the user's research first, then (187.0) the hierarchy, (187.1) the record, (187.2) skills, (187.3) harvesting, (187.4) the user's collection, (187.5) generator algorithms, (187.6) grading, (187.7) rendering, (187.8) checks. Waits on the research and decision 27.
- (189) The CAheius Matrix Problems: copyright notices, the CAehi.us Property License for all of `inputs/`, the LaTeX build checked. Background agent running.
- (190) Brainstorm: what The CAheius Matrix Problems suggest for each module, built and coming. Ideas only, integrated slowly; waits on the user.

### FOE

- (188) The Fountain of Exercises: (188.0) spaced repetition, (188.1) the learner's record, (188.2) where it runs, (188.3) backing off, (188.4) personalizing, (188.5) measuring. After (187)'s records; waits on decision 28.

## Work packages

The order of the plan of 2026-11-24 (its text is in the Log, "Superseded plans"); packages 0, 10 and 16 and the sweep S0 to S5 are done. Packages that touch different notebooks can run side by side, each in its own worktree.

- **1. Module 3, finishing touches**: (172), (179), (169)'s Module 3 searches. Waits on decisions 5, 6, 7, 11. Inline, or a subagent if the Deep End is retold.
- **2. Module 4, the rest**: (173) after decision 4, (162)'s bridge, (123)'s active bits, (145)'s end list, (165) subspace, (169) `count_ways`, (154) Deep 3. Waits on decisions 2, 4, 9 (rest), 11, 16, and on (194.4) for Module 4's columns. Subagent.
- **3. Module 2, the rest**: (154) Deep 2's picture, (169) Deep 1 and Deep 4. Waits on decisions 11, 16.
- **4. Module 1, the rest**: (145) `533b8ccd` and the end list, (169) Deep 0 and Deep 3. Waits on decisions 11, 13.
- **5. Module 0, the rest**: (110) the run at `7b29b9ed`, (145) the typed On paper questions, (163), (162)'s bridge sentence, (158). Waits on decisions 2, 3, 17 (the first two parts need none).
- **6. Module 0, the orthogonality sub-part**: (168), (181), (154)'s Module 0 picture. Waits on decisions 10, 15, 16; after package 5.
- **7. The switch to strict**: (110), (123). Waits on decision 14 and packages 2 to 5.
- **8. Help appendix and vocabulary boxes**: (150), (167). Waits on decision 18, (61), and packages 2 to 5.
- **9. Teacher guides 01 to 04**: (175). Waits on decisions 19, 29 and each module's package.
- **11. A Colab session, by hand**: (61), (148)'s tests A to D, (180)'s tqdm and JAX. A person with a Google account; not for an agent.
- **12. Keeping work in Colab**: (148). Waits on decision 20 and package 11.
- **13. Tooling questions**: (180). Waits on decision 21.
- **14. Translations**: (82) to (98), (91). Waits on decision 22; phase 1A can start once D-2 is decided.
- **15. Decisions only**: (146), (80). Waits on decisions 24, 23.
- **17. The road after Module 4**: (184), then the next module with (159) and (174)'s trips view. Waits on decision 25 (rest).
- **18. Problem generators and fresh sets**: (185). Waits on decision 26.
- **19. The exercise catalog**: (187), (187.9) first. Waits on the user's research and decision 27.
- **20. The Fountain of Exercises**: (188). Waits on package 19 and decision 28.

## Open items, details

Grouped by thread, then by aspect and module, as before. Each item has dated "Status" lines (the newest last) and a "Done when".

### LA course

#### Content

##### All modules

- [ ] (150) Review 2026-11-22: an **additional help** appendix: "Click here if this was totally confusing." Where a lesson introduces something many kids will trip on (name vectors, counting from 0 and from 1, element-wise, the inner product's sign, lambdas), a small link goes to a longer, slower explanation in an appendix at the end of the notebook (or a separate help notebook), with more examples and pictures, so the main text stays short. Decide: an appendix in each notebook (works in Colab with an in-page link, like `#run-a-cell` of (61)) or one shared help notebook; the link's wording (friendly, never making a kid feel slow); which spots get one first. Each help entry follows the Style rules and the (79) rule; the teacher guide lists them.
  - Status 2026-11-24 (checked against the repository): nothing built; no notebook has a help appendix or a "totally confusing" link. Waits for the decisions above and for (61)'s anchor test (an in-page link must work in Colab). Then: per notebook (or one help notebook), a section `## Extra help` before the Deep End with one `### ...` entry per topic and an `<a id="help-...">` anchor each; first entries for name vectors (Part 0.0, `Position names`), counting from 0 and from 1 (Part 0.0, `counting`), element-wise (Part 0.0), the inner product's sign (Part 0.4) and lambdas (Module 1, Part 1.1); a friendly link at each spot; teacher guide 00 lists them. Do it with (167) and after the vocabulary packages, so the words have settled. Done when: those five entries exist and are linked, each follows Style and the (79) rule, the links work on the site, `make check` passes.

##### Module 0

###### Introduction and "About this notebook"

- [ ] (60) Review 2026-11-20. In "About this notebook", after "Run the cell again, and it shows the answer.", say how: "(Shift + Enter, as in ...)", with the words in the parentheses linked to the opening's "To run a cell" sentence.
  - Status 2026-11-24 (checked against the repository): the anchor `<a id="run-a-cell"></a>` (cell `7b29b9ed`) and the link in "About this notebook" (cell `about-notebook`) are in Module 0 and work on the site. Only (61)'s hand test remains. Done when: (61) is checked off.
  - [ ] (61) The link needs an anchor that works in Jupyter, Colab and the site: heading anchors differ between them (Jupyter keeps case and colons, Quarto lowercases). Try an explicit `<a id="run-a-cell"></a>` in the opening; test it in Colab, which may strip ids. Done 2026-11-20 for the site (the anchor and the link survive Quarto); still to try by hand in Colab and in Jupyter.
    - Status 2026-11-24 (checked against the repository): still untested in Colab and in JupyterLab. To do by hand (a person with a Google account; fold it into the Colab session of (148) and (180)): open Module 0 from the course link in Colab, and the same notebook in JupyterLab; click the link "Shift + Enter, as at the top of this notebook" in "About this notebook"; see whether it jumps to "To run a cell". If Colab strips the id, keep the words and drop the link (the sentence reads the same without it). Done when: both results are written here, and the link is kept or dropped to match.

###### Part 0.2: Adding, subtracting and scaling

- [ ] (158) Later (user, 2026-11-22: "at some point, integrate this history to a going deeper section about the word scalar"): a going-deeper section (Deep End or "Beyond the coins") on where the word comes from, since "human knowledge development" is convoluted. Facts the user gathered (check each against the sources before writing): Latin *scala*, "ladder, flight of stairs", from *scandere*, "to climb"; English borrowed the adjective *scalaris*, "like a ladder", as "scalar" in the 1650s, first for things arranged in steps (botany, architecture); separately *scala* became the Middle English noun "scale" (a ladder, a graduated measuring line), and later the verb "to scale" (climb; resize in proportion); Hamilton coined the math sense in 1846 while building quaternions: the real numbers lie on one "scale of progression" from negative to positive infinity, like rungs, unlike vectors, which have direction; that a scalar "scales" a vector is a happy coincidence, not the origin. Sources: etymonline.com/word/scalar and /word/scalable; oed.com/dictionary/scalar_adj; merriam-webster.com/dictionary/scalar; en.wikipedia.org/wiki/Scalar_(mathematics); en.wikipedia.org/wiki/Classical_Hamiltonian_quaternions. Maybe also the words vector (Latin "carrier"), matrix, tensor.
  - Status 2026-11-24 (checked against the repository): Part 0.2 already tells the short version (cell `b64088aa`: *scala*, a ladder; Hamilton, 1846; commit 7868c7c). Remaining: the going-deeper section, as `### Beyond the coins: where the word scalar comes from` after Part 0.2's coins (or a Deep End problem: decision), each fact checked against the sources above and cited in teacher guide 00's Part 0.2 notes, with one active bit (a **With a partner.** or a **Check yourself $[0, 2, n]$.** cell, numbered after Part 0.2's other ids) and its answer in the guide's "Check the key" if it is typed. Done when: the section exists, the guide lists the sources, `make check` passes.

###### Part 0.4 and Part 0.5: orthogonality and random cosines

- [ ] (168) An **orthogonality** sub-part (user, 2026-11-22; a child of (160) until 2026-11-24), probably inside Part 0.4 (the inner product) or Part 0.5 (cosine similarity): orthogonal means the inner product is 0, a right angle. Show several right angles at different places and turned different ways, in 3D, in a plotly picture kids can turn with the mouse ((151), (152)), so they see that a right angle is a right angle wherever it sits and however it is turned, and check each with the inner product. Ideas: include a pair or two that only *look* like a right angle from one side and are not (turn the picture to find out; the inner product decides); pairs that do not start at the same point (move them together first); one pair in Roblox numbers ($y$ up, (156)). With a matplotlib still for the PDF. Active bits: **Check yourself** cells for "orthogonal or not?" with the inner product.
  - Status 2026-11-24 (checked against the repository): not built. **Orthogonal** is defined in Part 0.4 (cell `0e70ee69`, commit 1a8f6ee) and used again in Part 0.5's random cosines (`random-cosines-meaning`); there is no turnable picture of right angles yet. (171)'s experiment went into Part 0.5 as "Beyond the coins: random arrows in many dimensions", to move here when this sub-part is built, if this sub-part sits in Part 0.5 (in Part 0.4 there is no cosine yet). What: a subsection (`### Orthogonal: right angles anywhere`) in the chosen part; a new picture `plot_tool.module0.part4` (or `part5`), a `TurnablePicture` with a matplotlib still, $z$ up, tests in `python/tests/test_plot_tool.py`, an AGENTS.md map row; three to five pairs, one that only looks like a right angle from one side, one pair not starting at the same point, one in Roblox numbers ($y$ up, labeled so); **Check yourself $[0, 4, n]$.** (or $[0, 5, n]$) cells "orthogonal or not?" with the inner product; teacher guide 00 answers and Check the key rows. Done when: the subsection, picture, cells and guide rows exist, the site and PDF were looked at, `make check` passes.
- [ ] (181) Found 2026-11-24 (named as pending by the user's request for this pass, "draw_histogram and the histogram-height question from (171)"; read here as follows, confirm with the user). Part 0.5's random-cosines cell (`random-cosines`) draws five histograms with `vecdraw.draw_histogram` (commit fea55db): the same 41 bars from $-1$ to $1$ each time, but each its own height, since matplotlib fits "how many" to the tallest bar. So the 2D picture and the 1,000,000D spike fill the same height, and only the width shows the narrowing. ((171)'s prototype had 81 bars and one figure with `sharex=True`.)
  - Question 0, heights: one shared height for all five (a `top=` argument to `draw_histogram`, say the number of pairs, so the 1,000,000D spike towers over the low 2D bars), or each its own height as now, with the text pointing at the width?
  - Question 1, place: `draw_histogram` is the first vecdraw function that is not about graph paper. Keep it in vecdraw, the library kids read (it follows rule 4), or move it to `plot_tool` (ready-made pictures, not written for kids to change)?
  - Done when: the user has answered; if heights are shared, `draw_histogram` takes the argument (plain code, a comment, a test in `python/tests/`), the cell passes it, the teacher guide's sentence on the five pictures agrees, and the site and PDF pictures were looked at.

##### Modules 1 to 4

- [ ] (169) Review 2026-11-24: the user still objects to the exhaustive grid searches ("I continue my objection about exhaustive grid search"; earlier, 2026-11-22: "I'm still kind of sus of all the exhaustive searches"). Remove some; brainstorm with the user first. The search cells (a loop inside a loop with an `if`), as of 2026-11-24:
  - Module 1: Part 1.5 the robot (kept on purpose, after the leftover trick, (153)); Deep 0 the far charger (101 by 101 pairs); Deep 3 a third move (11 by 11 by 11).
  - Module 2: Deep 1 "Whole minutes only" and Deep 4 "The number-line cousin" (whole-number reach; listing is part of the idea there). Part 2.0 and Deep 3 loop to draw a span, not to search.
  - Module 3: Deep 0 the hidden round trip (7 by 7 by 7); Deep 5 the general round-trip hunter. Removed 2026-11-24 with the main path's rewrite ((170)): the two hunts of old Part 3.2 (a, b and a, k), old Part 3.3's three moves, and "Your turn: dependent or independent?" (now solved: one slot gives the minutes, the others check).
  - Module 4: Part 4.0 `count_ways` (six loops).
  - Ideas: (0) solve, then check: fix one weight (the virus's 1 minute, (170)), get the other two by the leftover trick or elimination (Module 1 Deep 0), and let the computer only check the answer; (1) the parallel test for two known moves needs no search: compare the ratios of the entries; (2) read weights off a slanted grid (`draw_skewed_grid`) before any code; (3) after one by hand, `np.linalg.solve` as "what the computer does"; (4) keep at most one search on purpose, as a contrast: count the trips it checks, and show it missing a round trip that needs half a minute.
  - Status 2026-11-24 (checked against the repository): the inventory above is current (every loop inside a loop with an `if`, found by reading every code cell). Module 1, Part 1.5's robot stays on purpose ((153)). Waits for the user: which searches stay. Then, per removed search: replace it with solve-then-check (one slot gives a weight, another checks; Module 1's leftover trick or elimination) asking the same question, keep at most one search as a contrast, and update the Deep End's answers in the teacher guide of that module ((175)). Done when: the user's list is carried out, `make check` passes.
  - Status 2026-11-27 (checked against the repository): unchanged, except that Module 4's `count_ways` is now in Part 4.1 (Part 4.0 is new, d96150c). Waits for decision 11.

##### Module 3

- [ ] (172) Brainstorm (user, 2026-11-24): Module 3, Part 3.6's **Stand up.** (hold a tilted book as the range, a pencil as an explorer that touches it only at a corner) "doesn't seem tooooo interesting or inspiring". Scratch it and find a better one. Ideas to discuss:
  - **Flashlight on a page.** A tilted sheet of paper is the range; a flashlight (or laser pointer) held at the corner is an explorer's line. A beam that lies in the range paints a streak along the page; a beam that pierces it makes a single dot, at the base only. Streak or dot: dependent or independent, seen at a glance.
  - **The floor is the range. Jump!** Everyone stands: the supply robot only has east and north, so its range is the floor. Walk any diagonal: still on the floor, dependent. An explorer whose direction goes up: jump! You left the range; nothing the floor-bound supply robot does gets you there (Silly time).
  - **Stab the range.** A cardboard sheet with a small hole at the base; kids push straws or skewers through the hole: lying flat on the cardboard, or poking through. A straw that pokes through touches the cardboard only at the hole.
  - **Quick-check race** (With a partner.): one calls out an explorer $[x, y, z]$, the other says "supply!" if the third number is the sum of the first two, "on your own!" if not; then swap.
  - **Build it in Roblox** (z vs y up, (156)): a tilted part as the range, beams as explorers.
  - Status 2026-11-24 (checked against the repository): the **Stand up.** with the tilted book and the pencil is still in Part 3.6, cell `sheet-why`. Waits for the user's choice. Then: replace that paragraph (keep its place, after "Where does an independent explorer meet the range?"); a quick-check race is labeled **With a partner.**, the floor-and-jump one **Stand up.** with a **Silly time.** twist; the explorer numbers must fit the range of $\mathbf{s}_1 = [1, 0, 1]$, $\mathbf{s}_2 = [0, 1, 1]$ (third number = sum of the first two). Done when: the new paragraph is in, `check-active` passes, `make check` passes.
  - Status 2026-11-27 (checked against the repository): the tilted-book **Stand up.** is still in `sheet-why`. The user's rule of 2026-11-27 (AGENTS.md "Doing": **Stand up.** only in the first sections, Module 0 and the 3D pictures of Module 3) still allows one here, so decision 5 is open: replace it with one of the ideas above, or turn it into a **With a partner.** or a Check yourself cell.
- [ ] (179) Found 2026-11-24: Module 3's open questions, recorded until now only inside the done item (170) ("Open for the user"). Each needs the user's answer; then carry it out.
  - (0) The title, now "Module 3: Can the Supply Robot Follow? (dependent and independent)" (cell `e29df0ac`). Keep, or change?
  - (1) The file name `03_getting_back_home_dependence.ipynb`, kept so Colab links keep working, although the module no longer tells a getting-back-home story (only "round trip" remains). Renaming touches `course.toml`-driven links: `make sync-setup` (navigation strips), `index.qmd`, README, AGENTS.md's map, the maintainer's manual, `tools/bundle_colab.py`'s output, and every link already sent to families (rule 6: ask before changing anything published).
  - (2) The tool `supply(c, d)` (Part 3.3, with `check_tool`; later cells start with `needs_tool("supply", "Part 3.3")`): use it in more cells? In a build its skeleton gives wrong output, so cells whose output the site shows write $c\mathbf{s}_1 + d\mathbf{s}_2$ out (AGENTS.md "Tools built for later").
  - (3) The Null Virus of the first telling: leave it out, or bring it back as what disables a supply move (Deep End)?
  - (4) The Deep End (Deep 0 to Deep 5) is the old one: the rover's known moves $\mathbf{a}, \mathbf{b}, \mathbf{m}, \mathbf{k}$, round trips, two grid searches ((169)). Retell it with the supply robot and explorers, or keep it?
  - Done when: each of (0) to (4) has an answer here and the answers are carried out; `make check` passes.

##### Module 4

- [ ] (173) Module 4 opens from Module 3 (user, 2026-11-24: "the visualization in part 3 can only help part 4 explain basis"; Module 3 introduces the situation, lets kids think and play with redundancy, Module 4 names it). Module 4's first part points back: Module 3, Part 3.4's two supply moves reached every spot of Flatland, and the thinking question there ("Doesn't look like we can, huh?") gets its answer (exactly one way, the address); Part 3.5's third supply move only added ways. Name **basis** there: a supply robot's supply moves are a basis when they reach every spot and none is redundant. Name the **standard basis** with Part 3.5's simple supply moves $[1, 0]$, $[0, 1]$ (vocabulary audit items 25, 26). Keep Module 4's word "kit" (14 times; the user asked "what was kit?", audit item 24), but don't let it arrive new (user, 2026-11-24: "use the word 'tool kit' a few times in previous parts? Otherwise it might be like a new dimension they have to acclimate to"): in Module 3 (linear dependence and independence; user, 2026-11-24: "Maybe in linear dependence/independence"), call the supply robot's set of supply moves its **tool kit** a few times, e.g. Part 3.0 "the supply robot's tool kit of supply moves", Part 3.3 "the repair shop adds a supply move to the tool kit, but it adds nothing new", Part 3.5 "a third supply move in the tool kit", and "The names for this": a redundant supply move is a tool the rest of the kit can already do, so Module 4's "kit of moves" is a familiar word; say **set of vectors** once where kit first means it. Then Module 4's title "A Kit of Moves with Nothing Wasted" can stay. Check what of Module 4 now repeats Module 3. Then Module 3, Part 3.4's thinking question can end "We will come back to this in Module 4, coming right up." (user's leading-sentence idea; needs an exception to AGENTS.md's "No promises" rule, which was written and undone on 2026-11-24: fe87589, b999e48).
  - Status 2026-11-24 (checked against the repository): the Module 3 half is done: Part 3.0 (`supply-robot-intro`) calls the supply moves a **tool kit** ("we can mix and match the tools"), Parts 3.3 to 3.5 reuse it, Part 3.5 (`third-mode-close`) renames it the **move kit** (too few, too many, just enough), Part 3.6 and "The names for this" say move kit (commits a410880, f46dc47, 5c43897). The "coming right up" sentence was written and reverted (16f7dcf, aa584dc); Part 3.4 ends "Doesn't look like we can, huh?" (`two-supply-close`).
  - Remaining, Module 4 (`notebooks/04_basis_and_dimension.ipynb`), not touched since the Module 3 rewrite: (0) Part 4.0 (`68398911`) opens from Module 3: Part 3.4's question (another $c$, $d$ for $\mathbf{f}$?) gets its answer, exactly one way, the address; Part 3.5's third supply move only added ways. (1) **basis** is named there (a move kit that reaches every spot with no redundant supply move), and the **standard basis** $\mathbf{e}_1 = [1, 0]$, $\mathbf{e}_2 = [0, 1]$ with Part 3.5's $\mathbf{s}_1$, $\mathbf{s}_2$ (audit rows 25, 26; (164)); **set of vectors** said once where kit first means it. (2) Module 4's words follow Module 3 ((176)). (3) What Module 4 repeats: Part 4.0's `count_ways` (six loops over $\mathbf{a}, \mathbf{k}, \mathbf{b}, \mathbf{m}$) redoes Module 3's redundancy by search ((169)); Part 4.3 ("When there is no address") redoes Part 3.3's parallel supply move. (4) Decision: the AGENTS.md exception and the Part 3.4 sentence.
  - Done when: Module 4's first part opens from Module 3, basis and standard basis are bold where defined with AGENTS.md Words rows, the title stays "A Kit of Moves with Nothing Wasted" (or the user changes it), (176)'s Module 4 part is done, `make check` passes.
  - Status 2026-11-27 (checked against the repository): Module 4's half is done by S4: a new Part 4.0, "Exactly one way" (d96150c), answers Part 3.4's question, names **basis**, **coordinates** with respect to the basis, the **standard basis** and **set of vectors**; Parts 4.1 to 4.4 (the old 4.0 to 4.3) say move kit, span, linearly independent (9bcaf90 and after); (176)'s Module 4 words are done; the title stays. Remaining: decision 4 (after Part 4.0 Module 4 keeps the rover and its known moves, flagged by S4; and the "coming right up" sentence, an exception to "No promises"); what Module 4 still repeats ((169)'s `count_ways` in Part 4.1; Part 4.4 against Part 3.3).

##### Module 5 and after

- [ ] (184) The road after Module 4 (user, 2026-11-25: "We shall continue these efforts to guide them into later sections... inner product, matrix multiplication, special matrix, then factoring. (somewhere along the way clarify column/row-space and null spaces...)"). Each layer is practiced to fluency before the next one stands on it (COURSE_DESIGN.md, "Important skills are established patiently"). A draft order, to discuss:
  0. **The inner product, practiced** ((182), Module 0, before anything below).
  1. **Matrices and matrix multiplication** ((174), Module 5): rows, columns, matrices as data; the product as a grid of row-column inner products first, then as trips (a row of weights times a matrix of supply moves).
  2. **Special matrices** ((159)): identity, zero, square, diagonal, transpose (rows become columns), symmetric, triangular, permutation, inverse and invertible or singular, maybe rotation, reflection, projection.
  3. **The spaces of a matrix**, somewhere along the way: the **row space** (the span of the rows: the supply robot's range, Module 3), the **column space**, the **null space** (the weights that bring the robot home: Module 3's round trips, the Null Virus idea of (170)), and rank (Module 3's Deep 1 direction counter). Watch the convention: with rows (our convention), a round trip $[c, d]S = \mathbf{0}$ puts $[c, d]$ in what most books call the **left** null space of $S$ (the null space of its transpose), because books multiply $S\mathbf{x}$ with columns. Decide how the course names it, and say once how it matches the books.
  3a. **The inverse** (user, 2026-11-25: "inverse", its own step, after the special matrices): the matrix that undoes another, $S S^{-1}$ is the identity; with rows, the weights that reach a spot $\mathbf{b}$ are $\mathbf{x} = \mathbf{b}S^{-1}$ (Module 4's address, found by a matrix; Module 4's Deep 1 "address translator"). When there is none (singular): a redundant row, a round trip, a null space bigger than $\mathbf{0}$, which ties the inverse back to item 3. Found by hand for 2-by-2 first (practiced to fluency), then by elimination, which leads into factoring.
  4. **Factoring** matrices: elimination as a factorization (LU), then orthogonal ones (QR, projection), later maybe eigenvectors and the SVD.
  - **Each skill follows the previous one** (user, 2026-11-25): a chain, not a menu. The inner product is the entry of a product; the product makes the special matrices (the identity is the product that changes nothing); the inverse is the product that gives the identity; the spaces of a matrix explain when the inverse fails; factoring writes a matrix as a product of special ones. Each module opens by using the skill before it, practiced to fluency, and its own skill is what the next module opens with.
  - **The gate is matrix multiplication** (user, 2026-11-25: "once we're good and comfortable with multiplying matrices (left/right), we can talk about inverse, factoring, all that opens up. but only if they're very comfortable with matrix multiplication."). So Module 5 (or 5 and 6) spends its time making the product automatic, both sides: a row times a matrix and a matrix times a column, a matrix on the left and on the right, why $AB$ and $BA$ differ (and when the shapes even fit), with the same patient staircase as the inner product (friendly numbers, a fixed set, a generator, built-in checks such as computing one entry both ways). The inverse, the spaces and factoring wait until that practice is done.
  - Reconcile with the starter notebooks' "*This leads to:*" pointers (Module 5 change of basis and multiplying matrices, 6 matrices and solving systems, 7 rotations, 8 multiplying matrices, 9 rank and solving systems, 10 the determinant, 12 perpendicular bases and projection, 13 fitting lines to data; nothing names 11): renumber or rewrite them once this order is decided.
  - Done when: an agreed module list (titles, one line each, prerequisites), and the forward pointers in Modules 0 to 4 match it.
  - Status 2026-11-27 (checked against the repository): the order (the inner product practiced, matrices and the product, special matrices, the inverse, the spaces of a matrix, factoring) was agreed 2026-11-26 (decision 25); Module 5, the product, is built ((174), done, in the Log). Remaining: how the course names the null space that round trips live in (decision 25, rest), the next module (special matrices, (159), with (174)'s step 7, the trips view), and the "*This leads to:*" pointers in Modules 0 to 4.

#### Words

- [ ] (160) Review 2026-11-22: use the real linear algebra words ("It is a linear algebra teaching tool, right? we're trying to teach linear algebra."; "for 5th graders in California, I think it's okay to introduce a few new words ... Our goal is to make it user friendly"). Kid words stay as bridges; the standard term comes in bold, in plain words, where the idea first appears, and is used after that. Full audit with cell ids and suggested sentences: `docs/vocabulary-audit-2026-11-22.md`. Each new term gets an AGENTS.md Words row in the same commit.
  - Status 2026-11-24 (checked against the repository): the audit's cell ids are as of commit 02aae6b. They still hold for Modules 0, 2 and 4; Module 3's main path was rewritten on 2026-11-24, so its rows 3, 5, 6 and 7 are done or moved (see (164)), and its Deep End rows (8: rank, `12458624`) still hold.
  - Open children: (161) to (167). (168), the orthogonality sub-part, moved to Content, Module 0 on 2026-11-24; its done child (171) is under Done, Content, Part 0.5.
  - Status 2026-11-27: (164) and (166) are done (the S0 to S4 sweep; under the Log's Done items, Words). Open children: (161) (its `np.column_stack` half), (162), (163), (165) (subspace and the low items), (167).
  - [ ] (161) Decide: is a matrix a stack of rows (AGENTS.md rule 2, the ML class's way) or are the moves its columns (`np.column_stack` in M1 Deep 0, M3 Deep 1 and 3, M4; textbooks' $A\mathbf{x} = \mathbf{b}$; what `np.linalg.solve` wants)? Needed before "matrix" and "identity matrix" appear.
    - Status 2026-11-24 (checked against the repository): still open, but (174) (Module 5, user, 2026-11-24) proposes the answer: rows first ("a collection of row vectors written together"), columns as a second reading of the same table; confirm. The cells that put moves in columns today: Module 1 Deep 0 (`d2b11e2f`), Module 3 Deep 1 (`12458624`), Deep 2 (`50d3f1e9`) and Deep 3 (`8966c45e`), Module 4 Part 4.1 (`373c772f`, `af8366a0` "Each **column** of the table is one move", `ebb9bbee`). Once decided: either AGENTS.md rule 2 gains one sentence (a matrix is a stack of rows; to solve for weights, the moves stand as columns, as NumPy wants), or those cells stack rows and solve with the transpose. Done when: the decision is in AGENTS.md, the cells agree, and "matrix" can be named ((164), (159)).
    - Status 2026-11-27 (checked against the repository): rows first, columns as a second reading, was settled by the user on 2026-11-26 (decision 0) and is built in Module 5 (a matrix is a stack of rows; $\mathbf{v}A$). Still open (decision 0, rest): `np.column_stack` is still used in Module 1 Deep 0 (`d2b11e2f`), Module 3 Deep 1 to 3 (`12458624`, `50d3f1e9`, `8966c45e`) and Module 4 (`373c772f`, `ebb9bbee`): keep it with one sentence in AGENTS.md rule 2, or stack rows and solve with the transpose.
    - Status 2026-12-08: the user reversed decision 0: vectors are columns, from Module 0 on (`docs/superpowers/specs/2026-12-08-column-vectors-design.md`). The `np.column_stack` half is closed: with columns, stacking the moves as columns is the natural form, and those cells now match the convention. Done when (194) is done.
  - [ ] (162) Decide: **dimension**. M0 says "the number of slots", M4 "the number of moves in a basis", and M4's Check yourself asks the dimension of the line $y = 3x$ (1, not 2). Suggested bridge: M0's number of slots is the dimension of the space the vectors live in; M4 extends it to lines and sheets inside that space.
    - Status 2026-11-24 (checked against the repository): still open. Cells: Module 0 `how-many-slots` (the number of slots), Module 4 `f461c843` (the number of moves in a basis), Module 4 `376aede8` question 2 (the line $y = 3x$: 1). AGENTS.md's Words row has only "the number of slots; not space". Done when: the user accepts a bridge (or another), the Words row gives both meanings and where the second arrives, Module 4's "The names for this" says the bridge sentence, `make check` passes.
  - [ ] (163) Name the **triangle inequality** (M 0.3.10 or Deep 7); teacher guide 00 says on purpose "the kids need not hear the name yet". The user's 2026-11-22 "okay to introduce a few new words" suggests yes; confirm.
    - Status 2026-11-24 (checked against the repository): still unnamed on purpose: teacher guide 00 (`24f9d3b8`: "the kids need not hear the name yet"; `ab46aad2`: "Grown-ups call it the triangle inequality"); the coins M 0.2.11 (straight path against two legs, by eye) and M 0.3.10 (the same with lengths); Deep 3 (1000 random pairs) and Deep 7 (`dd771c2a`, other sizes). If yes: name it, bold, in M 0.3.10's problem or in Deep 3; change the guide's two sentences; add a Words row. Done when: decided and carried out; `make check` passes.
  - [ ] (165) Medium: **norm** and **orthogonal** next to length and perpendicular; **commutative**, **associative**, **distributive**; **parallelogram**; **negative** $-\mathbf{x}$; **plane** and $\mathbb{R}^2$; **subspace**; **set of vectors** for M4's "kit"; **row / column vector**; **coefficients**. Low items in the audit (rank in bold, singular, change of basis, cosine, Deep End names) as time allows.
    - Norm and orthogonal (user, 2026-11-22): introduce them, and bring them back again and again, especially **orthogonal** next to **right angle** and perpendicular: kids already have the idea, they need the word to stick. Same for **norm** next to length.
    - Status 2026-11-24 (checked against the repository): **orthogonal**: done in Part 0.4 (`0e70ee69`) and Part 0.5 (`random-cosines-meaning`), but used nowhere in Modules 1 to 4; next places: Module 1's warm-up (`7f1ba96d`, "perpendicular"), Module 3's "independent means perpendicular" (`check-3-5-1-text`), Module 4 Deep 0. **norm**: Module 0 says only "NumPy calls the length the **norm**" (`ded4052c`); make it the math word there and in the $L_p$ prose. None of the others (commutative, associative, distributive, parallelogram, negative, plane and $\mathbb{R}^2$, subspace, set of vectors, row and column vector, coefficients) is in a student notebook yet (teacher guide 00 says distributive); the audit rows 4, 10, 12, 13, 19, 22, 23, 24 give the cells. Done when: each chosen term is bold where defined, has a Words row and comes back at least once later; `make check` passes.
    - Status 2026-11-27 (checked against the repository): the S0 to S4 sweep, under the user's rule "Official names, then plain use" (which settled decision 12), named **norm** (Part 0.3), **orthogonal** again (Part 0.4, Module 0's Deep 2, Module 1's warm-up), **commutative**, **associative**, **distributive**, **negative** and the **additive identity** (Part 0.2), **parallelogram** (Part 0.2, reused in Module 1, Part 1.4), **row vector** and **column vector** (Part 0.0), **coefficients** (Module 1), **plane** and $\mathbb{R}^2$ (Module 2; $\mathbb{R}^2$ approved by the user 2026-11-27), **set of vectors** (Module 4, Part 4.0), each with a Words row. Remaining: **subspace** (in no student notebook yet), and the audit's low items (rank in bold, singular, change of basis, cosine, Deep End names) as time allows. No decision needed; subspace goes with package 2.
  - [ ] (167) A **vocabulary reminder** for each part (user, 2026-11-22, scratch idea): a short box before or after each part listing its new words, so kids know which words to look up if they do not know them. To decide: before the part ("Words in this part") or after it ("Words you met"), or both; plain list or each word with a one-line meaning; a shared glossary at the end of each notebook (ties to (150), the help appendix), with links; whether the parts' word lists are generated from the bold definitions by a tool (one source of truth) and checked by `make check`; how it looks in Colab, on the site and in the PDF. Keep it friendly ("New words? Look them up in the glossary, or ask."), never a test.
    - Status 2026-11-24 (checked against the repository): nothing built. Decide with (150). Done when: the chosen box is in each part of Module 0 (then the other modules), generated or checked by a tool if so decided, and looks right in Colab, on the site and in the PDF.
- [ ] (159) Special matrix words, when matrices arrive (user, 2026-11-22: "identity vector (when the time comes)", then: "identity matrix I meant among all the other special matrix words"). Define each where its idea first appears, bold and in plain words, and keep using it: **identity matrix** (and the standard basis vectors $\mathbf{e}_1, \mathbf{e}_2, \dots$ as its rows, which Module 4's basis can name early), **zero matrix**, **square matrix**, **diagonal matrix**, **transpose** and **symmetric matrix**, **upper and lower triangular**, **inverse** (and **invertible** / **singular**), **orthogonal matrix**, **permutation matrix**, **scalar matrix**; maybe **rotation**, **reflection** and **projection** matrices for the geometry. Vectors are rows and a matrix is a stack of row vectors (AGENTS.md rule 2): check how each definition reads with that convention.
  - Status 2026-11-24 (checked against the repository): none of Modules 0 to 4 has matrices; Module 1 Deep 0 and Module 4 Deep 1 point ahead ("Modules 5 and 8"). Waits for (161) and for Module 5 ((174)), which brings matrices. The **standard basis** part overlaps (164) and (173): name it there first. Done when: each word is defined where its idea first appears, with a Words row.
  - Status 2026-11-27: Module 5 is built and, as decided, names none of these (it says "the matrix with 1s on its diagonal"); they arrive in the next module ((184)), package 17.
  - Status 2026-12-08: vectors are now columns and a row is a transpose, $\mathbf{v}^\top$ (`docs/conventions.md`); the transpose of a vector arrives with (194), Module 0. Read each definition with columns.

#### Pictures you can turn with the mouse (plotly)

- [ ] (151) Decided 2026-11-22 (user): use **plotly** for pictures that are better turned with the mouse (3D above all), in every module where it helps. Checked 2026-11-22 on PyPI: plotly 7.1.0, MIT license, free; no account, key or internet (drawing happens in the browser; the paid products, Dash Enterprise and the old Chart Studio hosting, are not needed). Colab has it preinstalled; JupyterLab and VS Code show it; on the website it stays interactive with no kernel, since plotly puts its JavaScript in the page. The PDF cannot turn anything, so each such picture also has a matplotlib still. Matplotlib's own interactive mode (`%matplotlib widget`, ipympl) was weighed and dropped: it needs a running kernel (the site would get a still), an extra setup line in Colab, and has been unreliable there.
  - Open child: (154). Done children: (152), (153), (156), under Done, Pictures.
  - [ ] (154) Then look through every module for pictures that a kid would understand better by turning them, and use plotly only there (flat 2D pictures stay with vecdraw). Candidates: Module 2's 3D cell (matplotlib `projection="3d"` today), Module 3's three moves in 3D, Module 4's sheet $x + y + z = 0$, Module 0's Roblox scenes. Which way is up: see (156).
    - Status 2026-11-24 (checked against the repository): Module 3 is done: Part 3.6 turns its range with `plot_tool.module3.part6.supply_range` (commits 3eb0af3, 217d061, 5f857ad); Module 0's Part 0.1 and Module 1's Part 1.5 were done with (152) to (156). Remaining candidates: Module 2 Deep 2 "Three numbers" (cell `83ac870d`: a matplotlib `projection="3d"` cloud of $c\mathbf{p} + d\mathbf{q}$ with $\mathbf{p} = [1, 0, 1]$, $\mathbf{q} = [0, 1, 1]$, the same sheet as Part 3.6, so `supply_range` or a small `plot_tool.module2` picture could serve); Module 4 Deep 3's plane $x + y + z = 0$ (no picture today); the orthogonality sub-part (168). Module 0's Roblox top and side views (M 0.3.8, M 0.6.8) are flat and stay with matplotlib. AGENTS.md says one plot_tool module per lesson *part*; a Deep End picture needs a name (`module2/deep2.py`?): decision. Done when: each chosen picture is a `TurnablePicture` with a still, $z$ up, tests in `python/tests/test_plot_tool.py`, an AGENTS.md map row, and was looked at on the site and in the PDF.
    - Status 2026-11-27: Module 2 Deep 2 now says "a flat sheet (a plane)" (5d07c80); no new picture anywhere. Waits for decision 16.

#### Active learning: something to do every few paragraphs

- [ ] (110) Review 2026-11-22: Module 0 is still too much reading with too little doing. Add small active bits, silly or serious, about the idea just shown, at least every 3 paragraphs (every paragraph where it fits) in the first three modules (0, 1, 2), fewer as the subject gets deeper. Also: never make a kid hold a promise in their head ("You will see that in a moment", "Part 0.2 tells you why", "later", "next time"): show it right there, or leave it out.
  - Measured 2026-11-22 (paragraphs in a row with no code cell, Module 0): Part 0.0's start, 27 before the calculator cell; Part 0.2's subtraction-to-scaling stretch, 15; Part 0.3's "Beyond the coins", 11; Part 0.1's two readings, 10; Parts 0.1 and 0.4 openings, 7; Part 0.2 "Typed out", Part 0.3 opening and Deep 9, 6.
  - Promises to cut or keep right there: "So entry 1 of a vector is the one Python calls `[0]`. You will see that in a moment." (Part 0.0, before any code); "Part 0.2 tells you why" (Part 0.1, bold letters); "It will need some care later, when we ask how long a vector is" (Part 0.0, units); "a `for` loop, which we will learn next time" (Deep 4).
  - Status 2026-11-24 (checked against the repository): the promises listed above are gone. `check-active` still warns: Module 0 has 17 reading runs longer than 3 paragraphs (6 at `keep-an-eye`, 5 each at `typed-out-more`, `lp-formula`, `counting`, `70198ee3` and `1cb1c85c`, 4 at `points-and-moves` and `order-matters`, and nine more), Module 1 has 3 (7 at `lambda-shorter`, 4 at `lambda-three-ways-more`, 4 at `backwards-computer`), Module 2 none, but Module 2 has no labeled active bit at all ((122)). Remaining: break up those runs (an active bit, or a shorter text), (122), (123), and then decide whether `check-active --strict` fails in `make check` for Modules 0 to 2.
  - Done when: (122) and (123) are checked off, `check-active` prints no reading-run warning for Modules 0 to 2, and the strict decision is carried out.
  - Done children: (111) to (121), (124) to (129), under Done, Active learning.
  - Status 2026-11-27 (checked against the repository with `check-active`): the S0 to S2 sweep broke up the runs; only one warning is left, Module 0 `7b29b9ed` (4 paragraphs), and Modules 1 and 2 have none. (122) is done (S2; under the Log's Done items, Active learning). Remaining: that one run, (123), and decision 14 (strict).
  - [ ] (123) Modules 3 and later: fewer active bits (one or two per part), as the subject deepens; decide the threshold with (112).
    - Status 2026-11-24 (checked against the repository): Module 3 has them since its rewrite (0a9738b, 04a73bc and after: two **Stand up.**, two **With a partner.**, a **Silly time.**, seven **Try it.**, twelve Check yourself cells). Module 4 has none, and no Check yourself ids. Remaining: Module 4, one or two per part (Parts 4.0 to 4.3), in the same pass as (173) and (176); and the threshold: `check-active` checks only Modules 0 to 2, so decide whether Modules 3 and later stay unchecked or warn at a longer run (say 5 paragraphs). Done when: Module 4 has its active bits and the threshold is decided and, if wanted, in `tools/check_active.py` with a test.
    - Status 2026-11-27 (checked against the repository): Module 4 still has one labeled active bit (in the new Part 4.0) and two Check yourself cells, $[4, 0, 0]$ and $[4, 1, 0]$; its "Talk about it" prompts are gone (d448815; AGENTS.md: no "Talk about it."). Threshold: decision 14.
- [ ] (145) Review 2026-11-22: the "Check yourself" lists at the end of Modules 1 to 4 (the user likes them, though they were not asked for: they came with the starter notebooks) get a clear, unique id per question, like the Mastery Coins, so kids write the id next to each answer and a teacher can check what they wrote. The user suggested `CYP1.1.1` ("Check Yourself, Part 1.1.1"). To decide:
  - Decided 2026-11-22 (user): the id is a vector, "this is a vector math class after all": $\text{CY} = [1, 2, 0]$ (module 1, part 1.2, question 0, all counting from 0), so each question moves next to the part it checks. Kids write `CY = [1, 2, 0]` next to the answer. Watch the Markdown trap: a bracketed list in plain prose directly before `(` or `[` becomes a link; write the id in math or a code span. Ties to (80), numbering parts as a vector: decide them together (should coins become `M = [0, 4, 10]` too?).
  - (Answered by the decision below.) The exact shape. Each list sits at the end of a module, not in a part; and sections count from 0. Options: `CY 1.0` to `CY 1.3` (module, question, counting from 0, with a space like `M 0.4.10`); or move each question next to the part it checks and use `CY 1.2.0` (module, part, question).
  - (Answered by the decision below.) Each question as its own `#### CY 1.0` heading with the problem below, like coins; the section asks "Write the id, such as CY 1.0, next to each answer."
  - Answers: Modules 1 to 4 have no teacher guide yet ((175)); put the answers where the guides will be, and add a check like `check-coins` (every id unique, and answered once a guide exists).
  - AGENTS.md: the id shape next to the Mastery Coins rule. (Done 2026-11-22: AGENTS.md, "Doing".)
  - Decided 2026-11-22 (user): **one shared numbering** for every question a kid writes an answer to, `Check_Yourself = [m, p, n]` (the user's syntax), shown as the label **Check yourself $[m, p, n]$.** like the other labels; the answer is typed into the code cell right below, which starts with that line (user: "being active ... maybe I meant producing answers in cells"); **On paper.** only for drawing, sorting, circling. The end-of-module lists keep their place, each question numbered with the part it checks. Done 2026-11-22: the rule (AGENTS.md "Doing"), `check-your-turn` and `check-active` know the label, Module 1 Part 1.1's five On paper questions became [1, 1, 0] to [1, 1, 4]. Still to do: the other On paper questions in Modules 0 and 1 (after the plotly subagent's work is merged), and the Check yourself lists of Modules 1 to 4.
  - Status 2026-11-24 (checked against the repository): done: Module 1, Parts 1.0 to 1.5 ($[1, 0, 0]$ to $[1, 5, 1]$, nine cells); Module 3 all through, its end list too ($[3, 0, 0]$ to $[3, 6, 1]$, twelve cells, commits 0a9738b and after); Module 0's $[0, 5, 0]$ (random cosines). The plotly work is merged. Remaining:
    - Module 0: the **On paper.** questions whose answers can be typed become **Check yourself $[0, p, n]$.** cells: `counting` (entry 1 and `knight[1]`), both in `counting-trap` ($v_2$ and `v[2]`; the fill-in line), `how-many-slots` (dimensions), `8903a385` ($c$, $x$, $d$, $y$ of "4 cats and 7 hats"), `typed-out-more` ($-3[1, 2]$ three ways), both in `lp-formula` (taxi, king; $\lVert [-7, 2] \rVert_1$ and friends). Keep **On paper.** for drawing, sorting, circling and measuring: `vectors-everywhere`, `counting-table`, `earns-the-name`, `two-readings`, `70198ee3`, `ded4052c`. Teacher guide 00: answers and Check the key rows.
    - Module 1: the **On paper.** in "The name for this" (`533b8ccd`, the weights of $3\mathbf{a} - 2\mathbf{b}$) and the end list's four questions (same cell), each numbered with the part it checks.
    - Module 2: the end list (`f793a1e3`, four questions) and the "Your turn: name that span" list, with (122).
    - Module 4: the end list (`376aede8`, five questions) and "Your turn: is it a basis for flat paper?", with (173).
    - Decision: the warm-ups at the top of Modules 1 to 4 ("Warm-up: same skills, new numbers") are typed answers too. Give them ids (which part number?), or leave them as plain lists?
  - Done when: no question whose answer a kid can type is left without a Check yourself id in Modules 0 to 4 (warm-ups per the decision), every id cell starts with `Check_Yourself = [m, p, n]`, `check-your-turn` passes, and the answers are in the teacher guides ((175) for Modules 1 to 4).
  - Status 2026-11-27 (checked against the repository): Module 2 is done (S2, 81bbbee: $[2, 2, 0]$ to $[2, 3, 3]$, seven cells); Module 4 has $[4, 0, 0]$ and $[4, 1, 0]$ (S4); Module 1 has eleven, $[1, 1, 5]$ the identity rule among them. Still open: Module 0's typed **On paper.** questions listed above (all still On paper), Module 1's `533b8ccd` and its end list, Module 4's end list (`376aede8`) and its Your turn, and decision 13 (the warm-ups).

#### Problem bank

- [ ] (191) **The admath problem bank**, first called **Worksheets** (user, 2026-12-05: "this is where we separate a 'teaching/learning' environment of the book from a 'working/exploring' environment of a worksheet"). One `notebooks/part_N_worksheets.ipynb` per module, sections mirroring the book's Parts and sub-sections, a Review from part 1 on, problems all new, rough stars (`*`, `**`), answers in `part_N_worksheets_teacher_key.ipynb`, ideas from The CAheius Matrix Problems chapters 1 to 3 where they fit (mostly the starred problems early on). Design: `docs/superpowers/specs/2026-12-05-worksheets-design.md`.
  - Renamed (user, 2026-12-07: "The worksheet for part 0 looks fine upon first skim. It is the right first step, let's call this admath problem bank (as opposed to our external research produced linear algebra problem bank). We could even consider expanding per-section (deepest section) to have 1-3 dozens of problems each, increase variety, increase intersection with previous topics as you progress."): the notebooks are now `part_N_problem_bank.ipynb` and `part_N_problem_bank_teacher_key.ipynb`, the check `check-problem-bank`. The word "worksheets" now means the generated incremental homework (for section a.b.c: a review of earlier sections plus new problems for a.b.c), which draws its problems from the bank and is being designed with the user; so the Review sections (R ids) left the bank's design.
  - Steps: (191.0) tooling and `check-problem-bank`; (191.1) part 0 and its key, reviewed by the user; (191.2) parts 1 to 5; (191.3) part 0 bulked up: ids by deepest section, 12 to 36 problems in each, every problem self-contained so a worksheet generator can lift it alone.
  - Status 2026-12-07: renamed (191.0); ids by deepest section done: `### a.b.c: Title` headings, `#### P a.b.c.n` ids, "Also uses: ..." in the key's Notes, checked by `check-problem-bank`; the 134 problems renumbered, the ones that leaned on another problem made self-contained. Bulked up (191.3): 485 problems in the 27 deepest sections, 12 to 36 each (most in 0.2.0, 0.3.0, 0.4.0 and 0.4.4), written by five parallel forks in the scratchpad and merged; 3 more ideas from The CAheius Matrix Problems (1.3.1.30 quadrance; 3.1.1.23 twice: plus-and-minus-one orthogonal vectors, disagreements from an inner product), 9 in all. Waiting for the user's review.
  - Done when: six worksheet notebooks and keys exist, every key passes, `make check` passes, the user has reviewed each.
  - Status 2026-12-05: (191.0) done: the tools know `part_N_worksheets` and their keys (sites, Colab zip, live preview, index.qmd), and `check-worksheets` enforces the design's 5.3. (191.1) written: `part_0_worksheets.ipynb`, 134 problems in 27 sections (32 starred), 6 ideas from The CAheius Matrix Problems (1.3.1.1, 1.3.1.9 twice, 1.3.1.10, 1.3.1.16, 1.3.1.25), with its key (450 checks). Waiting for the user's review; what they change becomes the pattern for parts 1 to 5.
  - Status 2026-12-07: renamed the **Admath worksheet problem bank** (the user's name; files and tools keep `problem_bank`). (191.4) the **Admath worksheet assignments**, designed with the user (`docs/superpowers/specs/2026-12-07-worksheet-assignments-design.md`, plan in `docs/superpowers/plans/`): `tools/make_assignments.py` (`make assignments`, `make check-assignments`) writes `part_0_worksheet_assignments.ipynb` and its key, one assignment per deepest section, 6 Old problems drawn with weights e^(-uses) from every earlier section and 6 New ones from the section; for Module 0, 27 assignments, 318 problems, 42 reuses, 209 of the 485 bank problems unused, at most 3 uses of one problem. On the student site, the Colab zip and the front page; the key on the teacher site.
- [ ] (192) **Freeze worksheet assignments** (spec 6.3, 2026-12-07). Editing an early bank section reshuffles every later assignment; the user expects to regenerate often for now ("I expect to generate new worksheets frequently for now"), so nothing is frozen. Later: a committed list of picks that the generator reuses for assignments already handed out.
  - Done when: the user asks for it, and `make assignments` keeps the frozen assignments as they are after a bank change.

#### Tooling

- [ ] (148) Review 2026-11-22: a way for kids to work in Colab and keep their work (a subagent is researching it, 2026-11-22). Today the notebooks open from the course links as read-only GitHub copies; the lessons say "File, then Save a copy in Drive". Outcome: a short design with options (the link that opens a copy, a "save my work" helper, Drive, downloads), a recommendation, and a prototype if cheap; then decisions for the user.
  - Status 2026-11-24 (checked against the repository): the research is done: `docs/colab-work-and-save.md` (commit 8aa0885, 2026-11-22; never logged here until now). Recommendation: `#copy=true` on the course page's Colab links and on the `>>` link, so Colab offers a copy as the notebook opens; a borrowed-copy warning in the setup cell if Colab lets the kernel tell; hold `%save_my_work`; skip `drive.mount`, GitHub saving and JupyterLite. Waits for the user: the nine questions of its section 8, and the manual Colab test of its section 6 (tests A to D at least). Then: links in `index.qmd` and `tools/sync_setup.py` (the strip), maybe `python/src/vecdraw/_colab.py` with tests and a setup-cell line (`make sync-setup`), and the save notes in Module 0 ("Keep your work"), Modules 1 to 4, `index.qmd` and teacher guide 00. Done when: the decisions are carried out and the test results are written into that document.
- [ ] (180) Found 2026-11-24: questions left open by finished tooling, recorded until now only in done items and the Log.
  - From (147), `make preview-watch` (2026-11-22): make `make preview` an alias of it? Post the drafted Quarto feature request (`notebook-live-preview/docs/upstream-quarto-request.md`, unposted; rule 6, ask first)? Keep the name `notebook-live-preview`? Its follow-ups and packaging (its own repository later; rule 6).
  - From (152), plot_tool: keep the name `plot_tool`? plotly.js's full MIT text is not shipped next to the site pages (its header names the license; `LICENSE.md` explains it): add a notice file to the site, or leave it?
  - From (171): whether Colab ships tqdm and JAX, and how fast the experiment runs there (not checked). Fold into the Colab session of (61) and (148).
  - Done when: each question has an answer here and the answers are carried out.

#### Style

Nothing open here; the switch to column vectors has its own aspect below. Notation, symbols, words and indexing are in `docs/conventions.md` (since 2026-12-08), color rules in AGENTS.md; finished style work is under Done, Style.

#### Other versions (i18n)

- [ ] (82) Alternate versions of the lessons as i18n, decided 2026-11-20; the first test languages are **Chinese**, **brain-rot** and **Arabic** (comic later): English stays the source of truth, a translation database (paragraph-level, keyed by notebook, cell id and position, with the English fingerprint), generated copies committed. Architecture recorded in AGENTS.md, "Other versions of the lessons (i18n)". Research report: the Opus subagent's report of 2026-11-20 (options A to D; A recommended).
  - Status 2026-11-24 (checked against the repository): nothing built. The planning grew after the 2026-11-20 Log entries: `notebook-i18n/docs/specification.md`, `usecases.md`, `design.md` and `execution-plan.md` (commits 526dd62, 6711119, 6dacfd7, 2322a18, ba876cf). The plan has phase 0 (decisions D-1 to D-20 and spikes, 1.5 days), phase 1 (Markdown prose with math masked whole, PO database, build, checks, course wiring and the review UI; 18 to 22 days), and phases 2 to 5. The children below map to its decisions: (83) D-2, (84) D-5 and D-16, (85) D-1, (86) and (87) D-11, (88) D-8, (89) D-7, (92) D-14 and D-5, (93) D-13, (95) and (96) D-10, (98) D-18 and D-19, (91) phase 4.
  - Done when: all children are checked off.
  - [ ] (83) Build `notebook-i18n` as its own generic package (like `python/` holds `vecdraw`): extract markdown cells into segments, mask math, code spans, links, HTML comments and configured markers as placeholders, store them in a PO or YAML database through `polib`, merge when the English changes (fuzzy/stale like `msgmerge`), and build translated notebooks (stale segments fall back to English with a visible mark). Course rules in a config file. Copy ideas and permissively licensed code from open-source tools freely (AGENTS.md rule 10; mdbook-i18n-helpers is Apache-2.0 or MIT: check, and keep its notice). Tests. Folder decided 2026-11-20: `notebook-i18n/` at the top (its README and generated documents in `notebook-i18n/docs/`); the Python package name is still open (`notebook_i18n`?). and later whether it becomes its own repository (ask before publishing anything).
    - Plan: execution-plan.md, phase 1A (about 11.5 days). The package name is D-2 (recommended `notebook-i18n` / `notebook_i18n`, in this repository for now). Done when: phase 1A's tests pass and `notebook-i18n/README.md` says how to run it.
  - [ ] (84) Course wiring: `make i18n-extract`, `make i18n-build`, `make check-i18n` (database up to date, placeholders intact, generated copies up to date, and the existing checks (latex, coins, your-turn, clean) run on the generated copies; nothing in them names `inputs/` or `docs/`). Generated copies outside `notebooks/` (e.g. `notebooks-zh/`, `notebooks-brainrot/`, `notebooks-ar/`), so the existing globs do not pick them up. AGENTS.md map, copyright rules, gitignore lists.
    - Plan: phase 1B (about 4.5 days). Folders are D-5 (recommended `notebooks-zh/`, `notebooks-ar/`, `notebooks-brainrot/`, data in `i18n/`); joining `make check` is D-16. Done when: the three targets exist, `make check` runs `check-i18n`, AGENTS.md maps them.
  - [ ] (85) Decide: the database format (PO, which tools like Poedit and Weblate read, or YAML, easier to edit with context).
    - = D-1 in execution-plan.md; recommended PO, through `polib` ((97)). Done when: the user decides and AGENTS.md "Other versions" records it.
  - [ ] (86) Decide: each lingo's term rules. Do nicknames replace "inner product", "slot" and so on, or sit next to them? The hover-only stage of the vocabulary fade cannot stay (a hover hint is never the only place something is said).
    - = D-11 (with (87)): recommended nicknames next to the terms. Done when: decided and written into the glossary rules.
  - [ ] (87) Decide: a glossary per lingo, approved by the user as course material, since `inputs/` may not be quoted in lessons. Write its math in course notation (square brackets, bold vectors, angle brackets, no product signs, slots from 0).
    - = D-11. Done when: a glossary per lingo exists and the user has approved it.
  - [ ] (88) Decide: delivery. A separate site per version, or links on the student site? Colab links from the committed copies. Publishing needs the user's approval.
    - = D-8: recommended a site per language, linked from the English home page in phase 4; publishing only after approval (rule 6). Done when: decided.
  - [ ] (89) Decide: scope. Student notebooks only, or teacher guides too?
    - = D-7: recommended student notebooks first, teacher guides once a language's Module 0 is done. Done when: decided.
  - [ ] (90) Translate, Chinese, brain-rot and Arabic first: Module 0 first, then Modules 1 to 4, per lingo.
    - Word counts of the markdown cells, 2026-11-24 (hover hints included): Module 0 about 15,300; Module 1 4,600; Module 2 1,100; Module 3 5,700; Module 4 1,200; teacher guide 00 11,700. (The 2026-11-20 estimate was 10,000 for Module 0 and 1,100 for each of the others.) Translating waits until the lesson packages of the Implementation plan have landed; the tool work does not. Done when: each lingo's Module 0 builds with no stale or missing segment.
  - [ ] (92) Chinese specifics: Simplified or Traditional (locale `zh-Hans` or `zh-Hant`); a translator or reviewer who reads it; Chinese fonts for the PDF (TinyTeX needs a CJK font and xeCJK or similar) and a check that KaTeX, Quarto and Colab show it; how math words are said (向量 vector, 内积 inner product, 分量 component); punctuation around inline math.
    - Decisions D-14 (spaces, punctuation, terms) and D-5 (`zh-Hans` recommended). Done when: decided, and a Chinese Module 0 renders on the site and in the PDF.
  - [ ] (93) Arabic specifics (added 2026-11-20 as the right-to-left test language; Hindi was suggested, but Devanagari runs left to right; Hebrew, Persian and Urdu are the other right-to-left choices). What it tests: right-to-left paragraphs (`dir="rtl"`) with left-to-right math, code and numbers inside (bidirectional text; inline `$...$` and `` `code` `` may need isolating, e.g. `<span dir="ltr">`); letter joining and shaping in Jupyter, Colab, KaTeX's `\text{}`, Quarto and the PDF (LuaLaTeX or XeLaTeX with an Arabic font, babel or polyglossia); Western or Arabic-Indic digits in prose; whether vectors and tables keep left-to-right order (math does, by convention); mirrored punctuation and brackets around math; whether the explorer and navigation strip need `dir` handling. A reader or reviewer who reads Arabic.
    - Decision D-13 (digits; English words in math). Done when: decided, and an Arabic Module 0 renders right to left on the site, in Jupyter and in the PDF.
  - [ ] (94) Requirement (user, 2026-11-20): after a run of English updates, open a web UI (a translation server with a browser client) that steps through every segment the database lacks or has stale, shows what changed in the English, and lets the user write or fix the translation there. This makes `notebook-i18n` a sizable project; plan it in phases (extract and build first, then the review UI).
    - Plan: phase 1C (about 4.75 days). Done when: the UI steps through new and stale segments of one language and saves them with every placeholder back.
    - [ ] (95) Survey existing open-source translation servers before building one, since they already do this for PO files: Weblate (GPL; run as a separate service, which does not put its license on our code), Pontoon (Mozilla), Tolgee, Pootle (no longer maintained), and the desktop editor Poedit. Verify each license and how it shows "fuzzy" entries with the previous English (`#| msgid`). Rule 10: copying their ideas is fine; copying GPL code into our repository is not.
      - Decision D-10 (recommended: our own small server over PO files, design.md section 7). Done when: the survey is written into design.md and D-10 is decided.
    - [ ] (96) What our UI must show that general tools may not: the segment rendered (KaTeX math, the placeholders for masked math and code shown as read-only chips), the surrounding cell and part for context (where in the vocabulary fade, for the alt registers), right-to-left editing for Arabic, and a check before saving that every placeholder is back. If a general tool cannot do that well, a small own server (Python, reading and writing the PO or YAML database through `notebook-i18n`) plus a simple browser page is the fallback.
      - With D-10. Done when: each point is met by the chosen tool or by ours.
    - [ ] (97) This tips decision (85) toward PO files: they open in Weblate, Pontoon and Poedit with no code of ours, and `msgmerge` already keeps the old English for review.
      - Feeds D-1. Done when: D-1 is decided.
  - [ ] (98) Math, code and consistency, from `notebook-i18n/docs/translating-math-and-code.md` (2026-11-20): translate the notebooks only, never the rendered LaTeX or HTML (those need per-language configuration: Quarto `lang` and `dir`, PDF fonts). Mask math whole, but lift `\text{...}` inside math out as small segments; consider a lint that keeps words out of math (`\mathbf{red}`, `\text{weights}`). In code: translate comments and the strings shown to the reader (allowlisted call sites found with `ast`), never strings used as values in logic, and keep names in English in the first phases. One glossary per language feeds prose, math text, comments and labels. Plots: a CJK font for Chinese; matplotlib does not shape Arabic, so a vecdraw text helper using arabic-reshaper and python-bidi (licenses to verify). Phases 1 to 5 in that document.
    - Phases 2 to 5 of execution-plan.md; decisions D-18 (names) and D-19 (a lint that keeps words out of math in the English lessons; it changes how lessons are written, so the user must ask for it). Done when: those phases are done or dropped.
  - [ ] (91) Later: anchors that jump to the same spot in another version (same cell ids; the site build adds an anchor per cell and links to the other versions).
    - Plan: phase 4. Done when: the site links each cell to the same cell in the other versions.

#### Structure

- [ ] (175) Found 2026-11-24: teacher guides for Modules 1 to 4. Only `notebooks/00_teacher_guide.ipynb` exists. Modules 1 and 3 now have 38 and 45 blanks `___` in their exercise and Check yourself cells, Module 1 twelve lambda exercises ((149)) and Module 3 twelve Check yourself questions; AGENTS.md says their answers live in the teacher guide, and today they are written down nowhere (the Log said so for Module 1 on 2026-11-22). The rendering is ready: `_quarto-teacher.yml` renders `notebooks/*teacher*.ipynb`.
  - Answers for guides 01 to 04, after the Check yourself ids were completed (2026-11-27; warm-ups take part 0 and open Part m.0, which renumbered [1, 0, 0] to [1, 0, 1], [3, 0, 0] to [3, 0, 1], [4, 0, 0] to [4, 0, 1]): **M1** [1, 0, 0] [8, 5], 10, 0, True; [1, 0, 1] (2, 0), (0, 2), (1, 1), (0, 0), (−1, 0); [1, 0, 2] c = 3, d = −2; [1, 0, 3] [11, 7]; [1, 2, 1] c = 1, d = 1; [1, 2, 2] c = 4, d = 3; [1, 3, 0] any spot with a negative weight, e.g. [5, 0] (c = −1, d = 2). **M2** [2, 0, 0] [−1, 3]; c = 1, d = 1. **M3** [3, 0, 0] "line"; [6, 3], [−2, −1], [1, 0.5]; True; False; [3, 0, 1] True, True, False, True; [3, 0, 2] True, False, False, True, False, False. **M4** [4, 0, 0] "dependent", "independent", True, False; [4, 0, 1] [−2, 7], [3, 4]; [4, 0, 2] True, False, True, False, False; [4, 2, 0] [2, 1]; [4, 3, 0] [3, 2]; [4, 0, 3] any nonzero [x, 3x], dimension 1; [4, 1, 1] a third vector is always redundant, a, b, m reach the charger 11 ways; [4, 1, 2] 4. Earlier ids in this item may be stale by one: check against the notebooks.
  - Silent exercises to mark when the guides are written (found by the 2026-11-27 sweep): **Module 1**: Check yourself $[1, 0, 0]$ (the spot $[0, 0]$: only the trivial combination; $[-1, -2]$: the negative), $[1, 1, 4]$ (order matters: $AB \ne BA$), $[1, 1, 5]$ (the identity rule commutes: the identity matrix), the rover's rule $\lambda (c, d).\, c\mathbf{a} + d\mathbf{b}$ (a linear map, $\mathbf{v}A$), $[1, 5, 0]$ (scalar multiples, the parallel test), the robot's 3D posts (the row picture), end question 2 (back substitution), Deep 0 system 6 (singular), Deep 1 (span), Deep 2 (affine combinations), Deep 3 (redundancy). **Module 3**: Part 3.4's "Something to think about" (unique coordinates), $[3, 5, 0]$ (many ways with a redundant kit), Deep 4 (dimension). **Module 4**: Part 4.2's table and `np.linalg.solve` (a system as a matrix), Part 4.3 "One spot, many addresses" (change of basis), Part 4.4 "NumPy gave up" (singular), Check yourself 2 (the line $y = 3x$: a subspace), Deep 0 (orthogonal bases, projection), Deep 1 (change of basis, the product), Deep 2 (the standard basis of 4-number vectors), Deep 3 (subspaces); $[4, 0, 0]$'s answer is $[-2, 7]$ and $[3, 4]$. **Module 2**: Part 2.2's "two broken known moves" and twin rovers (dependence, basis size), the zero-vector Your turn and "name that span" pairs 0, 3, 4 (dependence), pair 1 (standard basis), pair 2 (orthogonal basis), $[2, 3, 2]$ (subspaces), point/line/plane (dimension of a span, rank), whole-minute grid and Deep 1 (lattices), Deep 0 (affine combinations, cones), Deep 4 (gcd); answers for guide 02: $[2, 2, 0]$ True, False; $[2, 2, 1]$ True, False, True, True; $[2, 3, 0]$ line, plane, plane, line, line; $[2, 2, 2]$ True, False; $[2, 3, 1]$ a line through $[0, 0]$, 3 up per 1 across; $[2, 3, 2]$ True (both weights 0); $[2, 3, 3]$ e.g. $[1, 0]$, $[0, 1]$ and $[1, 2]$, $[2, 4]$. Open (S4, 2026-11-27): a Deep End problem's "*This leads to:*" line names what it foreshadows (Deep 0, Deep 1 in Module 4), against "Silent exercises"; keep the line (COURSE_DESIGN.md asks for it) or make it silent?
  - What: `notebooks/01_teacher_guide.ipynb` to `04_teacher_guide.ipynb`, in guide 00's shape and the maintainer's manual §5 ("Add a module"): per-part lesson notes; answers to every Check yourself, Your turn and Deep End question; a "Check the key" cell that fills each template's blanks and runs it, ending "All N checks passed." (`tools/run_notebooks.py` requires it).
  - Decision: do Modules 1 to 4 get Mastery Coins like Module 0 (coins, templates, `check-coins`'s `TEMPLATE_PARTS`), or keep Check yourself cells only (the user likes the lists, (145))?
  - Order: write each guide after its module's package of the Implementation plan, so the answers are not written twice.
  - Done when: the four guides exist, each Check the key covers every blank of its module and passes, `make teacher test-site` and `make check` pass.
  - Status 2026-11-27: `notebooks/05_teacher_guide.ipynb` exists (Module 5, with (174)); guides 01 to 04 do not. The open question above, the Deep End's "*This leads to:*" line, is decision 29.
- [ ] (80) To discuss (TBD, 2026-11-20): weigh numbering parts as a vector, for example a sub-heading "Part $= [0, 1, 2]$" (written then with parentheses; vectors take square brackets since 2026-11-20), against the current "Part 0.1.2". Pros and cons for kids (it practices vectors and entries; it may look odd as a heading), whether it is written in LaTeX in the heading or in a cell, and how it fits Mastery Coin ids (`M 0.4.9`), `%%your_turn 0.2.0` names, and the site's table of contents.
  - Status 2026-11-24 (checked against the repository): still to discuss. Since 2026-11-22 the Check yourself ids are vectors, $[m, p, n]$ ((145)), so vector-numbered parts would match them; Mastery Coins (`M 0.4.9`), Deep problems and `%%your_turn` names stay dotted. Decision only; if yes, a scripted pass like (142) (size L). Done when: the user has decided, and the answer is recorded here and, if it changes anything, in AGENTS.md.

#### Fixes

- [ ] (146) Review 2026-11-22: the user asked whether Module 1's warm-up is LaTeX. It is (converted 2026-11-20, commit 2e86980): `$3[2, -1] + 2[1, 4]$`, `$\lVert [8, 6] \rVert$`, `$\langle [2, -1], [3, 6] \rangle$`. Text copied from the rendered page comes out one character per line, followed by a second plain copy: that is KaTeX's hidden MathML (for screen readers) being copied along with the visible math, not a sign that the source is wrong. Nothing to change; close after the user confirms.
  - Status 2026-11-24 (checked against the repository): still waiting for the user to confirm. Done when: the user says close; nothing changes in the lessons.

#### Column vectors and indexing

- [ ] (193) Added 2026-12-08: questions from comparing the course's notation with the notation of the exams the course prepares for. The exam material is private, so the comparison and the questions stay out of this repository; the user answers them privately. Done when: the user has answered, and each answer that changes the course is written into `docs/conventions.md` (and, where it changes lessons, into a (194) package).
- [ ] (196) Added 2026-12-08: exam-style versions of the course's questions. Specified privately; nothing about them goes into this repository. Done when the user says so.
- [ ] (197) Added 2026-12-08: lesson additions for topics the exams expect that the course does not teach yet. To list with the user, naming only course topics here; each addition follows `docs/COURSE_DESIGN.md` and finds its place in the road after Module 5 ((184), decision 30). Done when: the list is agreed and each item is built or has its own id.
- [ ] (198) Added 2026-12-08: a visible version number (user, 2026-12-08: "put a visible version number start with v0.5.6, make it a configuration where the 3rd patch number is bumped anytime a commit is made. suggest major and minor version bumps along the way").
  - Start at **v0.5.6**: major 0, minor 5, patch 6. The patch goes up by one with every commit; the major and minor numbers change only when the user says so, and the main session suggests a bump at milestones (for example: minor when the column-vector switch (194) is merged, or when a module's bank and assignments land; 1.0 when Modules 0 to 5, their banks and assignments are ready for a school year).
  - Proposed design (to agree with the user): `course.toml` holds the major and minor numbers and the commit they start from (`version = "0.5"`, `patch_base = 6`, `since = "<commit>"`); the patch is computed, `patch_base` plus the number of commits since then (`git rev-list --count <since>..HEAD`), so no commit has to edit a file to bump it and history stays linear (fast-forward merges keep the count the same on every machine). A bump of the minor or major number resets `since` and `patch_base`. A hook that rewrites a file in every commit was considered: it churns every notebook that shows the number and conflicts across parallel worktrees.
  - Where it shows: **in the footer of every page** (user, 2026-12-08: "should be in the foot note somewhere each page"): the site's page footer and each PDF page's footer (written at build time by `stage_site.py`), `make` prints it, and the notebooks' setup cell or footer (written by `sync-setup`, so it is only as fresh as the last sync; or computed in the setup cell at run time from the installed package). A test checks the site shows the same number as `git`.
  - Done when: the number shows on the site, the PDF and in the notebooks, AGENTS.md and the manual say how it is bumped, and the first minor bump is agreed.
  - Status 2026-12-11: built (d509645, 712484f; Sonnet agent): `course.toml`'s `[version]` (0.6, `patch_base` 0, `since` ab8d5bb), `tools/version.py`, `make version`, a generated `_version.yml` that `make stage` and the live preview write and `_quarto.yml` reads, so every site page's footer and every PDF page's footer show it; a site test compares the footer with `tools/version.py`. Left: the notebooks in Colab show no number (a setup-cell print would need the version at install time); the first minor bump, 0.6, is agreed.
- [ ] (205) Added 2026-12-08: definitions in Module 0's cheat sheet (user, 2026-12-08: "log "Cheat sheet: three ways to say the same thing" should define (a-hat = a \over {||a||} in the a-hat column, also inner product using summation and subscript notation."). Logged only: nothing changes until the user asks.
  - Where: cell `23118f98`, `## Cheat sheet: three ways to say the same thing`, at the end of Module 0 (after Part 0.6's last Mastery Coin, before `## Proficiency check`). Columns: Idea, On paper, NumPy, Roblox Studio.
  - Unit vector row: "On paper" today is only $\hat{\mathbf{a}}$. Make it $\hat{\mathbf{a}} = \dfrac{\mathbf{a}}{\lVert \mathbf{a} \rVert}$, the formula Part 0.3 already shows (cell `9ec0d3e8`). The user wrote TeX's `\over`; the lessons write `\frac`, so keep `\frac` (or `\tfrac`/`\dfrac` for the table's line height).
  - Inner product row (decided, user 2026-12-08: "that table is excellent do it"): "On paper" becomes $\langle \mathbf{a}, \mathbf{b} \rangle = a_1 b_1 + a_2 b_2 + \dots + a_k b_k$, Part 0.4's subscript form (cell `inner-general`; subscripts indexed from 1, rule 2). "NumPy" keeps `np.dot(a, b)` and gets, under it, `a[0]*b[0] + a[1]*b[1] + ... + a[k-1]*b[k-1]`: indexed from 0 and with `*`, both right in code. The two forms side by side are the lesson of "Indexing from 0 or from 1". The Roblox column stays `a:Dot(b)`.
  - No $\sum$ (user, 2026-12-08: "Okay to not use summation symbol"). The user first asked for "a_0*b_0 + a_1*b_1....a_k*b_k" on paper; that was set aside because math subscripts index from 1 like entries (rule 2), $k$ entries counted from 0 end at $k - 1$, and the math is written without `*` (Part 0.4: "nothing goes between $a_1$ and $b_1$"). The 0-indexed form lives in the NumPy column instead.
  - A long row may need the table's columns to stay readable on the site and in Colab; check the rendered page. The teacher guide's matching section, if it has one, follows.
  - Status 2026-12-08: decided; ready to build (passed to the admath session).
  - Status 2026-12-09: built on jia (the session it was passed to ended with a reboot); `make check` passed. Left: look at the rendered table on the site and in Colab.
  - Done when: the unit-vector row shows $\hat{\mathbf{a}} = \mathbf{a} / \lVert \mathbf{a} \rVert$, the inner-product row shows the subscript form on paper and the 0-indexed code under `np.dot(a, b)`, and the rendered table stays readable on the site and in Colab.
- [ ] (212) Added 2026-12-11: the right-hand model's starting view (user, 2026-12-11: "queue up a change that the right-handed-axis should initially show a view from the (-x, +y, +z) octant looking at the origin (also the palm of the hand), this should also be the rendering of the picture for the static pdf.").
  - What: when (206)'s model first appears, its camera sits in the octant where x is negative and y and z are positive, say at a multiple of $(-1, 1, 1)$, looking at the origin, z up, so the kid sees the palm of the hand and all three positive axes. Dragging still turns it. The input's views ("iso", "top", ...) are kept as options; this one becomes the default.
  - The PDF still is drawn from the same viewpoint: with matplotlib 3D, azimuth 135 degrees and elevation about 35.26 degrees (the direction $(-1, 1, 1)$), or whatever (206) uses for the still, so the PDF and the first screen agree.
  - Check, before settling the camera: that the palm really faces that octant in both the point and the curl rule and for the left hand (whose y is flipped; its own default may need the mirrored octant, (-x, -y, +z), to show its palm), and that no axis label hides behind the hand.
  - The default, exactly (user, 2026-12-11: "that right handed, default starting view is "right handed rule, Point rule, 3d view should look from (-x,+y, +z) that's the octant where x takes on negative values."): right hand, point rule, the 3D view, with the camera where x is negative and y and z are positive. As merged (2026-12-11) the model opens from the +x side: the +x arrow points toward the viewer.
  - Fix in the same pass: today's still cuts off "y (other fingers)" at the right edge and writes "right thumb" over the z axis.
  - After (206) merges (its agent is building the model now). Touches `plot_tool`'s model function, its still, its tests, and the site test's screenshot if it checks the view.
  - Status 2026-12-13: built in fd757e6 (user, 2026-12-13: "build everything. we can use colored axic per CAD convention."). The 3D view is azimuth 135, elevation 35.26 degrees in the model and the still; the left hand's palm faces -y, so its 3D view is the mirrored octant (-x, -y, +z), checked in screenshots of all four rule-and-hand pairs. The still's labels fixed (thumb beside z, y not cut off, centered, "fingers curl" outside the arc). Axes x red, y green, z blue (the user's shades). Left: the user looks at the page and the PDF; "+x", the farthest label, renders small and pale in the model.
  - Done when: the model opens on the palm from (-x, +y, +z), the PDF's still shows the same view, and the user has looked at both.
- [ ] (214) Added 2026-12-12: open items the old main session carried in its own notes and listed in the migration notes (`migration.dump.md`, section 5; deleted 2026-12-12, in git history), as "Older open items carried from before"; this list had no entry for them. Its words, verbatim: "block back-to-back reuse in the assignments; the sub-section-0 hint wording; tighten the bank key's check cell; Open in Colab links; LICENSE wording ("analyse"); backups."
  - Each still needs its full text from the user before it is built (what "backups" covers, which hint, which Colab links). Split into its own id when it is.
  - Done when: each is its own item with the user's words, or dropped by the user.

- [ ] (216) Added 2026-12-14: a staircase of number kinds in every bank (user, 2026-12-14: "can you tell me if you have matrix multiplication questions that: 1.) have integer results, 2) has rational results, 3.) has rational with some radicals. I have a set of problems here that produce I (matrix inverse multiplication as practice), some produce upper triangular, lower triangular, banded matrices., matrix multiplication resulting in a matrix of 0's... (all using either integer, rationals, radicals, or polynomial with integer/rational/radical coeficcients). Problems should get harder and harder, not start with a 5x10x3 matrix multiplication of polymials with radicals and fractions in the coeficients. vectors with rationals, radicals, and polynomial entries should appear as early as vector addition/subtraction, show x*Array([1,2,3]) type, permute possibilities. So, generally extend problem sets so they increasingly requires student to be mroe meticulous. some exponential gymnastics is fine too. You may have to break this taks down, and do them per module").
  - Today (2026-12-14): only Module 0 has a bank. Module 5's book has about 139 products in code, whole-number entries (a few fractions in the text, no radicals); its gallery has products giving 1s on the diagonal, 0s below the diagonal and all 0s, all silent (the book never says identity, inverse or triangular); nothing banded. In Module 0, square roots and letters as entries appear from Part 0.0, fractions as entries from Part 0.3; polynomial arithmetic (combining 2x and 3x) is taught nowhere.
  - Open questions for the user: (a) exact arithmetic in Python: SymPy (`Rational`, `sqrt`, `symbols`, `Matrix`, `Array`; a new dependency, preinstalled in Colab) or the standard library's `Fraction` for rationals only; (b) answered 2026-12-14: school algebra is assumed (user: "assume the kid knows how to do fraction multiplication to fractions and variables, exponentiation and related arithematic rules, assume they can deal with square roots/cuberoots of numbers and work with polynomials combining like terms, distributing, factoring. Again, we can pile on these eleemnts up to advanced highschool algebra as we progress later into each problem bank."), so no book section is needed (`docs/COURSE_DESIGN.md`); (c) where the user's own set of problems is, and whether it is private (ideas only, credited, chapters 1 to 3 if it is The CAheius Matrix Problems).
  - Steps: (216.0) Module 0's bank: adding, subtracting and scaling with fractions, radicals and polynomial entries, `x * Array([1, 2, 3])`-style scaling, then lengths and inner products with radicals; a pilot of 6 to 8 problems in 0.2.0 for the user first. (216.1) to (216.4) Modules 1 to 4, when their banks exist. (216.5) Module 5's bank (new): products with whole, rational, radical and polynomial entries, results that are the identity (inverse practice, silent until named), upper and lower triangular, banded, all 0, growing in size slowly; Opus for this module (user, 2026-12-09).
  - Done when: every bank's sections climb the staircase, keys check answers exactly (never a float comparison for radicals), and the user has looked at each module's pilot.

- [ ] (217) Added 2026-12-14: later, tools for different units and scales (user, 2026-12-14: "later we will follow up with normalization, and other stats/ML approaches to deal with different units and scales. log/cube-root transform... many ideas available to address these can be added later once they're aware of units differences"). Queued only: after (215), where in the course to be decided with the user.

- [ ] (218) Added 2026-12-14: bag-of-words vectors and normalizing, in Mastery Coins (user, 2026-12-14: "Last night, we had this question, maybe one of the mastery coin in the part before normalization/norms it can introduce the BOW representation in a mastry coin, then ask a seires of questions about what happens if a middle schooler, a college kid and a Doctorate candidate wrote an article about...(some subject with easy exmaples I'll leave to your imagination, maybe zoology) first problem: the vectors are hard to compare because middle schooler writes a 500 word essay, college kids are required to write 5000 word essays and Doctorate candiate's paper is 100,000 words. All the numbers in all the vectors are different magnitude (maybe draw 3 abreviated vectors showing different magnitude of numbers for the same words), what do we do? can't add, can't subtract, phd *minus* middle_school vectors does not produce a sensible results--but clearly it feels like, we're so close.... so ask for brain storming. show 3 artistically rendered vector portions (where some intervals are fish words, and another interval are worm words, and another portion of the vectors are mamal words...), now we feel even clsoer want to do something to corresponding elements, right? But they're soo different !!  Then propose a few things: min-max normalization (so each has same min/max by scaling and addition), the "z-normalization" can be discussed since this is mastry coin. What about L2 normalization? In what cases is L1 normalization needed. (Amongst other ideas for normalization, this can be one of many examples to introduce the concept early). We can also use other distributions for normalizing power law versus exponential variable how they're normalized...").
  - Plan proposed to the user (2026-12-14): Part 0.2 (scaling; the part before norms), gold coins from M 0.2.12 on: (1) the bag-of-words vector, one slot per word of a fixed list grouped into fish, worm and mammal words, counted by hand from a tiny text; (2) three writers, 500, 5,000 and 100,000 words, a picture of the three abbreviated vectors with the groups shaded and named (color never the only signal); (3) why PhD minus middle school makes no sense, a **With a partner.** brainstorm and a Check yourself; (4) divide by the total word count (scaling: proportions, L1 normalizing, nothing past Part 0.2); (5) min-max (scale and shift to 0 to 1); (6) the z-score as a "Beyond the coins" (subtract the average, divide by the spread; the spread's square root is known since Part 0.0). Part 0.3, after length: L2 normalizing is the unit vector (rerun the three writers), and when L1 rather than L2 (parts of a whole against direction, the cosine of Part 0.5). Later with (217): power law against exponential counts and the log transform, as a Deep End or "Beyond the coins". Feed the bank's matching sections; the guide's key for every coin. The picture: a new kid-readable vecdraw function, `draw_word_counts` (rule 4).
  - Done when: the user has approved the plan, the coins, picture, guide keys and bank problems are in, and the user has looked at them.

- [ ] (219) Added 2026-12-14: other math inside linear algebra (user, 2026-12-14: "we're sitting at the lower end, but the interesting about LA is sometimes you can put an interesting thing like modulo math inside it, and get neat results.").
  - Ideas offered: check digits (UPC mod 10, ISBN-10 mod 11) as an inner product with a weight vector, and why swapping two digits is caught (Part 0.4); Lights Out and parity bits as vectors mod 2, pressing twice is never pressing (Module 1, Module 2); Hamming's parity checks find the flipped bit (later); the Hill cipher as a matrix product mod 26, decoding with a matrix that undoes it mod 26 (Module 5's gallery); clock and calendar vectors mod 12 and mod 7 (Part 0.2). Each problem cites its code in `docs/assumed-knowledge/skills.md` ("Assumes: K ≤ ..."); recorded in `docs/COURSE_DESIGN.md`, "Precision grows on purpose".
  - Done when: each module's bank carries a few such problems, starred where they lean high, and the user has looked at some.


- [ ] (220) Added 2026-12-14: a "Run all" warm-up for the predict magics (decided to queue 2026-12-14, user).
  - The problem: `%%your_turn` (`python/src/vecdraw/_predict.py`) takes the fingerprint of the first version it runs as "the original". A kid who edits the cell before its first run, or before a kernel restart (re-running the setup cell counts too, since `%reload_ext` starts fresh), makes the edited code the baseline. The cell then refuses once and shows the `;` tip on the next run. This was accepted on 2026-11-19 (Log entries for (36), (37): "Kept the first-run fingerprint").
  - The user's direction: an instruction in the notebooks, roughly: "If you don't see "Ready", please Run All Cells from the menu or toolbar. You can always Clear All, then Run All, to rerun the whole notebook." The wording can be shorter. The user's observation: `%guess_first` and `%%your_turn` need the same thing, one first run on the shipped code that shows nothing. Run all gives both that run; `%guess_first`'s "Make your guess first" message stays under the cell as the prompt.
  - What it needs first: a cell magic `%%guess_first` for plain prediction cells, which today would show their answers on Run all (a rough count: about 49 plain code cells right after a "guess" or "predict" prompt in Module 0, about 13 in Module 1, for example cell ids `081ff076`, `counting-guess`, `pizza-add`, `lambda-double`). It must run the cell silently on the first run (capture prints and pictures, for example with IPython's `capture_output`) and say "Make your guess first...", then show the output on the next run. It must not skip the cell: many of those cells define names that later cells use (`check-your-turn` already enforces "Run all never needs a name only a skipped cell makes" for `%%your_turn`). Builds (`VECDRAW_ALWAYS_RUN=1`) show everything. It needs tests, a `check-your-turn` rule for where it may appear, and AGENTS.md's Style ("Predict, then run", "use them only where they help") updated.
  - Also: in Module 3, `check_tool` raises in a kid's notebook until Part 3.3's tool is built, and Run all stops at the first error. Run all needs a way past that.
  - A simpler wording the user proposed (2026-12-14): always "clear all, then run all", with no "Ready" to look for, so nothing on screen can be stale. It must be the restart form, Colab's **Runtime > Restart session and run all** or Jupyter's **Kernel > Restart Kernel and Run All Cells**: clearing outputs alone keeps the kernel's memory, so every `%guess_first` would show its answer at once. With the restart, every `%guess_first` asks for a guess again; the user accepts that (2026-12-14). Its limit, shared by every Run all wording: once a kid has edited a `%%your_turn` cell, a restart and run all makes the edited code the baseline again, so that cell refuses once more (the `;` tip still gets past it). Only a shipped fingerprint (the alternative below) avoids that.
  - Open questions for the user: (1) where "Ready" is printed, the setup cell or a last cell (saved outputs stay on screen after a restart, so a visible "Ready" can be stale); (2) which cells get `%%guess_first` (it touches lesson wording, rule 1); (3) the instruction's wording and place (title cell or "About this notebook").
  - Alternative considered, not chosen: `make sync-setup` writes each `%%your_turn` cell's shipped fingerprint into the setup cell (for example `%your_turn_originals 0.2.0=3f9a12c4 ...`), checked by `check-setup`. It fixes `%%your_turn` only, with no lesson changes.
  - Done when: the user has decided the open questions, `%%guess_first` exists with tests, the chosen cells use it, the instruction is in the notebooks, and AGENTS.md matches.

- [ ] (221) Added 2026-12-15: the phone number example, expanded (user, 2026-12-15: "Yesterday while looking at part 0 with my child, we got talking about the phone number example. This one I think might be better to expand a little bit. Phone numbers can be stored as 10 digits, or a 10-dimensional vector. But there're some short falls to this representation, for one thing, if you added them, suddenly the vector is not a valid phone number any more. So here, we start thinking more about operating on vectors, the meanings, etc. the 3-3-4 segmentation that we normally see (123)456-7890 seems to suggest a 3-dimensional representation. Then give a list sample of prefix codes from california to east coast (and tell them this is going from west to east) and ask them if there're identifiable patterns in any numbers."; "you can use the word segment and segmentation when addressing the phone number string"; "Let's define the segmentation, and goto 3-vector, show the table, and "we" find out that we didnt' see any patterns. So then we go back to single digits, and list these populous cities and a few smaller town and area codes in a table, then give this explanation."; "then don't do you'll see later."; "But do talk up the point that we made a calculation on several components of the vector on many vectors and got useful info.").
  - Built 2026-12-15 (e3cdbcf) in Module 0, section 0.0.7, after `earns-the-name`: cells `phone-segments`, `phone-west-east`, `phone-digits`, `phone-patterns`, `phone-lesson`, with On paper, With a partner and Silly time bits, and guide 00's answers. Every area code checked against the original 1947 list; the middle-digit rule is documented, the "fewest clicks for the busiest places" story is told as a story. Numbers 555-01xx are fictional.
  - Left: a few problems in the bank's section 0.0.7 (segment another number, clicks for other 1947 codes, a single-digit pattern), key rows, `make assignments`.
  - Done when: the bank problems are in and the user has read the section.

- [ ] (231) Added 2026-12-28 (user: "There is a new and updated Caehius Matrix Problem Bank coming, so any augmentation and restructuring of problems should wait, in fact make then dependent and blocked by "integrate updated CAehius Matrix problem bank".").
  - When it arrives: compute its version (the SHA-256 method in `docs/research/2026-11-28-the-caheius-matrix-problems.md`), map its numbering to the old (the keys cite 291 ideas by number), update every credit and each key's version line, then do the blocked work.
  - Blocked on it: (216) the staircase of number kinds; (219) modular math inside linear algebra; the bank problems of (218) and (221); a correctness review of the Module 3 to 5 banks like the one of 2026-12-24; Module 5's four bank defaults (variants in the practice sections, fewer stars from 5.6, letter answers as text, gallery names only in the key).

### Problem Catalog

#### Exercise sets for every skill

- [ ] (185) **Problem generators that accompany the teacher's manual** (user, 2026-11-25: "Another reason for many exercises is that we're teaching small kids that may need review. So many of these exercises become tutorial sessions, but ultimately, themselves succeeding at an exercise set is how we win ... there should always be a set of fresh exercises after one set is used for tutorial (when the kid seeks help, they're helped and encouraged. but we iterate until a complete set is done.) One strategy is to brainstorm or write problem generators that accompany the teacher's manual... scratch up this idea and let's iterate"). The principle is in COURSE_DESIGN.md ("Fresh sets after tutoring"). Brainstorm, to iterate with the user:
  - **What a set is.** A short, complete set for one skill (say 6 to 10 problems), climbing the same staircase as the lesson's own set, with an answer key. Sets of one skill are parallel: same kinds, same difficulty, different numbers. A kid works set 0 with help, then set 1, 2, ... alone until one is all right.
  - **Set numbers as seeds.** Each set has a number (counting from 0, like everything else); the generator turns the number into the same problems every time, so a teacher can say "do set 7", print it, and find its key. Different numbers never repeat a problem.
  - **Friendly numbers by construction, not by luck.** Generators build problems backwards from clean answers: vectors with whole lengths (integer points on spheres: $[3, 4]$, $[2, 3, 6]$, $[1, 2, 2]$, $[7, 5, 5, 1]$, ...); orthogonal pairs off the axes (from a catalog, or by building one from the other); unit vectors with simple fractions; matrices whose products stay small; pairs that multiply to the 1s-on-the-diagonal matrix (built from integer matrices with determinant $\pm1$, so both have whole numbers); three-matrix products with a planned-looking result; radicals that cancel (the chat's prime-factorization idea). Each generator states the skills its problems need, so no set needs a skill not yet taught.
  - **Knobs.** Size (2D to 8D; 1-by-2 up to 3-by-3), how many come out 0, negatives or not, fractions or not, radicals or not: one knob per rung of the staircase.
  - **Where they show up.**
    - In the teacher guide: a cell per skill that prints set $n$ as a printable sheet (problems on one page, the key on another; LaTeX `bmatrix` for matrices, angle brackets for inner products), and "Check the key" tests a few sets.
    - In the student notebook: a "Fresh set" cell after each exercise set (a set number to change, the problems, blanks, and Python's check), so a kid in Colab can get set 1, 2, ... on their own.
    - Maybe a printable PDF of sets 0 to 9 per skill, made by the build (decide: published with the teacher site only, since it carries keys).
  - **Where the code lives.** A new package next to vecdraw and plot_tool in the same wheel (say `practice` or `problem_tool`), one module per skill named after the part (`practice.module0.part4`, `practice.module5.sectionA`), plain and commented like plot_tool, with tests in `python/tests/`: every set's answers are clean (whole or the planned fractions), sets do not repeat, the staircase order holds, set $n$ is the same every run. Not in vecdraw (rule 4: vecdraw is the drawing library kids read).
  - **Tracking the win.** A simple record a teacher or kid fills: skill, set number, helped or alone, all right or not. Paper first; maybe a cell later. "Done" for a skill is a set completed alone.
  - **First skills to cover:** the inner product (Module 0, Part 0.4: (182)), both routes and the angle (Part 0.5), lengths and unit vectors (Part 0.3), linear combinations (Module 1), the matrix product (Module 5: (174) sections A to D), the properties (section F).
  - **Grades of material** (user, 2026-11-25: "On the material gradation, we shall use these words: prodigy, genius, math user and math major."). Four named levels for exercises and sets (and maybe the lessons' harder sections). Decided 2026-11-25 (user: "those are easiest to hardest, alias 'math minor' with 'math user'"): the order, easiest to hardest, is **prodigy, genius, math user (also called math minor), math major**; the names flatter the young solver at the easy end and save "math major" for the hardest. What each level means (user, 2026-11-25): named after people in the history of mathematics. **Prodigy**: early understanding; the lowest level, problems a quick young mind gets once it has seen the idea. **Genius**: a more sustained meaning than prodigy, depth and determination; problems that need sustained thinking, attention and knowledge (the people who first figured the ideas out and made them clear). **Math user** (math minor): systematic mastery of the tools; applied mathematics, modeling a situation with the tools learned, sometimes in other subjects such as statistics. **Math major**: came later in history, people who specialized in mathematics, came to know everything there is to know and intend to advance the field; has components of creativity; the hardest problems, proofs and generalizations. Still to settle:  (which skills and how much help), and how they relate to the coins' bronze, silver and gold and to "Beyond the coins" and the Deep End (replace, map onto, or sit beside). Then an AGENTS.md Words row and a COURSE_DESIGN.md note.
  - To decide with the user: the package name; how a kid picks a fresh set (a number in a cell, or a button); whether keys ever appear in student notebooks (no, so far: Python's check prints the answer only after the kid's own); printable sheets in the teacher site; how many sets per skill to pre-print.
  - Status 2026-11-27: nothing built. The grades' order and meanings are settled (above); still open, decision 26: the package name, how a kid gets a fresh set, printable sheets, sets per skill, and how the grades map onto the coins. The user, 2026-11-27 (COURSE_DESIGN.md): harder problems need not be whole numbers, which widens what generators may make.

#### The exercise catalog

- [ ] (187) **The exercise catalog** (user, 2026-11-27: "instrument spaced repetition. The rough plan is to generate a large catalog of problems (based on what we have now, as well as a separate extensive collection of problems and solutions). The problems are cataloged from easy to hard/complex in a shallow hierarchy ... (something like theoretic group, then when LA is used in optimization, fluid dynamics, statistics.., what tools, organization, process, etc.) ... start a large project (with sub tasks) to initiate the exercise catalog. In it talk about documenting algorithms for generating problems."). Research behind it: `inputs/2026/11/27/`, updated by the Annotated Evidence Edition and two primers in `inputs/2026/11/29/`; use their catalog, `docs/research/2026-11-29-annotated-evidence-and-primers.md`, for every number and every judgment of strength (the 2026-11-27 catalog, `docs/research/2026-11-27-terse-texts-and-how-children-learn.md`, keeps the finding numbers and the original's 69 links). Builds on (185) (fresh sets, generators, grades) and COURSE_DESIGN.md ("Important skills are established patiently", "Fresh sets after tutoring", "Silent exercises"). Subtasks:
  - **What the research says** (use the 2026-11-29 edition: `docs/research/2026-11-29-annotated-evidence-and-primers.md`, which maps the 2026-11-27 findings F0 to F45 to its study ledger L1 to L20 with evidence tiers A to E; 7 findings corrected, 4 weakened, 1 strengthened). **Interleaving** is the one tier A finding, the only same-age classroom trial (F21, L1: grade 7, 61% vs 38% a month later, d = 0.83, about [0.64, 1.01] once clustering is counted; an author-made test, so expect less on independent tests), so practice drawn from the catalog should mix kinds after a skill's first pass, which pulls against the patient staircase's blocked practice ("Important skills are established patiently"): reconcile as blocked while learning, interleaved in review, which is also the trial's own condition (mix only kinds already taught one at a time); **retrieval practice** works (F3, L3, tier B: g = 0.51 against rereading, not the 0.61 first quoted; the IES guide rates quizzing strong, F4), **spacing** is rated only moderate by the IES guide (F6); **fading** worked steps as expertise grows (F14, L8, tier B/C, a narrative review) maps onto the grade ladder; Lithner's tags (F32, tier D as learning evidence, F33, tier C: imitative, small change, creative reasoning) could label every record; a difficulty helps only if the kid can get past it, and productive failure ends with teaching built on the kid's attempts (F9, F25), the case for (188.3)'s backing off. Tensions, both weaker than first thought: problem-solving before instruction came out slightly worse in grades 2 to 5 (F24, L9: g = −0.09, no CI, a between-study moderator confounded with topic and design, tier B/C), against COURSE_DESIGN.md's "problems first", and the overall 0.36 covers conceptual and transfer outcomes only (F23); self-explanation prompts attached to worked examples reduced their benefit in one meta-analysis (F12, L10, Barbieri 2023; an association across studies, not an experiment), which bears on Check yourself cells next to examples. Signaling was not significant at primary level or for math (F18, L6), so the catalog's visible structure and findable definitions rest on contiguity and retrieval, not on signaling. Expect 0.1 to 0.3 SD per strategy in realistic use (the edition's judgment, not a measurement). Neither edition says anything on scheduling algorithms or catalogs: (187.9)'s research and (188.0)'s choice must fill that. Check primary papers before quoting anything outside `docs/`.
  - [ ] (187.9) **Research for the problem catalog, coming from the user** (2026-11-27: "I'm going to bring in research for the problem catalog"). Comes first: when it lands in `inputs/`, catalog it like the 2026-11-27 document (a file in `docs/research/`: findings, recommendations, verified references, relevance to each subtask here), then revise (187.0) the hierarchy, (187.1) the record, (187.5) the generators and (187.6) grading in its light before anything is built. (Numbered 9 because 0 to 8 were already handed out; it runs first.)
  - [ ] (187.0) **The shallow hierarchy.** The user will show the taxonomy "soon": something like theory groups, then where linear algebra is used (optimization, fluid dynamics, statistics, machine learning, graphics, ...), then tools, organization and process. Within each node, problems run easy to hard and carry a grade (prodigy, genius, math user, math major). Write it down in one file once the user gives it.
  - [ ] (187.1) **The problem record.** One schema for every problem: a stable id (counting from 0, never reused, like the scratch ids); the statement (course notation, AGENTS.md Style); the solution and the answer; the skills it needs (prerequisites, by skill id) and the skill it practices; its place in the hierarchy; its grade; whether it is fixed or made by a generator (with the generator's name and parameters); smaller **scaffold problems** that lead up to it (for (188)'s backing off); whether it is silent (foreshadows without naming); its source and license (rule 10: credit, permissive only unless the user agrees); where it is used in the lessons (notebook and cell id). A file format to decide (YAML or JSON per node, or one per problem), in a new top-level folder, internal or published to decide (solutions must not reach student material).
  - [ ] (187.2) **The skill list.** The skills problems name as prerequisites and targets, from the lessons as built (the inner product, length and unit vectors, linear combinations, span, dependence, basis, the matrix product, ...), each with the lesson that teaches it; the skill graph is what keeps a problem from needing a skill not yet taught.
  - [ ] (187.3) **Harvest what we have.** Every exercise in the notebooks today (Mastery Coins, Check yourself cells, Your turns, Beyond the coins, Deep End problems, teacher guide 00's paper worksheet), turned into catalog records that point back to their cells; the answers from the teacher guides' keys.
  - [ ] (187.4) **The separate extensive collection.** The user's collection of problems and solutions: import it (format, cleaning, notation into the course's, licensing per source), place each problem in the hierarchy and grade it.
  - [ ] (187.5) **Document the algorithms that generate problems.** For each generator, a written algorithm before (or with) its code: what it builds, how it builds problems backwards from clean answers, its parameters (the knobs of (185)), what it guarantees (whole numbers, no repeats, the staircase), and why (a short argument). First ones: vectors with whole lengths (integer points on spheres, Pythagorean triples and quadruples); orthogonal integer pairs off the axes; unit vectors with simple fractions; inner products in 2D to 8D with a chosen share of zeros; matrix products with small entries; pairs that multiply to the matrix with 1s on its diagonal (integer matrices with determinant $\pm1$ from elementary steps); three-matrix products with a planned-looking result (from rows a matrix keeps on their line); radicals that cancel (prime factorization); dependent rows (silent). Where they live: a document per generator next to its code, tested.
  - [ ] (187.6) **Grading and calibration.** How a problem's grade and its place on the staircase are set at first (by hand, by the skills it needs, by size), and how kids' results later correct them ((188) collects the data).
  - [ ] (187.7) **Rendering.** From a record to a notebook exercise (a Check yourself cell with blanks and Python's check), a printable sheet with a separate key (LaTeX), and the form (188) shows.
  - [ ] (187.8) **Checks.** A tool in `tools/` with tests, run by `make check`: ids unique and stable, every solution verified by code where possible, skills and prerequisites exist, the hierarchy is complete, no answer key leaks into student material, sources and licenses present.

#### The CAheius Matrix Problems

- [ ] (189) **Rights, notices and the build of The CAheius Matrix Problems** (user, 2026-11-28: "First catalog the files and inject our copyright on all pages, make sure to render the latex ... to be sure it is right"). Catalog: `docs/research/2026-11-28-the-caheius-matrix-problems.md` (draft; sections 3 and 4 are worked out with the user). License (user, 2026-11-28): "I want to retain all rights for commercial and educational use. But scientists may use it to do research and cite it properly"; "That input was produced using a lot of token credits. I'd like to reserve commercial rights, also limit use by educational institutions except for research"; "let's call it CAehi.us Property License and apply to all inputs. The course work itself we can maintain prosperity 3.0 license for now, but frequently remind me that the more input we use, the more money we're giving away for free. frequently ask me about profit motive and how we're satisfying it. All input shall set the new CAehius Property License that maximally forbid other people from making money or preventing me from making money from this." So: `LICENSES/LicenseRef-CAehi-Property-1.0.md` (all rights reserved; no commercial use, no teaching use, no AI training, no derivatives, no competing, no claims against CAehi.us; non-commercial research with citation only; third-party problems stay their authors'), `tools/copyright.py` gives it to every file in `inputs/` (`%` comments in `.tex`; a folder `COPYRIGHT.md` for `.tsv` and `.pdf`), a footer on every PDF page, the PDFs rebuilt; every LaTeX document compiled and its problems reported, mechanical fixes only. Done by a background agent in a worktree.
  - Resolved 2026-11-28 (user: "let's move today's input to ... matrix_algebra_problems (and keep copyrights and all that)"; "that's a separate repo"; "Then delete today's inputs, change mentions of it to 'The CAheius Matrix Problems'"): moved, with its notices and the license as `LICENSE.md`, into a separate private repository, and deleted from `inputs/`; the history was rewritten (2026-11-29) so no unpushed commit contains it. The user then moved the collection into their private CAeHius repository, `math/the_caheius_matrix_problems/`. Scope from 2026-11-29: chapters 1 to 3 only, the rest awaits human inspection.
- [ ] (190) **Brainstorm: what the collection suggests for the modules** (user, 2026-11-28: "we want to be able to talk about future problems, give hints at, for example markov chains... the availability of compute really makes a lot of subjects very accessible even for little kids ... they can just write the program for it"; "probably don't rush into shallow integration. We can add problems to our problems gradually as we figure out what works and what doesn't"; "Let's not rush too much into integrating the problems. I expect it to be progressive. At best, brainstorm what to include for existing and forthcoming parts."). Ideas only, our own problems at a 5th grader's size; the collection's numbers are references (chapters 1 to 3 only, see Scope). Kinds: **P** a pointer or preview ("This leads to", a teacher note), **C** a compute-first experiment, **X** an exercise idea for a set or the Deep End.
  - **Scope, 2026-11-29** (user: "the main problem is the CAheius Matrix Problem collection still needs human inspection, we haven't read over the thousands of pages yet. But I am pretty confident the basic Linear Algebra chapters are fine (chapters 1-3). We can talk about those chapters and avoid mentioning other chapters for now"). References below are the book's own numbers (chapter.part.section.problem), chapters 1 to 3 only; an idea without a number is our own (a classical idea), not drawn from the collection.
  - Module 0 (vectors, length, inner product): C, **darts for pi**: random points in a square, count those with length less than 1 (the user's example; our own). X, a shopping bill or a recipe's cost as an inner product of amounts and prices (our own). X, the average as an inner product with $[\frac{1}{3}, \frac{1}{3}, \frac{1}{3}]$ (1.3.2.5, mean, median and the centroid). P, likes and taste vectors: cosine similarity is how recommenders compare people (with the random cosines, Deep End; our own).
  - Module 1 (linear combinations, solving for weights): X, mixing two juices or paints to hit a target mix (our own). X, Lights Out on a tiny board: pressing buttons adds vectors where 1 + 1 = 0 (our own; Deep End). P, the rover's weights are a system of equations: Module 6.
  - Module 2 (span): X, which colors two or three lights can make, and what a color-blind eye sees: a 2D span inside 3D color (our own, next to Deep 3's light mixing). X, which spots a chess knight's moves can reach (span with whole-number weights; a pointer only; our own).
  - Module 3 (dependence, round trips): X, **loops of cables are round trips**: a set of links is independent exactly when it has no loop (1.1.2.20, cables without loops); the Null Virus story fits. X, is one food redundant (1.1.2.13): one meal's nutrients a combination of the others.
  - Module 4 (basis, coordinates): X, two tile grids in a game (square and slanted): the same spot has two addresses (our own). P, polynomials are vectors too (1.1.2.8, a shifted basis; Deep End).
  - Module 5 (the product): X, **Markov chains in rows**: a weather or board-game row of chances times a matrix, again and again; probabilists write rows too, so our convention is theirs (3.1.1.14, migration matrices). C, run it 1,000 steps and watch the row settle. X, counting routes: entries of $A^2$ for a small road map count two-step trips (our own). X, rotating a game sprite with a 2-by-2 matrix (1.1.4.12, 1.1.4.3) and with three shears (1.1.4.13, a pointer). X, a secret code: multiply letters by a matrix (our own; decoding waits for the inverse). C, repeated multiplication finds the direction that "stays on its line" (power iteration, a silent exercise; our own).
  - Module 6 (solving $\mathbf{w}A = \mathbf{b}$): X, **traffic around a block** (1.1.1.31, 1.1.3.8): cars in equal cars out at each corner. X, **tomography in miniature** (1.3.2.19): find hidden pixel numbers from their row and column sums, sometimes one answer, sometimes many. X, zero, one or infinitely many solutions, never two (1.1.1.1). X, a magic square's missing numbers (1.1.2.27).
  - Module 7 (Gaussian elimination): C, time elimination on bigger and bigger systems and see the cost grow like $n^3$ (our own). X, solve Lights Out by elimination (our own). P, LU is elimination written down (2.1.1).
  - Module 8 (the inverse): X, decode the secret message (our own). X, turn the sprite back: the inverse of a rotation (1.1.4.12).
  - Module 9 (orthogonality): X, **shadows**: a shape's shadow is a projection, straight down or slanted (1.3.1.15). C, the best line through noisy points (least squares) by trying and by projecting (1.3.2). P, music as sums of waves (Fourier as projection, 1.3.1.19).
  - Module 10 (subspaces): X, the space of magic squares and its dimension (3.1.1.37). X, the four subspaces of small matrices, with pictures (1.1.3). P, an error-correcting code whose valid words form a null space (our own).
  - Module 11 (factorization): P, LU (2.1.1), QR by Gram-Schmidt (2.1.2), the spectral theorem (2.2.2); C, compress a picture with the SVD and watch it come back (2.2.3).
  - Across modules: chapters 1 to 3 follow the order after Module 5 (1.1.1 elimination at stages 1 to 3, 1.1.3 subspaces at 3 to 6, 1.3.1 orthogonality at 3 to 6, then the factorizations of chapter 2); eigenvalues (1.2.2, 2.2) come late, so decide where eigenvectors get their own module (question 4 of the next-sections list).
  - Profit (the user's standing request): the ideas above are classical and public; the collection's own value (its selection, organization, stage tags, solutions) stays in its private repository and is used only as an internal map.
  - Next: the user picks what to try first; each pick becomes a small item in its module's package.

### FOE

- [ ] (188) **The Fountain of Exercises, "foe"** (user, 2026-11-27: "start a new scratch task to implement the 'Fountain of Exercises' (foe! how apropos). This is to start as spaced repetition recommending problems from catalogs, and it will eventually evolve into more personalized exercises assignment that can back off and give inspiring smaller exercises to help student solve a larger problem."). Depends on (187)'s records and skills. Stages:
  - [ ] (188.0) **Spaced repetition first.** Recommend problems from the catalog: due reviews of skills already learned, mixed (interleaved) with new problems whose prerequisites are mastered. Choose and document a scheduling algorithm (Leitner boxes, SM-2, or FSRS; weigh them against `docs/research/2026-11-29-annotated-evidence-and-primers.md`, which, like the 2026-11-27 report, gives no intervals or algorithm) and its parameters for 10-year-olds; a skill is "won" when a fresh set is done alone ((185), COURSE_DESIGN.md).
  - [ ] (188.1) **The learner's record.** What is kept per kid: problem id, date, right or not, helped or alone, time taken maybe. **Privacy first**: these are children; keep the record on the family's own machine or Drive, never in an outside service, no names needed (a nickname or a number), and say so plainly; check COPPA-style rules before anything leaves the device (AGENTS.md rule 6 for anything published).
  - [ ] (188.2) **Where it runs.** A Python package in the wheel (name: `foe`?) with a notebook interface (`foe.next()` shows a problem with blanks and a check; `foe.done()` records it), usable in Colab and locally; maybe a teacher view of a kid's progress. Tests.
  - [ ] (188.3) **Backing off.** When a kid is stuck on a larger problem, offer smaller, inspiring problems that lead up to it (the catalog's scaffold links, (187.1)), then come back to the larger one.
  - [ ] (188.4) **Personalizing.** Later: pick problems by the kid's history (weak skills, pace, interests such as games or Roblox), and the grade ladder (prodigy to math major).
  - [ ] (188.5) **Measuring.** Whether it helps: retention after days and weeks, sets completed alone; feeds (187.6)'s calibration. Design and judge it with the 2026-11-29 primers (`docs/research/2026-11-29-annotated-evidence-and-primers.md`, section 3): measure after a delay and on fresh items, not the practiced ones; log time on task; with one family or class, each kid is their own control (some skills on one schedule, some on another, counterbalanced), and such a within-kid effect is not comparable with classroom effect sizes; kids taught together are a cluster, not independent; track every kid who started; a kid's "I get it" is not a measured gain; and expect small effects (0.2 SD on an independent test is large by field benchmarks).
  - To decide with the user: the scheduling algorithm, where the learner's record lives, the package name, whether kids use it in Colab only or also offline, what a teacher sees.

# Log

## Named theorems; (163) and decision 3 settled; bank problems stand on their own
*2026-12-29*

User: A 0.3.1.8 "mentions a "theorem 0" which caused confusion, we need to find a way to improve the readability of the problems."; "Can we give them short names "ordering of lp-norms" if they don't have normal names? and the bolded name can be searched for "Theorem: ordering of lp-norms""; "if it's a identifiable/searcheable theorem, it should say "Theroem: such and such" when referring to it"; "yes, you'd use "Theorem: The Triangle Inequality(for vector addition)"". Module 0's theorems are named, never numbered (`docs/conventions.md`, "Named theorems"); every mention uses the name. Deep 7 names the triangle inequality (decision 3 and (163) settled: named in Deep 7; coins M 0.2.11 and M 0.3.10 stay silent). Bank rule 6: no problem leans on a label only the book gives (`check-problem-bank`); 13 problems rewritten.



## Housekeeping; (231) added; star shares settled; (215), (222), (227) to (230) done
*2026-12-28*

User, 2026-12-28: "Clear housekeeping items." (231) added and made the blocker of every augmentation and restructuring of problems. Settled: "re 8) no, remember that stars should have roughly standard meaning across each chapter": the star shares above 30% in Modules 1 (35%) and 3 (39%) stay, stars mean the same amount of extra work in every chapter. "re 6) maybe don't use the word span per our convention": Module 2's Part 2.2 Silly time now asks "Where can each one reach?" (the word span only after "The name for this"). "Analyze please, not analyse": already so in the CAehi.us Property License since 59e99c8; only quotes and others' texts keep "analyse". Done items moved here:

- [x] (215) Added 2026-12-14: units and precision problems in the early bank (user, 2026-12-14, on P 0.0.0.6's "2 pairs of shoes" in a slot for shoes: "very good. testing precision, insisting on precision is important, gradually growing a student who can consider more and more complete aspects of each problem from all perspectives, while being very precise at each. This is a good thing, we want to make sure to document we want these."; then: "These units related questions is important, let's have a few more of them in the bank especially in this early section, to alert the learner the units is an issue.").
  - P 0.0.0.6's trap was an accident (its key said 2); fixed 2026-12-14 to 4 shoes with a Notes line, and the principle is in `docs/COURSE_DESIGN.md`, "Precision grows on purpose", and AGENTS.md's bank rules.
  - What: a few new problems per early section of Module 0's bank (0.0.0 to 0.0.8 first, then 0.1 and 0.2), appended after each section's last id: a slot in one unit and a number in another, pairs and dozens, minutes and hours, two vectors whose slots use different units so adding them is wrong until converted, a sum whose units do not match; each fair (everything is in the words), each named in the key's Notes ("A precision trap on purpose: ..."), staying within 36 per section; then `make assignments`.
  - Done when: the early sections each carry a few units problems with keys that check them, and the user has looked at some.

- [x] (222) Added 2026-12-15: almost dependent vectors and the statistician's linear models (user, 2026-12-15: "please add a tad around linear-dependence part. One thing I've always been confused about was the strict linear-independence requirement of linear algebra, and the rather loose linear models of statistics, where you can very happily say that data fits linear model, even tho there are deviations everywhere and even some outliers. Give some examples of almost-linear-independent vectors. Maybe show some examples with statisticaly linear relationships that are not linearly independent. (the thing that comes to mind is zipcodes and lat/lon, but give a few that make sense and is accessible to kids)"; then: "praise on their sense of linear relations... But say that this math is more strict than that, that they have to be exactly linearly dependent to be called that.").
  - Plan: a "Beyond the coins" after Module 3's dependence part. Exact dependence (lengths in inches and centimeters, dollars and cents); almost dependence from data (five classmates' heights and arm spans; foot length and shoe size; cricket chirps and temperature; pages and weight of books); praise the kids' sense that they "go together", then say plainly that linear algebra is stricter: dependent only when exactly a combination; the angle (Part 0.5's normalized inner product) measures how nearly; correlation is that cosine after subtracting each vector's average; the ZIP code's first digit grows from east to west, a pattern that is not even linear (a nod to the phone section). Guide notes and answers.
  - Done when: the section is in Module 3 with its guide notes, and the user has read it.

- [x] (227) Added 2026-12-27 (user): "Part 0.0 the example involving / ``` / print(2 * (a + b)) / print(2 * a + 2 * b) / ``` / it didn't define a,b any where nearby? not until M0.2.9 / Please check for this problem in the entire notebook."
  - The cell is `18f6701d` in Part 0.2 ("Does this look familiar?", the distributive rule), not Part 0.0; `a` and `b` were last set many cells before. Fix: each code cell that uses a vector defines it in the cell or in a cell close above it, in the same section; check all of Module 0 (report the other modules).
  - Done when: no Module 0 code cell leans on a name set in an earlier section or far above, the guide's key still passes, `make check` passes.

- [x] (228) Added 2026-12-27 (user: "I'd like sub-parts to be visible and clickable in the lhs panel in the webview.").
  - The left table of contents lists the `###` sections, but Quarto collapses them under the Part being read. Show them all (`toc-expand`), site only.

- [x] (229) Added 2026-12-27 (user: "In fact, it would be nice to show how much there is left in a section. as well as in exercises it would be nice to get a hint as to number of problems.").
  - Site only, a script: the section being read shows how much of it is left; Mastery Coins headings and the bank's and assignments' sections show how many problems they hold, in the heading and in the table of contents.

- [x] (230) Added 2026-12-27 (user: "I noticed that the "scroll bumper" that we talked about hasn't been implemented. The idea had been to, for the webbook, insert a hidden frame, 100% wide, whereby when the mouse enters that area, that it captures the mouse and scrolls several pages before the inner page is exhausted and the scroll is passed to the outter page. This area can even have a distinct color, or pattern or even text inside counding down to when the outter page starts scrolling again.").
  - (225) built an invisible hold of fast wheel scrolls only, so it went unnoticed. Replace it: before each Part (`##`) and each Mastery Coins heading, a full-width band with its own scroll, several pages tall inside, with a pattern and a countdown; the browser hands the wheel back to the page when the band's inside is used up. Site only; notebooks and PDF unchanged.

## Decision: crediting The CAehius Math Problem Bank
*2026-12-24* decided

User: "You may creadit the The Caehius Math Problem Bank as such, without giving a specific hyperlink."; then: "I believe most problems are made under fair use of public problem sets as well as based on our course." This settles (223)'s open question on crediting `/yolo/linear_algebra_problems.tex`. Each bank key's top now says the problems not credited to The CAheius Matrix Problems are our own, built on the book and on ideas common to public problem sets, with some ideas also from The CAehius Math Problem Bank, named without a link. The problems are not traced one by one. AGENTS.md's bank rules record it. The name's spelling, corrected by the user: "It's only slightly mispelled, "CAehius" just capitalization": The CAehius Math Problem Bank.

Then: "Let's, for our sake, record the tex file's sha256 hash as a version for the document." The copy used for the banks (49841 bytes, last changed 2026-12-15) has SHA-256 `b896cd056a10c818df7f502f0d98160911a6e80241a19ee6bbbcbfe64255e9bc`, recorded in `docs/research/2026-11-28-the-caheius-matrix-problems.md` (internal; not in the public keys).

Then the name and the version settled: the early edition and the full book "are meant to be same... "The CAheius Matrix Math Problem Bank.""; spelling "CAehius", then "you can use domain name style, we do owm the domain caehi.us" (chosen: domain style). So: **The CAehi.us Matrix Math Problem Bank**, replacing "The CAheius Matrix Problems" in the keys (291 per-problem credits), AGENTS.md and the research note (dated specs and this Log keep the old name). Each key's top: "Ideas from The CAehi.us Matrix Math Problem Bank v <SHA-256>: N problems built on K of its problems (...)", the user's "Refer to the CAehius Problem Bank v [PASTE THE SHA HERE]". The version hashes the full book (every .tex and .tsv, sorted), `11ed8551...45a7`, since the cited numbers are the book's; the method is in the research note. Left for the user: the Property License's example citation still names "The CAheius Matrix Problems" (a license text: ask first).

## (224), (225), (226) added and done: section signs, gold coins, a speed bump, faster builds
*2026-12-16* done

(224) User: "please find a picture or a symbol that we can include at begining of each section like a large Section symbol that is 2x-3x as high as rest of the normal text appearing especially notciable perhaps a strange deep hue close to black so it stands out." and "I find that even myself, I tend to use mouse scroll and blast past sections... There needs to be this eye catching thing that grabs user's attention. Maybe a gold coin image in front of mastry coins." Done in 92ebcac: on the site, a section sign 2.6 times the text in deep aubergine (#2A0B3F) before every ## and ### heading, and our own gold-coin SVG before each Mastery Coins heading.
(225) User: "There's a trick webpages use. It embeds some kind of scrollable iframe ..." then, after a gentler alternative was offered: "I don't agree, it's a speed bump. if they really need to scroll, they can simply move the mouse out of the scrolling speed bump. Can we try that for the webpage version, but keep notebook/pdf normal ?" Done in 92ebcac: site-speedbump.html holds a fast wheel scroll at each section for a few notches; slow scrolls, keys, the scroll bar, touch, the pointer off the text column and "reduce motion" are never held. Notebooks and PDFs unchanged.
(226) User: "It's okay to slighly parallelize the chapter builds if that's possible." Done in f2c1e7d: run_notebooks.py runs four notebooks at a time (NOTEBOOK_JOBS); the full make check took 16 minutes instead of over 20. Quarto's render is still one page at a time.

## (223) done: a problem bank for every module; v0.7
*2026-12-16* done

User, 2026-12-15: "No, let's start with a good solid foundation of problems, many exercises for each type of problem, many variants please. make a good problem set." Every module now has a bank, a key and assignments: 1911 problems, 85 assignments, built by one agent per module (Module 5 on Opus) from the book's sections and ideas from The CAheius Matrix Problems chapters 1 to 3. The user asked for a version bump with the push: v0.7.

## (220) queued: a Run all warm-up for the predict magics
*2026-12-14* added

The user wants an instruction in the notebooks, "If you don't see Ready, please Run All Cells", so that `%%your_turn` takes its first-run fingerprint from the shipped code. `%guess_first` needs the same first run. Plain prediction cells would need a new `%%guess_first` magic that runs them silently, so that Run all shows no answers. Queued as (220), with three open questions for the user; nothing is built.

## (207), (208), (209), (211), (213) done
*2026-12-13* done

User, 2026-12-13: "build everything", then "Let's keep working until all my editorial feedbacks have been integrated please." (209): gold coin M 0.0.10 on a list's index, count, sort and reverse, six bank problems, the assignments. (211): the wide column for code and output with prose at a reading width, smaller high-contrast code; no output scrolls sideways on the student site. (213): a "Skip the setup" link to an anchor before the first section. (207): slot-name lists stand vertical in Module 0, the bank and its key (101 lists), and `check-columns` fails on a new sideways one. (208): 30 displays whose sentence ran through `\text{}` now keep the clause in the text; `check-columns` warns on long `\text{}`. The user looks at (211)'s pages and (212)'s model.

## (212) built; decision 31 settled: CAD-colored axes in the hand model
*2026-12-13* decided

User, 2026-12-13: "build everything. we can use colored axic per CAD convention." Decision 31 (the hand model's axes, ink-black or the original's red, green and blue) is settled: x red, y green, z blue, the user's own shades from their original (#E24B4A, #2F9A3E, #378ADD), names still written; AGENTS.md's Color section records it, and `right_hand_rule()`'s axes stay ink for now. (212) built in fd757e6: the model and its PDF still open on the palm from (-x, +y, +z) (the left hand from (-x, -y, +z)); it waits on the user's look. (209) is being built by a subagent.

## Migration to the new machine absorbed; (214) and decision 31 added
*2026-12-12* done

The main session moved to a new machine through git. `migration.dump.md` was worked down section by section and deleted: its memories and ways of working went into the new session's own memory, its lessons learned into AGENTS.md's Gotchas, and two things this list did not hold yet came here: decision 31 (the hand model's axis colors) and (214) (older open items in the old session's words). `make setup` and `make check` work on the new machine: its `.venv` needs Python 3.13 or newer, the browser tests run on Chrome for Testing's `chrome-headless-shell` (`CHROME_PATH`), and OpenBLAS keeps to one thread. Still waiting on the user: (212) to build, decision 31, (209), and the full text of (214)'s items.

## (206) and (210) done: the 3D hand in Part 0.1; unit vectors as a bold 1 with the vector below
*2026-12-11* done

(206): the user's three.js hand is in Part 0.1, with three.js shipped in the package (no CDN). (210): Module 0, its guide, bank and key write $\mathbf{1}_{\mathbf{a}}$ for the unit vector of $\mathbf{a}$; `check-latex` keeps hats out. The PDF footer's version now sits beside the page number. A network drop failed three site tests (KaTeX from its CDN) during one full check; they passed when rerun. Still waiting on the user: push (no), (212) to build, the hand's axis colors, and whether to drop the deleted still from the unpushed history.

## (213) queued: a link past the setup
*2026-12-11* added

The user wants a link near the top of most pages that jumps past the setup block to the Warm-up or Part m.0. Queued as (213), written by `sync_setup.py` like the chapter strip; Colab's handling of in-notebook links is to be tested.

## (212) queued: the right-hand model opens on the palm from (-x, +y, +z)
*2026-12-11* added

The user wants (206)'s model to start with the camera in the (-x, +y, +z) octant looking at the origin, facing the palm, and the PDF still drawn from the same view. Queued until (206) merges.

## (210) answered; (211) queued: a wider page
*2026-12-11* decided | added

(210): the bold 1, `\mathbf{1}_{\mathbf{a}}`; Part 0.3 says physics books and many others write the hat and this book writes the 1; no clash sentence in the lesson (a bare bold 1 is the all-ones vector elsewhere; ours always has a subscript), a line in the guide; code names `unit_a`. (211): the user finds the site's pages too narrow (output overflows); a wider column, smaller code font and higher-contrast code colors, queued at the user's word; a first try was reverted.

## (209) and (210) planned: list methods in a coin; unit vectors as a 1 with the vector below
*2026-12-11* added

The user asked for a coin on a list's `index()`, `count()`, `sort()` and `reverse()` in Module 0's indexing section (209; lists, since NumPy arrays have no `index` or `count`), and for unit vectors written as a special 1 with the vector as subscript, $\mathbb{1}_{\mathbf{a}}$, instead of $\hat{\mathbf{a}}$, in every module and picture (210; seen as the "a_hat" label in Part 0.3's picture). (210) waits on four questions: what the lesson says other books write, the clashes with the all-ones vector and the indicator, the glyph, and code names.

## (208) queued: sentences split across display math; A 0.0.1.5 fixed
*2026-12-11* added | done

The user saw "number 0" in prose and "number 1", "number 2" in `\text{}` inside the display (A 0.0.1.5). P 0.0.0.12 and P 0.0.7.5 now label each column with an underbrace; the rest of the bank's split sentences are queued as (208). (207) gains the user's later idea: name slots with `np.array(["goldfish", ...])` once a section has taught NumPy.

## (207) queued: slot-name lists written sideways in prose
*2026-12-11* added

The user asked whether P 0.0.0.0's "[goldfish, snails, plants]" should stand vertically. Yes, by the slot-name rule in `docs/conventions.md`; 93 such lists in plain prose (Module 0, its bank and key) escaped the column switch, since `check-columns` reads only math. Queued as (207), with a prose check to add; nothing changed yet.

## (206) answered: relicense the model, keep its y flip, no PNG, vendor three.js
*2026-12-11* decided

The user's answers to (206)'s four questions: the model's code may move into `plot_tool` and the lesson under their licenses; the model is correct (its left hand flips y; `right_hand_rule()`'s flipped set keeps z); the PNG still was deleted by the user (the commit that added it, b9a2b4e, still holds it until jia's unpushed history is rewritten or pushed); three.js is vendored into the package.

## (206) planned: the user's animated right-hand model in Part 0.1
*2026-12-11* added

The user added `inputs/2026/12/11/right_hand_rule.py`, its demo notebook and a still (`right_hand_rule_corrected.png`): a three.js hand on the axes, point and curl rules, right and left hands. Committed with the CAehi.us Property License; `tools/copyright.py` now covers pictures in `inputs/` with the folder's COPYRIGHT.md and gives a notebook in `inputs/` the Property License in its title and footer lines (it gave every notebook the lessons' CC line). (206) plans the model for the notebook and the site, with four questions for the user first.

## (199), (200), (201), (203), (204) done; (198) built for the site and PDFs
*2026-12-11* done

Part 0.1 and the digit, by a Sonnet agent: the digit's bars are indices 0 to 6 (`draw_digit`, Module 0, guide, bank); `pq-move` calls q − p element-wise subtraction; the copy of q − p at p is labeled "p + (q - p)" with "p +" in a dash-dot box (`label_prefix` in `draw_vector` and `draw_arrow`); five red copies of the move, one tip to tail; "Add with care." and Check yourself [0, 1, 2] after the house plus school picture, with bank problems P 0.1.1.26 to 31 (501 problems). The main session changed the last two "Python starts counting at 0" to "indexes from 0". The version number shows as v0.6.N in every site and PDF footer (another Sonnet agent). jia not pushed (user, 2026-12-10).

## (195) done; `make check-columns` keeps vectors columns; (198) to (204) go ahead
*2026-12-10* done | decided

`tools/columnize.py` now finds letter, `\dots` and unit vectors, knows intervals by their words, exempts Check yourself ids, writes tall `\left\lVert` bars and leaves the rows of a matrix or table alone; `make check-columns` (`--check`) runs in `make check`, with the allow marker `<!-- check-columns: rows on purpose -->` (Sonnet agent). Its one finding, P 0.1.1.18's "slots are $[x, y, z]$", now says "$x$, $y$ and $z$, top to bottom". With it (194)'s "Done when" is met. (195) is done: the last "counting from 0", in `plot_tool`'s robot picture, became "indexed from 0" (e2215e2). Decided by the user: build the Part 0.1 items (199), (200), (201), (203) and (204) ("Build all five"); build (198) with the proposed design, starting at v0.6.0 for the column switch; don't push jia yet.

## (194) done: every module, guide, bank and assignment writes vectors as columns; (202) the right-hand rule
*2026-12-09* done

The user read the Module 0 pilot ("the conversion to vertical column vectors looks quite nice. Let's convert all modules.") and chose Sonnet agents for every package but Module 5, Opus for Module 5 ("it requires more advanced thinking and interact with me as you need it"). `docs/conventions.md` gained what the pilot taught (531844e). Packages, each in its own worktree, cherry-picked onto jia after a full `make check`: Modules 1 to 4 and their guides; Module 0's problem bank and key (the assignments regenerated); the explorer ("Copy as NumPy" gives one flat array per vector, always) and vecdraw's docstrings ("indexed from 1"); Module 5's rework. Module 5, the user's answers to the agent's proposal: `draw_product` reads a flat right factor as a column and names it in bold; a row times a column is `np.dot`, a column times a row `np.outer`, shapes from `numpy_shape`; the snake keeps its matrix and gets new test vectors ([1, 2], [1, -1], [1, 0]), its three matrices multiply as P D Q, Deep 1 says "compute QP first"; titles 5.0 "A column vector is an $n$-by-1 matrix", 5.2 "A matrix times a vector", 5.3 "A matrix times a wider vector (that is, a matrix)"; Part 5.0's cells reordered and Check yourself [5, 0, 1] asks for the rows and columns of $\mathbf{k}$ and $\mathbf{k}^\top$ (main session's calls, for the user to read). After the merges `tools/columnize.py` reports only Check yourself ids and two intervals anywhere. A word-by-word comparison of every converted cell found one garbled sentence (P 0.1.1.18, from the bank agent's script), fixed. (202): the right-hand rule after "Which slot is up?" in Part 0.1, `plot_tool`'s `right_hand_rule()` (ours, Roblox's, a flipped set), gold coin M 0.1.10, six bank problems P 0.1.1.20 to 25; Roblox's handedness from its CFrame and Vector3 docs; no hand drawing (none found under a license we can use). Left for later: `explore_angles(M)` takes a matrix's rows as its vectors (say so, or take columns); `columnize.py` misses letter vectors and turns a table's rows into columns; a `check-columns` in strict mode (plan, merge step 4).

- [x] (202) Added 2026-12-08: the right-hand rule in Part 0.1 (user, 2026-12-08: "add an example or mastery coin in the sections following "One list of numbers, two ways to read it" showing that both math book and roblox coordinates are right-handed coordinate system in the order of letters or index 0,1,2, and x,y,z the right hand fingers go from x to y then thumb points to z. Show a picture of a hand/applying right-handed rule on the axis if you can, then show an axis that's left handed."). Logged only: nothing is built until the user asks.
  - Where: after `### One list of numbers, two ways to read it` (cell `two-readings`), most naturally right after **Which slot is up?** (cells `which-slot-is-up`, `which-slot-is-up-picture`, `which-slot-is-up-talk`), where the z-up and y-up pictures already sit side by side. Or as a Mastery Coin in `### Mastery Coins 0.1`.
  - What it says: take the axes in the order of their letters, x, y, z, which is the order of the indices 0, 1, 2 (and of the entries 1, 2, 3). Curl the fingers of your right hand from x toward y; the thumb points along z. That works both for the course's axes (z up) and for Roblox Studio's (y up), so both are **right-handed**. Then a set of axes where the thumb points the other way, a **left-handed** one, which the right hand cannot match (the left hand can).
  - Pictures (user, 2026-12-08: "you can download a picture or generate some if you need, whatever works"): the right-hand rule drawn on the axes (a curled arrow from x to y and a thumb arrow along z, perhaps in `plot_tool`, turnable), a drawing of a hand if one can be made or borrowed (rule 10: an openly licensed drawing, with its credit; Wikimedia's right-hand rule drawings are often CC BY-SA, copyleft, so ask before using one), and a left-handed set beside it.
  - Fits the lesson's style: a **Stand up.** ("make the rule with your right hand, then try it with your left") is allowed here (Module 0, 3D), and a Check yourself question can ask which of two pictured sets is right-handed. Feed the bank too (rule "Keep feeding the bank"): problems in section 0.1.1 that ask whether a set of axes is right- or left-handed, then `make assignments`.
  - Check before building: Roblox's coordinate system is right-handed (y up, and the camera looks along -z); confirm it in Roblox's documentation, and check that `plot_tool`'s `which_way_is_up` draws its y-up picture right-handed too, so the two pictures agree with the new text.
  - Done when: Part 0.1 shows both systems are right-handed with a picture of the rule and a left-handed counterexample, the guide has its answers and notes, and the bank has problems on it.
- [x] (194) Added 2026-12-08: the switch to column vectors (user, 2026-12-08: a vector is a column, from Module 0 on, reversing decision 0). Design: `docs/superpowers/specs/2026-12-08-column-vectors-design.md` (its last sections supersede earlier items); plan: `docs/superpowers/plans/2026-12-08-column-vectors.md`; conventions: `docs/conventions.md`; work list per notebook: `tools/columnize.py`. Each package changes notation only (rule 1), in its own worktree from jia, and leaves AGENTS.md, `docs/conventions.md` and this list to the main session.
  - Status 2026-12-08: Task 0 built in a worktree (conventions moved to `docs/conventions.md`, rule 2, the maintainer's manual, the tools' "indexed from 0", `tools/columnize.py`); waits for review and the fast-forward.
  - [ ] (194.0) **P0, the Module 0 pilot**: `00_vectors_and_inner_product.ipynb`, `00_teacher_guide.ipynb`. Part 0.0's row and column wording turned around; a "Remember..." box (a flat array is a column); the illustrating inner products of Part 0.4 with boxed pairs; the 3D "which way is up" text; the indexing section and its memory hook ((195)); the Part 0.4 note on other books gains the transpose spelling. Then the gate: the user reads Module 0 on the site, in the PDF and in Colab before the other packages start.
  - [ ] (194.1) **P1, Module 1** and its guide: the system of equations written with column vectors; Deep 0's `np.column_stack` cells now match the text.
  - [ ] (194.2) **P2, Module 2** and its guide: notation only; the span pictures are code and stay.
  - [ ] (194.3) **P3, Module 3** and its guide: Deep 1 to 3's `np.column_stack` now natural; Part 3.6's 3D text.
  - [ ] (194.4) **P4, Module 4** and its guide: Part 4.1's "each column of the table is one move" is now the convention; coordinates as columns.
  - [ ] (194.5) **P5, Module 5** and its guide: Part 5.0 about columns and the transpose (a column vector is an $n$-by-1 matrix), Parts 5.2 and 5.3 a matrix times one vector and times a bigger vector ($A\mathbf{v}$), Part 5.7's "stays on its line" as $M\mathbf{v}$, `v.T @ A` where the math has $\mathbf{v}^\top A$, the 2-D row arrays become flat vectors or real matrices. Its new Part titles are lesson wording: the user approves them first.
  - [ ] (194.6) **P6, the bank** (`part_0_problem_bank.ipynb` and its key): problem text only, small columns in the key's tables; starts after (194.0) is merged (the bank's headings mirror the book's). Then `make assignments` in the main session.
  - [ ] (194.7) **P7, the explorer**: the readout keeps plain-text sideways vectors (Python's way of printing); "Copy as NumPy" gives one flat array per vector; rule 5 unchanged.
  - [ ] (194.8) **P8, vecdraw's docstrings**: "indexed from 1"; `draw_product`'s examples written $A\mathbf{v}$ first; rule 4.
  - Done when: every package is merged into jia, the assignments are regenerated, `make check` passes, a `check-columns` check built on `tools/columnize.py` is strict in `make check`, and (161) and (195) are closed with it.

## Decision 0 reversed: vectors are columns; (193) to (197)
*2026-12-08* decided

The user reversed decision 0 ("rows first", 2026-11-26): a vector is a column vector from Module 0 on, as most books, PyTorch and the exams do; a row is a transpose, $\mathbf{v}^\top$; code keeps flat arrays, `A @ v`, and `np.dot(a, b)` for the inner product in every module; "dot product" may alternate with "inner product"; and ordinals are "indexed", not "counted". The open half of decision 0 (`np.column_stack` in Modules 1, 3 and 4) is closed: with columns it is the natural form. Design and plan in `docs/superpowers/`; the notation moved from AGENTS.md's Style to `docs/conventions.md`. New items: (193) the exam-notation questions (private), (194) the conversion, one step per package, (195) indexing wording, (196) exam-style versions (private), (197) lesson additions for exam topics. Work package 21.

## (191): the Admath worksheet assignments, generated for Module 0
*2026-12-07* changed

The problem bank is renamed the Admath worksheet problem bank, and the Admath worksheet assignments are built as designed with the user: `tools/assignments.py` and `tools/make_assignments.py` (`make assignments`; `make check-assignments` in `make check`) write `part_0_worksheet_assignments.ipynb` and its key, 27 assignments of 6 Old and 6 New problems (the first has no Old), wired into the sites, the Colab zip, the live preview and the checks. Freezing assignments already handed out is a new item, (192).

## (191): the worksheets are now the admath problem bank
*2026-12-07* changed

The user named the practice notebooks "the admath problem bank" (as opposed to The CAheius Matrix Problems, the external research collection) and asked for more problems per deepest section. Renamed: `part_0_problem_bank.ipynb` and its `_teacher_key`, `tools/check_problem_bank.py` and `make check-problem-bank`, nbutil's helpers, the site, the Colab zip, the live preview, `index.qmd`'s "Problem bank" column and AGENTS.md. The word "worksheets" is kept for the generated incremental homework being designed with the user, so the bank has no Review section and no R ids.

## (191): worksheets for Module 0 written, with their tools and check
*2026-12-05* changed

The worksheets design's steps 0 and 1: every tool learns about `part_N_worksheets.ipynb` and its `_teacher_key`, `check-worksheets` keeps them in shape, and `part_0_worksheets.ipynb` holds 134 new problems for Module 0, its key checking every answer. Waiting for the user's review.

## Research: the Annotated Evidence Edition and two primers cataloged; references updated
*2026-11-29 01:50* added

The user brought an Annotated Evidence Edition of the 2026-11-27 report (a study ledger L1 to L20, a method note and an evidence tier A to E for every number, nine corrections) and two companion primers, on effect sizes and meta-analysis and on study design (`inputs/2026/11/29/`). Cataloged in `docs/research/2026-11-29-annotated-evidence-and-primers.md`, which now supersedes the 2026-11-27 catalog for numbers and reliability; the 2026-11-27 catalog keeps its text, with a note at the top and a "⚠ Updated 2026-11-29" line at each finding that moved. Of the 46 findings, 7 corrected (practice testing 0.51 against rereading; generation 0.28 between-subjects; the proof training about 0.4 at 20 days; split attention's subgroups unconfirmed; signaling not significant at primary level or for math; productive failure's 0.36 only for conceptual and transfer outcomes; the IBL grades 2.41 vs 1.95), 4 weakened (prior knowledge and motivation, prompts on worked examples, the coherence reversal, grades 2 to 5), 1 strengthened (interleaving, tier A, the CI about [0.64, 1.01] once clustering is counted). (187)'s research bullet, (188.0) and (188.5) now cite the new catalog. `docs/COURSE_DESIGN.md` cites no research, so it is unchanged; how its principles' support moved is in the catalog, section 4.

## (189), (190): The CAheius Matrix Problems cataloged; its own license; a brainstorm by module
*2026-11-28* new (189), (190); (187.9) begun

The CAheius Matrix Problems (thousands of pages of exercises, now in a private repository) cataloged in `docs/research/2026-11-28-the-caheius-matrix-problems.md`. All inputs get the new CAehi.us Property License (189); the course keeps Prosperity 3.0 and CC BY-NC-SA 4.0 for now, with frequent reminders about the profit motive. Integration is progressive: (190) is a brainstorm only.

## The subspace section: left and right null spaces in detail
*2026-11-27 16:20* added

User: "Left and right null space should be discussed in detail in the subspace section. If it gets its own section, it is easy to develop intuition. Left null space are vectors that multiply on the left: they have the same shape as column vectors and are orthogonal to the columns of a matrix. Right null space is ... some pictures, easy to understand when we get there." Check with the course's rows: $\mathbf{v}A = \mathbf{0}$ means $\langle \mathbf{v}, A_{\cdot j} \rangle = 0$ for every column $j$, so $\mathbf{v}$ has as many entries as a column of $A$ and is orthogonal to every column (Module 3's round trips live here); the right null space, $A\mathbf{x} = \mathbf{0}$ with $\mathbf{x}$ a column vector, is orthogonal to every row. Both with pictures (plot_tool, 3D) in the subspaces module (decision 30's order: after orthogonality), next to the row space and the column space.

## Answers to A1 to A9 (the module questions)
*2026-11-27 16:15* decided

User: A1 yes (picture-checked Check yourself cells are fine); A2 rename Module 3's "third-mode-" cell ids; A3 add Python's answer to [3, 5, 1]; A4 `M[0, 0]` yes; A5 "m-by-k times k-by-n" yes; A6 keep the c(M + N) example; A7 "Names should match when talking about the same thing": `draw_product` pictures take the matrices' names; A8 the Words entries stand "as long as it is literally correct" (the "stays on its line" row now says a row that is not the zero vector, under a square matrix, and allows shrinking to 0); A9 ok. To do after the teacher-guide agents land (they touch Modules 3 and 5): A2, A3 (Module 3, and guide 03), A7 (vecdraw `draw_product`, Module 5, guide 05).

## Decision 3: name the triangle inequality, come back to it later
*2026-11-27 16:10* decided

User: "unimportant. we can name it and talk about it again later." So (163): Module 0 may name the triangle inequality where it fits (my suggestion was Deep 7) and a later module returns to it; low priority.

## Big words: when accuracy needs them, or to review them
*2026-11-27 16:05* decided

User (answering decision 17): "use the word scalar when needed, sometimes rhetorical reminder, 'recall scalar distributes into parenthesized matrix addition'. It feels pompous to use big words. So the thing here is to get pompous when we need to be accurate or we encounter an opportunity to review a big word." In AGENTS.md's "Official names, then plain use". Decision 17's own question (where the history of the word "scalar" goes) stays open.

## Decisions 15, 19, 25; the road after Module 5 reordered
*2026-11-27 16:00* decided

User: (25) round trips live in the **left null space**, the conventional name; but spaces wait for their own section: subspaces and the **four fundamental subspaces** get a section (a module) of their own. (19) **Mastery Coins in every module**, but hold on: the user is about to import a large collection of reference problems to build from ((187.4), (187.9)), so coins for Modules 1 onward wait for it. (15) the random-cosines experiment belongs in the **Deep End**, after cosine similarity is defined and its values have an intuition (the user wrote "near 0 is almost same direction"; near 1 is almost the same direction and near 0 is nearly orthogonal: check the wording with the user); **orthogonality gets its own section soon**. Order of the modules after Module 5 (user): **linear solve, Gaussian elimination, orthogonality** ("maybe let's just define orthogonality here and spend the time showing perpendicular in 2D/3D plots"), **subspaces** (with the four fundamental subspaces), **factorization**. This replaces (184)'s draft order; where the special matrices and the inverse go in it is to ask.

## (145): every typed question has a Check yourself id, Modules 0 to 4
*2026-11-27 12:20* done

Warm-ups take part 0 and open Part m.0 (check_ids knows "## Warm-up"); end-of-module questions numbered with their parts; Module 0's typed On paper questions became cells. Left: Part 0.5's matching (sorting), the proficiency check (an assessment), Module 5's warm-up and Part 5.9's "(3A)(4B) the short way". Answers for guides 01 to 04 recorded in (175).

## Decisions on S0 to S5's questions: names, Deep End, slot and entry, identity, 0 degrees
*2026-11-27 12:00* decided

User: the Deep End need not be silent, its "This leads to" lines point to future sections without introducing the concept (decision 29 settled); where a name comes is a prose choice, announced first as an attention grabber and a handle across sittings, or at the end of the build-up (COURSE_DESIGN.md and AGENTS.md updated); "slot" moves to "entry" gradually, both said once ("the first slot, or entry 1"), Module 3 does so; missing Check yourself ids: fix them (subagent); M 0.2.10 fine; names inside coins fine, link to the section when in doubt; "identity" needs a whole section that introduces it, in Module 0 or with the inverse, so Module 0 no longer names the additive identity; no word for 0 degrees ("same direction" stays).

## Restructured: "# Current" for what is live, "# Log" for all history
*2026-11-27 11:40* changed

User: "I'm not able to read the scratch todo file any more. Do you wanna clean it up with a '# current' section and a '# logs' section, where a lot of history can go into #log, and #current is just what we're working on now. append #current prepend #log". "# Open (189)" became "# Current (next id 189)": a header on the format, Main threads, the decisions still waiting, one line per open item by thread (LA course, Problem Catalog, FOE), the remaining work packages, then each open item's full text under "Open items, details". Moved into the Log: every done item ("## Done items", the old "## Done" plus the ones below), and the implementation plan of 2026-11-24 with the pass of 2026-11-26, the old header and the old Main threads ("## Superseded plans"). Checked against `git log` and the notebooks and moved to Done: (122) (S2), (164) and (166) (S0 to S4), (174) and (186) (Module 5 and S5), (176) (S1 to S4 and the plane sweep), (177) and (178) (S3), (182) and (183) (already checked off). Decisions found settled and moved out of the list: 0 (rows first, 2026-11-26; its `np.column_stack` half stays open), 1 (plain capitals, $\mathbf{v}A$), 8 ("nontrivial" also for vectors), 9 ("flat sheet, or a plane", then "plane", 2026-11-27; "home" or "base" stays open with 4), 12 (settled by the rule "Official names, then plain use", 2026-11-26), 25 (the order after Module 4; the null space's name stays open). Also settled, recorded in the entries below and in AGENTS.md: $A_{i\cdot}$ and $B_{\cdot j}$ with no short names, `np.matmul` then `@`, the "Remember..." box colors, Stand up only early, no "Talk about it", real numbers for harder problems and $\mathbb{R}^2$, the grades' order and meanings. Dropped from the plan as done: packages 0, 10 and 16, and S0 to S5. New: decision 29, from (175)'s open question. Counts: 48 open items (and 16 open steps of (187) and (188)). AGENTS.md's map row for `docs/` describes the new format.

## (186): the centered dot shown big; "Remember..." boxes pink on the site
*2026-11-27 11:15* done

Part 5.1 shows $M_{2\cdot}$ and $M_{\cdot 3}$ at 3 times the size in a centered block (a `big-math` box; the site via `site.css`, the PDF at normal size); the site's "Remember..." callouts are hot pink with dark olive text (`site.css`). Full make check passed after merging S0 to S5 and the Stand up / Talk about it / plane sweep.

## Decisions: real numbers later, R^2, Stand up only early, no "Talk about it", "flat sheet, or a plane"
*2026-11-27 10:40* decided

User: harder problems need not be whole numbers; $\mathbb{R}^2$ is fine; Stand up only in the first sections where moving builds 3D intuition, then stop; no "Talk about it."; "flat sheet, or a plane" for a while, then just "plane" (decides (176)'s sheet question). AGENTS.md "Doing" and the plane row, COURSE_DESIGN.md updated; a sweep of Modules 1 to 4 runs in a worktree, S5 told for Module 5.

## Three main threads: LA course, Problem Catalog, FOE
*2026-11-27 10:30* added

User: name the main threads: keep developing the course; ingest problem collections into classical linear-algebra problem catalogs; and the growing Fountain of Exercises. AGENTS.md gets a "Main threads" section; the scratch list maps packages and items to them.

## (187), (188): the exercise catalog and the Fountain of Exercises
*2026-11-27 10:20* added

User: instrument spaced repetition; a large catalog of problems (from the lessons and a separate collection), easy to hard in a shallow hierarchy, with documented algorithms for generating problems; and "foe", the Fountain of Exercises, spaced repetition first, later personalized and backing off to smaller inspiring problems. Research from inputs/2026/11/27 cataloged in docs/research/. Packages 19 and 20, decisions 27 and 28.

## Plan pass: the convention sweep in six chunks, S0 to S5
*2026-11-26 07:00* planned

User: pass through the scratch list, break the convention updates into smaller chunks, and start subagents. Decisions 0, 1, 8 and 25 (order) are now made; S0 to S5 (one per notebook, part by part) run in worktrees; decisions still open are left out of each and flagged.

## (186): row and column notation; kid words in setups, math words in reasoning
*2026-11-26 06:50* updated

User: $M_{i\cdot}$, $M_{\cdot j}$ in LaTeX and `M[:, j]` in code (no MATLAB form); kid words free in setups and titles, math words when reasoning, showing the move between them; silent exercises may ask kids to derive, compute and discover, everything but name or define. AGENTS.md and COURSE_DESIGN.md updated.

## (186): decisions on the Module 5 review; official names and silent exercises become rules
*2026-11-26 06:45* updated

User: box colors (dark olive on hot pink), "turn" means "stays on the line", distributes over, no Part 5.10 but silent exercises with dependent rows, $M_{i,}$ and $M_{,j}$ with NumPy as reinforcement; AGENTS.md gets "Official names, then plain use" and "Silent exercises"; grades refined (genius: depth, determination; math user: systematic mastery; math major: creativity).

## (186): the user's review of Module 5; (185) what the grades mean
*2026-11-26 06:30* added

User reviewed Module 5: watermarks as "row 1" / "column 1", "Remember..." boxes (indexing; $M_{,1}$ and `M[:, 0]` with an inner-product build of the product next to `np.matmul`), subscripts, the shape arithmetic above the matrices, all non-zero triangular parts, "turn", official names and a summary table in 5.9, whether a 5.10 on row independence fits. Planned in (186) before any change. Grades: prodigy (early understanding), genius (sustained thinking), math user (applying math, modeling), math major (specialists who advance the field).

## (174): Module 5 written: "Introduction to Matrix and Arithmetics"
*2026-11-25 09:46* done

notebooks/05_matrix_arithmetic.ipynb and 05_teacher_guide.ipynb, built in a worktree as planned with the user. A warm-up on the inner product; Part 5.0 the typographic switch (row vectors as 1-row matrices from now on, np.array([[3, 4]])) and matrix, row, column, shape, entry, column vector; Part 5.1 the product as row-with-column inner products, with vecdraw's new draw_matrix and draw_product (watermarks r1, c1, entry-by-entry pictures), A @ B against A * B; Parts 5.2 to 5.5 sections A to D (one row, two rows, square, "incompatible"); Parts 5.6 and 5.7 section E, all unnamed (row times column, column times row, 1s on the diagonal, 0s below or above it, pairs that multiply to 1s on the diagonal, rows a matrix does not turn, repeated, and the three-matrix product that gives the snake); Parts 5.8 and 5.9 section F (a stroll of simple matrix arithmetic, matrix plus a number both ways, associative, distributive, not commutative, shortcut exercises); a short Deep End. 73 Check yourself and four "A few more" generators; the guide's Check the key runs every one. AGENTS.md: Fonts, Symbols, Words and Counting rows for matrices. Not here, as decided: the trips view (step 7) and the special-matrix names ((159)), for the next module ((184)).

## (182): inner-product practice built in Module 0
*2026-11-25 09:41* done

User: materialize the inner-product discussion with exercises, step by step and patient, as for matrices, many of them simple, showing rather than naming. Part 0.4 has a practice round (35 inner products, 2D to 8D, half of them 0, both ways round, a family orthogonal to [1, 1, 1], a generator, a 2-by-2 table of inner products unnamed); Part 0.5 both routes step by step with the angle landmarks; gold coin M 0.5.10, square roots that cancel; teacher guide 00 the answers, a paper worksheet and the reason, all in Check the key.

## (185): fresh exercise sets and problem generators; a principle in COURSE_DESIGN.md
*2026-11-25 09:30* added

User: many exercises because small kids need review; sets used for tutoring are followed by fresh sets until the kid completes one alone; problem generators to accompany the teacher's manual. COURSE_DESIGN.md gets the principle; (185) holds the brainstorm (sets as seeds, friendly numbers by construction, knobs, where they show up, a package, tracking the win). Package 18, decision 26.

## (174): Module 5 planned: "Introduction to Matrix and Arithmetics"
*2026-11-25 09:20* updated

User planned Module 5 with me, step by step: row vectors become 1-row matrices; the product as row-column inner products with watermarks, then one row, two rows, square, dimensional analysis ("incompatible"); all sorts of matrices, unnamed (row times column, column times row, the 1s-on-the-diagonal matrix, triangular ones, a matrix and its inverse, vectors a matrix does not turn, repeated, a planned three-matrix product); the properties, with many simple written-out exercises and shortcut exercises. Title given; the trips view moves to the next module.

## (174): the plan for the matrix product, step by step
*2026-11-25 09:10* updated

User: the row-column inner product procedure, watermarked rows and columns, the product written as inner products, slowly with many exercises, and degenerate ones (structured matrices, row times column, column times row). Eight steps recorded, and a vecdraw picture for the watermarks.

## (184): the road after Module 4
*2026-11-25 09:05* added

User: guide kids on through the inner product, matrix multiplication, special matrices, then factoring, clarifying row, column and null spaces along the way. A draft order, the row-vector caveat (round trips live in what books call the left null space), and reconciling the starter notebooks' module pointers. Package 17, decision 25.

## (183): COURSE_DESIGN.md: important skills are established patiently
*2026-11-25 09:00* done

User: "Important skills, in our system, should be patiently established through explanations and exercises." A section with the author's words and what it means for exercises (a staircase, only owned arithmetic, friendly numbers, easy enough to enjoy, built-in checks, before the next layer), and a checklist line.

## (182), (183): why the inner-product practice; a principle for COURSE_DESIGN.md
*2026-11-25 08:55* updated

User: the practice is patient, systematic guidance, repetition on skills already mastered (integers, rationals, radicals), easy enough to do for fun, so matrix multiplication can rest on a well-learned inner product. Recorded in (182); (183) proposes writing it into COURSE_DESIGN.md.

## (182): more inner-product exercises, from the kids' worksheet
*2026-11-25 08:50* added

User: revisit the inner product section with more exercises, from the worksheet in inputs/2026/11/25 and the chat that made it; kids do a few until familiar. Proposal: a practice round in Part 0.4 (Check yourself, 2D to 8D, many right angles off the axes), a random generator, both routes step by step in Part 0.5, a printable worksheet in teacher guide 00, a 2-by-2 grid bridging to Module 5. Work package 16.

## Reorganized: every open item checked, ordered, and planned for implementation
*2026-11-24 15:50* changed

User: "make another run through the scratch notes, organize, make consistent, and prepare it for full implementation." Checked each open item against notebooks/, python/, tools/, AGENTS.md and git log; each now ends with a Status line (done, remaining, cell ids) and a Done when. New at the top: an Implementation plan (16 ordered work packages, each with its items, files, dependencies, subagent or inline, size) and 25 decisions for the user. Open items first, by aspect, module and part (a Module 5 heading for (174), including its 2026-11-24 teaching notes); every done item under Done, by the same aspects; done children of open parents are named by their parent. (168) moved from (160) to Content, Module 0. Checked off (126) (its order was followed). Stale references fixed: worktree commit hashes in (152), (153), (156), (170), (171) now name the commits on jia; supply_sheet is supply_range; Module 3's Leave the paper is Part 3.6; "mode" in open items is known move or supply move; (80)'s coin and your_turn examples follow (142); (90)'s word counts. New items for gaps found: (175) teacher guides for Modules 1 to 4 (their answers are written nowhere); (176) Modules 1, 2 and 4 still say bare "move", "kit of moves" and "flat sheet"; (177) "mode" left in vecdraw's comment and plot_tool's docstrings; (178) Module 3's Check yourself [3, 4, 1] asks a Part 3.5 question, stale cell ids, "nontrivial" for vectors; (179) Module 3's open questions, recorded only in done (170); (180) open questions from done (147), (152), (171); (181) the random-cosine histograms' heights and where draw_histogram lives. Also logged here for the first time: docs/colab-work-and-save.md (8aa0885, (148)) and notebook-i18n's specification, use cases, design and execution plan (2026-11-20, (82)). Counts: before 45 open, 130 done (175 ids); after 51 open, 131 done (182 ids).

## (174): Module 5, matrices: rows and columns, data, a basis matrix, row vector times matrix
*2026-11-24 15:35* added

User: Module 5 on matrices (rows first, columns as a second reading; matrices as data, counting down a column; a matrix with independent rows; matrix multiplication starting from a row vector times a basis matrix, which fits the row-major convention). Scratch only; to continue after a reboot.

## Module 3: robot moves, with a hover hint back to Part 3.0 in each part
*2026-11-24 15:20* done

User: "mode" became known move (Modules 1 and 2), supply move and exploration move (Module 3), always modified, since move is also a verb; Part 3.0 defines robot move informally with examples; Parts 3.1 to 3.6 each carry a hover hint on their first supply move that points back to it.

## (173): Module 3 says "tool kit"
*2026-11-24 15:12* updated

User: "the modes of locomotion is like a kit of tools, we can mix and match the tools however we want to get where we want to go" (or similar). Part 3.0 says it once; Parts 3.3, 3.5 and "The names for this" reuse kit and tool. Module 4's part of (173) still open.

## (173): "tool kit" in Module 3, so Module 4's kit is familiar
*2026-11-24 15:08* updated

User: keep "kit", but use "tool kit" a few times in earlier parts, so it is not a new word to get used to in Module 4.

## (172), (173): a better Stand up for Part 3.6; Module 4 opens from Module 3
*2026-11-24 15:05* added

User: the tilted-book Stand up is not inspiring, brainstorm; Module 3's pictures set up Module 4's basis, and a leading sentence like "we will revisit this in Module 4, coming right up" is fine. Scratch only for now (user): no lesson or AGENTS.md change yet; when it lands, AGENTS.md's "No promises" rule needs an exception for the very next part or module. "Kit" in Module 4 is the set of a robot's modes.

## (170): Module 3, a new Part 3.5: a third mode in Flatland
*2026-11-24 14:20* updated

User: between the two-mode part and 3D, a supplier with three simple modes, [1, 0], [0, 1], [1, 1], reaching one explorer two ways ("oh, duh, yeah that makes sense"): s3 = s1 + s2 is redundant, two ways to a spot give a way home, three modes in Flatland always contain a redundant one. Leave the paper is now Part 3.6 (plot_tool.module3.part6, Check yourself [3, 6, n]).

## (171): random cosines built in Part 0.5, teacher's notes in JAX
*2026-11-24 13:30* done

Beyond the coins after Part 0.5's coins: histograms of random cosines at 2D to 1,000,000D (NumPy float32 chain, tqdm, blank on the cosine line), Check yourself [0, 5, 0], a 100,000,000D Try it. New vecdraw.draw_histogram; tqdm a dependency; builds disable progress bars. Teacher guide 00: theorems with sources, ML link, the experiment in JAX (not executed), Check the key runs the kids' cell with 50 pairs.

## (170), (169): Module 3 rewritten: explorers and a supply robot
*2026-11-24 11:55* done

Main path of Module 3 rewritten as six parts, flat paper (zero vector, one mode, a parallel mode, two non-parallel modes) then 3D with a turnable sheet (plot_tool.module3.part5). No grid search left in the main path; Deep 0 and Deep 5 still search.

## (171): random cosines crowd toward 0 in high dimensions
*2026-11-24 11:42* added

User: a later coding experiment in the orthogonality sub-part, histograms of the cosine between random pairs in 2D, 3D, 10D, 100D, 1,000,000D; ask what it means; the theorems in the teacher's note.

## (170): Module 3 as exploration robots and a supply robot; 2D first, then 3D
*2026-11-24 11:40* updated

User: explorers each drive one direction; the supply robot must reach them; dependent when reachable, independent literally when not. 2D first (zero vector, one mode, a parallel mode, two non-parallel), then 3D with a turnable sheet. A subagent rewrites Module 3 in a worktree.

## (169), (170): grid searches to remove; the Null Virus story for Module 3
*2026-11-24 11:20* added

User: still objects to exhaustive grid searches; inventory of the search cells and ideas to replace them. User's story for dependence: Space Robot, and the Null Virus that takes over one mode to keep the robot at the base. To discuss before any lesson change.

## Tools built for later get unit tests: check_tool, needs_tool
*2026-11-22 18:00* done

User: for things like Part 3.1 where we define something used later, check the kid has done it, otherwise show a red error where things broke (a unit test). vecdraw/_tools.py; Part 3.1's trip has three checks. No later cell uses trip(c, d, e) since Module 3's loops call lambdas; ask whether one should (with needs_tool).

## (152), (153), (156): plot_tool; Part 1.5 rewritten; which slot is up
*2026-11-22 17:48* done

(152) plot_tool, pictures you can turn (plotly, with matplotlib stills for the PDF), in vecdraw's wheel; (153) Module 1 Part 1.5: the leftover trick solves the system, then the robot checks every pair, with its map and 3D memory; (156) Module 0 Part 0.1: z up in our 3D, y up in Roblox, with a turnable picture. Modules 2 to 4 already follow z up. (151) stays open for (154).

## (165), (168): norm and orthogonal again and again; an orthogonality sub-part in 3D
*2026-11-22 17:48* new

Say norm and orthogonal repeatedly next to length and right angle; (168) an orthogonality sub-part (Part 0.4 or 0.5) with right angles placed and turned many ways in a turnable plotly picture.

## (160)-(167): linear algebra words; vocabulary reminders
*2026-11-22 17:45* new

Vocabulary audit (docs/vocabulary-audit-2026-11-22.md): three decisions (161)-(163), high and medium terms (164), (165), identity hooks (166), a vocabulary reminder per part (167).

## (157)-(159): scalar, unit vector, zero vector; the word's history later; identity later
*2026-11-22 17:40* done (157), new (158), (159)

Scalar and scalar multiplication named in Part 0.2 with the word's ladder origin; unit vector (Part 0.3) and zero vector (Part 0.2) defined and used. (158) a going-deeper section on the word scalar, later. (159) identity matrix and standard basis when the time comes.

## (145): Check_Yourself = [m, p, n], answers typed into cells; Part 1.1 first
*2026-11-22 17:35* decided, started

Shared numbering for every written-answer question, label **Check yourself [m, p, n].**, answer cell starts with Check_Yourself = [m, p, n]; checks enforce it. Part 1.1 converted; Modules 0, 1 and the end-of-module lists still to do.

## (156): z is up in our 3D; Roblox keeps y up, said once with two pictures
*2026-11-22 17:20* new

AGENTS.md rule 2 and Style changed. Lesson work goes with (152).

## (151)-(155): plotly for pictures you can turn; Part 1.5 redesigned; Parts 1.2, 1.3 fixed
*2026-11-22 17:15* new, done

(151) plotly, decided by the user for every module where turning a picture helps, with a matplotlib still for the PDF; (152) the pictures in their own package, not vecdraw; (153) Part 1.5's new design (the leftover trick, then the robot with a map and a 3D memory); (154) a survey of the other modules. (155) done: the lone "b part" in Parts 1.2 and 1.3, and a Try it for np.array_equal.

## (147): make preview-watch
*2026-11-22 12:15* done

Built by a subagent in notebook-live-preview/ (commits 8e3715c, c4cebda, 63a4a35 on jia): stages into .build/preview/, re-runs only the changed notebook, keeps quarto preview running, so it no longer clashes with make check. Open for the user: make preview as an alias, posting the drafted Quarto request, the name, follow-ups, packaging.

## (125), (127): done with the Module 0 and 1 passes; (145) waits for a decision
*2026-11-22 12:14* done

Every new activity follows the course's rules (125): square brackets, no product signs, inner product, labels on every arrow, a guess before each picture, blanks only in exercise cells (check-your-turn). The audit items (99)-(109) were folded into the same part-by-part pass (127). (145), the CY = [m, p, q] ids, is not done: moving each Check yourself question next to the part it checks would put it before the words it uses (span, dependent, basis and dimension are defined in each module's closing "The name for this", after the parts); needs the user's decision.

## (138): slot names in code comments get brackets, everywhere
*2026-11-22 12:13* done

Module 0's comments were done part by part; now teacher guide 00's digit comment, Module 1 Deep 4's [hours of sun, millimeters of rain] and Module 4's [p, q] address, and AGENTS.md's Symbols bullet names code comments. A shape comment, # rows, columns, stays: NumPy prints shapes in parentheses.

## Module 1: rules with names (lambda), the rounding leftover shown, something to do
*2026-11-22 12:13* done

New Part 1.1, Rules with names, between Two drive modes and Reach the charger (149): lambda calculus in two sentences, lambda x. 2x and the Python lambda, lambda_func and def_func run side by side, the def written out and "a lambda is just a shorter way", a three-ways table, the sneaky look (a rule is a value: print it, rename it, a list of rules), and twelve exercises of all kinds (on paper, guess-first, matching, blanks for add five and double-plus-one, a vector-valued rule, two inputs, composing, a Silly time machine, a With a partner secret rule), ending with trip = lambda (c, d). c a + d b, which the later parts now use (trip(c, d) in the charger cells and the robot). Parts 1.1 to 1.5 became 1.2 to 1.6, and Module 4's pointer follows. Part 1.6 shows the leftover on purpose (144): trip(-0.2, 0.4) prints [1. 0.] but .tolist() shows 1.0000000000000002, why, and np.allclose, tied to Module 0 Deep 4, with a second Try it (0.1, 0.3). Active bits elsewhere (121): Stand up be the rover, With a partner charger game, Silly time music-only reverse gear, On paper weights. Labeled prints (128), and check-active now fails on unlabeled prints in Module 1 too (STRICT_PRINTS = {0, 1}). AGENTS.md: lambdas named on purpose, E731 ignored in lessons. Module 1 has no teacher guide yet, so the new exercises' answers are not written down anywhere.

## (124), (134): teacher guide 00 for the 2026-11-22 changes
*2026-11-22 12:10* done

Conventions: running the active bits in a room (Stand up together, pairs set before the session, a kid alone talks to a parent, a stuffed animal or the screen), blanks and coin templates, counting from 0. Per part: the new order and the name vector, answers to every new active bit and counting exercise, the new P and Q and draw_arrow, the taxi-crow-king opening, M 0.5.9's pictures, and the Deep End's new pictures and hints. Check the key recomputes the new numbers and runs all 71 coin templates with their filled-in blanks (180 checks).

## Module 0, Deep End: promises cut, labeled prints, audit pictures
*2026-11-22 12:08* done

Deep 3 explains its for loop and if in one sentence instead of "we will learn next time" (120). Labeled prints in Deep 0, Deep 1 and Deep 4, and Deep 1's comments in brackets (128, 138), so Module 0 has no unlabeled print cell left: check-active now fails on them in Module 0 (STRICT_PRINTS = {0}). Audit pictures, each looked at: Deep 2's cell draws v and w with the car's two sides (101); Deep 6 question 3 says what a field of view is in code, Part 0.6's view number (105); Deep 7 question 0 shows a non-tie with numbers first (106); Deep 8 gets an aim-ahead picture (107); Deep 9 gets a ride-along picture of r0 + s d at s = 0, 0.5, 1 (108) and the graph of the size squared with the step shaded and its lowest point (109). Deep End questions are otherwise unchanged.

## Module 0, Part 0.6: doing, the flying NPC from the side, coin templates
*2026-11-22 12:05* done

Part 0.6 gets a Stand up view cone with your arms and a With a partner closer-or-farther game (119). Labeled prints (128: eba32720). Each of the 10 coins has its own cell and template; M 0.6.8's draws the side view (z forward, y up, the 60-degree edges of the view, both NPC spots), which agrees with the answer: the first spot is inside, the second just outside (103, looked at). Every part of Module 0 now has coin templates, so TEMPLATE_PARTS covers 0.0 to 0.6 and the old Scratch space cells are gone.

## Module 0, Part 0.5: doing, runners drawn both ways, coin templates
*2026-11-22 12:03* done

Part 0.5 gets a With a partner yes-or-no quiz vector and a Silly time ten-times Knight (118). Each of the 10 coins has its own cell and template; M 0.5.9 says in one sentence what the angle between two runners measures (their pace) and its cell draws the same two runs in meters and seconds and in kilometers and minutes (102, looked at).

## Module 0, Part 0.4: doing, a quest score, the car's left and right, coin templates
*2026-11-22 12:01* done

Part 0.4 gets a With a partner arms game for the sign, a Try it with the general inner product on five entries (the Knight and a quest score vector, not the Rogue of M 0.5.6), and a Silly time snack bill (117). Labeled prints (128: 924f6040). Each of the 10 coins has its own cell and template; M 0.4.9's draws the car's way h, the line it drives along, the station's move d and the left and right sides (101, looked at; Deep 2's picture comes with the Deep End pass).

## Module 0, Part 0.3: doing, the taxi, the crow and the king, coin templates
*2026-11-22 11:58* done

Part 0.3 gets an On paper (measure a sheet's diagonal), a Stand up (walk [3, 4] along tiles and straight) and, in Beyond the coins, a With a partner taxi-and-king race and a picture of the taxi, the crow and the king before the L_p formula (104, looked at: each route labeled once, no overlaps), with two On paper sizes. v_1 is now named as entry 1 (Python's v[0]). Labeled prints (128: 9a2145cc, 11e82372, 73d9c1fb). Each of the 11 coins has its own cell and template; M 0.3.8's template draws the move from above with axes named x: east and z: north (100, looked at).

## Module 0, Part 0.2: doing, three readings of a negative copy, coin templates
*2026-11-22 11:54* done

Part 0.2 gets a Try it after subtracting (b - a), an On paper for 5p and -2p, a dance-move Stand up for scaling, an On paper for cx + dy, a Try it in Typed out, an On paper for -3[1, 2], and a socks-and-shoes Silly time after the order picture (115). (99): before the coins, Typed out reads -2[5, 1] three ways (scale by -2; copy, then flip; flip, then copy) with other numbers than M 0.2.10. Labeled prints (128: 9f164b71, 3310646f). Each of the 12 coins has its own cell and template; Check the key runs them.

## Module 0, Part 0.1: doing, new P and Q, draw_arrow, coin templates
*2026-11-22 11:51* done

Part 0.1 gets a Stand up (walk [3, 4] and back), a With a partner treasure hunt, an On paper point-or-move drawing, a Stand up pointing at directions, and a Silly time street-address sum (114). P and Q are now [-2, 1] and [1, 5] (137: of the three candidates, only this one draws P, Q and Q - P clearly apart; the others put Q and Q - P nearly on top of each other), so the move stays [3, 4]; the text, the heading-toward sentence, the car-and-station cell and teacher guide 00's worked example follow. The caption says what new_grid, draw_vector and draw_arrow do right there, the bold letters say why at once, and the "Part 0.2 explains" promise is gone (110). The car and station use draw_arrow (141). Labeled prints (128: 2acac0f7), the studs comment in brackets (138). Coins 0.1 each have a cell and template, M 0.1.0 exactly the (140) model; Check the key runs all ten.

## Module 0, Part 0.0: doing, counting from 0 and from 1, name vectors, coin templates
*2026-11-22 11:48* done

About this notebook introduces the blank with a Try it. Part 0.0 now alternates reading with something to do (113): a With a partner self-vector, a Silly time Knight, an On paper table row, a square-root Try it with a blank, the calculator before Position names so knight[0] is already on screen (no more "in a moment" or "Part 0.2 says why"), a dimension On paper, the pizza sum right after element-wise, a spot-the-vector On paper, and a units Silly time (the "later" and "Module 3" promises are gone). Position names introduces the name vector (139) with knight_names. New subsection Counting from 0, counting from 1 (143), right after it: the table, the memory hook, ten exercises of all kinds, numerals only (the IndexError one is a %%your_turn 0.0.1 cell, so builds never error). Prints are labeled (128: 081ff076, 8c696360); slot-name comments have brackets (138, Part 0.0's cells). Coins 0.0 each have their own cell and template (130-133, 135 for Part 0.0; M 0.0.8 and M 0.0.9 are on paper); check-coins enforces it for TEMPLATE_PARTS = {0.0}, and Check the key fills and runs every template (TEMPLATE_ANSWERS, 134). A blank cannot index NumPy, so templates ask for the slot as a value and keep the indexing in a commented To check line (AGENTS.md Gotchas).

## (142): chapters, sections, subsections and list items count from 0
*2026-11-22 11:40* done

One scripted pass. Module 0's 73 coins are M x.y.0 onward in each part (bronze 0 to 4, silver 5 to 7, gold 8 and up; the coin rules say coins count from 0), with the teacher guide's key, its prose and Check the key's comments. Deep End problems are Deep 0 onward in all five modules, with every cross-reference (notebooks, AGENTS.md, README, COURSE_DESIGN.md, the maintainer's manual). %%your_turn names count from 0 (0.0.0, 0.2.0, 0.6.0; _predict.py's docstring and AGENTS.md's example too). Every numbered list in every notebook starts at 0., including the teacher guide's worked examples and its two numbered tables; references follow (theorem 0 and 1 in Part 0.3, theorems 0 to 2 and the questions of Deep 7, Deep 9's questions in COURSE_DESIGN.md, Deep 9's cases 0 to 4). Checked first that lists starting at 0 show 0: Pandoc HTML start="0", LaTeX setcounter -1, JupyterLab's sanitizer keeps ol start (its source); Colab untested. check-coins and check-your-turn now fail when a part's coins or exercises do not count 0, 1, 2, ... in order. Open scratch items that name coins or Deep problems were renumbered to match; the Log keeps the old numbers.

## (111), (112), and the rules of (128), (129): Doing, labeled prints, the blank
*2026-11-22 11:34* changed

AGENTS.md has a new Style subsection, Doing: an active bit every 3 paragraphs in Modules 0 to 2 with fixed labels (Try it, On paper, Stand up, With a partner, Silly time), no promises of later, prints labeled from three on, and the blank ___ for skeletons. New tools/check_active.py (make check-active, in make check): reading runs longer than 3 paragraphs warn (--strict fails; the Deep End is not counted), unlabeled prints fail in the modules listed in STRICT_PRINTS (none yet; each joins once done) and warn elsewhere. check-your-turn now fails on a ___ outside an exercise's cell. Tests. Rule 4 now says it is about the library, not the lessons. Also fixed a broken \\rVert in the counting table. Module 0's measurement today: 15 runs, the longest 29 paragraphs (Part 0.0's start); 12 unlabeled print cells.

## (141): draw_arrow(start, end)
*2026-11-22 11:32* done

vecdraw.draw_arrow(start, end, color, label, label_at) draws the move end - start from start and gives back the tip, like draw_vector; it answers a blank like the others. Tests; AGENTS.md's map lists it. Part 0.1 uses it in its own pass.

## (129), (136): the blank ___ in vecdraw
*2026-11-22 11:31* changed

python/src/vecdraw/_blank.py holds the one blank object (its reminder is the decided wording; arithmetic on it stays a blank) and holds_blank, a plain loop that finds a blank inside lists and object arrays. The setup's extension pushes it into the notebook as ___ (IPython never overwrites a ___ set this way; tested). Every drawing function checks its inputs with _got_blank and prints "<name> got a blank: ..." instead of crashing; functions that give back a tip give back the blank. Tests for each function, arithmetic, and the no-extra-names rule. The AGENTS.md rule, the check and the lesson's introduction follow.

## Decisions: CY = [1, 2, 0], lists count from 0, "name vector"; (150) a help appendix
*2026-11-22 11:23* changed

The user: Check-yourself ids are vectors, CY = [1, 2, 0] (module, part, question); numbered lists inside problems count from 0 for consistency; the entry-name list is simply a "name vector", shown typed out. New (150): an "additional help" appendix, "Click here if this was totally confusing".

## (149): lambda notation in Module 1, with a dozen or two exercises
*2026-11-22 11:15* planning

The user: introduce lambda notation in Module 1 (a short blurb on lambda calculus, f = lambda x. 2x, the def form of a few examples), take the space to do it well with a dozen or two exercises, and use it to shorten the linear combinations (trip = lambda (c, d). c a + d b).

## (144)-(148): review points on Modules 1 to 4, preview and Colab
*2026-11-22 11:12* planning

Part 1.5's rounding leftover never prints (NumPy shows 8 digits; tested); "Check yourself" questions get ids like the coins; Module 1's warm-up is LaTeX (the odd paste is KaTeX's hidden MathML); a live preview that re-stages on edits and does not share .build/site with make check; a subagent researches how kids can work and save in Colab.

## (143): a section on counting from 0 and from 1, with 10 exercises
*2026-11-22 11:05* planning

The user: make a big deal, in its own section, that chapters, sections and subsections count from 0, Python indexing counts from 0, and math entries count from 1, with about 10 exercises early in Module 0. AGENTS.md now has its own "Counting from 0, counting from 1" section with the table and the memory hook.

## (142) decided: chapters, sections and subsections count from 0
*2026-11-22 11:03* changed

The user: chapters, sections and subsections are 0-based. So coins count from 0 (M 0.1.0), Deep problems too (Deep 0), and the third number of %%your_turn names. AGENTS.md's counting rule updated now; the lessons follow in one scripted pass. Open: numbered questions inside a problem.

## (140)-(142): M 0.1.1 as the model coin template; draw_arrow; coins from 0?
*2026-11-22 11:02* planning

The user's picture of a Module 0 coin cell: a from-point, to-point drawing call and print("The tip is at:", [___, ___]). vecdraw has no from-to form yet (141). The user also wrote M 0.1.0 for M 0.1.1: numbering coins from 0 is recorded as a decision (142).

## (139): a "name vector" for the list of entry names
*2026-11-22 11:00* planning

The user's idea: introduce [name of entry 1, name of entry 2, ...] as a name vector (or column name vector). Noted the tension with Part 0.0's own definition (two name lists cannot be added), with options; recommended keeping the name and making the tension a small puzzle.

## (138): slot names in code comments get brackets too
*2026-11-22 10:59* planning

The user's review: "# x, y, z in studs. y is up." should read "# [x, y, z] in studs". Six more Module 0 comments list slots without brackets (listed in the item).

## (137): Part 0.1's first picture, P and Q too close together
*2026-11-22 10:55* planning

The user's review: the arrows P = [1, 2] and Q = [4, 6] nearly overlap. Keep the move [3, 4] and pick points that point clearly apart (candidates in the item), updating every mention; and drop the caption's "in a moment" promise.

## (136): vecdraw answers a blank kindly
*2026-11-22 10:54* planning

The user's review: draw_digit and the other vecdraw functions should notice the blank (with `is`, also inside a list) and print the fill-in reminder instead of a Python error. One sentinel object in vecdraw, pushed into notebooks as ___.

## (130)-(135): a template cell for every Mastery Coin
*2026-11-22 10:53* planning

The user's review: Module 0's coins should each get a code cell with a template for that problem (M 0.0.7: draw_digit(___)), a gradual start that thins out in later modules. Today each part's coins share one markdown cell and one scratch cell, and only 5 coins are code coins.

## (129) wording made clearer
*2026-11-22 10:52* changed

The user asked for a clear message. Now: "(This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)" Three short steps a kid can follow: find it, delete it, type the answer there.

## (129) wording: "put the answer in place of ___, without the ___'s"
*2026-11-22 10:51* changed

The blank's message now reads "(This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)", per the user.

## (129) decided: the blank is ___, which prints a reminder
*2026-11-22 10:50* changed

The user chose `___`, defined by the setup as a blank that prints "(This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)". Tested: IPython does not overwrite a user-set `___` with its output history. Plan: pushed by vecdraw._predict's extension, kind errors for arithmetic on a blank, reminders on every blank line, a check, and a mention in "About this notebook".

## (129): exercise skeletons like print("3 * 5 is", ???)
*2026-11-22 10:49* planning

The user's review: skeletons keep the print's label and leave ??? for the answer. ??? is a SyntaxError in Python, so such cells must be %%your_turn cells, the magic should explain ??? to the kid, and builds must not run them.

## (128): 1 or 2 prints per cell, or label them
*2026-11-22 10:48* planning

The user's review: Module 0 cells should have 1 or 2 prints; 3 or more must be labeled, like print("3 * 5 is", 3 * 5). Twelve cells break it today (listed in the item); the active-learning check (112) can test it.

## (110)-(127): active learning, something to do every few paragraphs
*2026-11-22 10:47* planning

The user's review: Module 0 is too much reading with too little doing; add small active bits (silly or serious) at least every 3 paragraphs in Modules 0 to 2, fewer later, and drop "you will see that in a moment" style promises. Measured the reading runs (27 paragraphs before Part 0.0's first code cell) and brainstormed activities per part, with labels a check can count. Nothing changed in the lessons yet.

## (79) audit: (99)-(109) created
*2026-11-20 15:35* done

Read the gold coins, Part 0.3's Beyond the coins and the Deep End against the new rule; nothing rewritten. Eleven questions need a picture, an example or simpler words: M 0.2.11, M 0.3.9, M 0.4.10 with Deep 3, M 0.5.10, M 0.6.9, the L_p opening, Deep 7 q4, Deep 8 q1, Deep 9 q3, Deep 10 q2 and q6. The other gold coins and Deep tasks read clearly enough.

## (72), (74), and the guide's side of (62), (63), (66)-(71), (75), (77), (78): teacher guide 00
*2026-11-20 15:33* done

One pass: 73 coins in the opening and in What changed (naming M 0.2.12 and M 0.3.11); Part 0.0's new definition, position names (entry i from 1, -component, the memory hook), the labeled digit and why M 0.0.7 now asks for the 2, the square root; Part 0.1's and Part 0.2's new pictures; M 0.3.11 with Deep 4 and Deep 8; Part 0.4's general definition and subscripts; Deep 9's and Deep 10's step pictures; entries in Python trouble. Check the key passes.

## (76)-(78): pictures for the chase
*2026-11-20 15:31* done

Deep 9's setup cell has draw_steps(my_points, npc_points, title): numbered dots for you, numbered squares for the NPC, the touch box at the last step, legend below. A made-up five-step chase, caught at step 4, comes right after the setup cell with a guess before it. Deep 10 opens with two crossings at [1.5, 1.5]: same step (caught at step 2) and different steps (missed), then its questions. Pictures checked by eye (numbers clear of the edges and the legend).

## (75): the inner product for any number of entries
*2026-11-20 15:28* done

Part 0.4, after the two-entry example: a_1 b_1 + a_2 b_2 + ... + a_k b_k, with subscripts named (bold) as entry numbers, the dots explained, a_1 b_1 read like 5x, the two-entry example rewritten in the new form, and the switch to Python's a[0], a[1], ..., a[k - 1]. The teacher guide note follows in its own pass.

## (74): M 0.3.11, the straight path and the two legs with numbers
*2026-11-20 15:26* changed

New gold coin M 0.3.11 after M 0.3.10, pointing back to M 0.2.12: three pairs with whole-number lengths ([6, 0] and [0, 8]; [4, 3] and [-4, 3]; [6, 8] and [9, 12], the tie), and a rule to write. Key row (names the triangle inequality, Deep 4 and Deep 8) and checks for both new coins in Check the key. The coin count in the guide comes with its own pass.

## (70), (71), (73): Part 0.2's pictures and M 0.2.12
*2026-11-20 15:24* done

The tip-to-tail picture now sits right after the adding formula; subtracting gets its own picture (a - b from the tip of b to the tip of a) and the detailed why that Part 0.1 previewed (b plays P, a plays Q; b + [2, 6] lands on a slot by slot); scaling draws a, 2a (beside it) and -1a next to the formula. After the %%your_turn 0.2.1 cell, both trips (a then b, b then a, same colors per arrow) meet at a + b. New gold coin M 0.2.12: does the straight path look shorter than the two legs ([4, 0] and [1, 3]; then [2, 1] and [4, 2], a tie), with its key row. Pictures checked by eye.

## (68), (69): Part 0.1 draws P, Q and Q - P early, and my house plus the school
*2026-11-20 15:20* done

Right after Q - P is defined: a picture of P, Q (arrows from home) and Q - P (from P to Q), talked about together; then Q - P again from home, with P and Q as dots, saying the direction is clear but the way from P to Q no longer shows. After the table: my house [1, 4] plus the school [4, -1], the school's arrow moved to start at the house, landing on a dot marked ?. Each with a guess before the cell. Checked the three pictures by eye (labels clear of other arrows).

## (62)-(65), (67): Part 0.0's definition, position names, square root and labeled digit
*2026-11-20 15:16* done

The definition now says each slot is always a number about the same thing, with a small Knight table (9, 100, 0.1, and the nonsense -1). Position names: reaching into vectors replaces The order is a promise (by what it means and the strength-component, x-coordinate or x-component, entry i counted from 1, the Part/entry hook, entry 1 is Python's [0]), keeping [3, 4] against [4, 3] and red against blue. The calculator opens with np.sqrt(25) and a wordier ** comment. The digit: how seven entries describe it, a labeled blank display, then the 1 lit with its numbers. Since the lesson now shows the 1, M 0.0.7 asks for the digits 2 and 8 (key and check updated). Teacher guide notes come in its own pass.

## (60), (61): a link back to Shift + Enter
*2026-11-20 15:12* changed

Module 0's opening has an explicit anchor, <a id="run-a-cell"></a>, before "To run a cell", and About this notebook's "Run the cell again" now says (Shift + Enter, as at the top of this notebook), linked to it. The built site keeps both. Colab and Jupyter are not tested yet, so (60) and (61) stay open.

## (66): draw_digit can number its bars
*2026-11-20 15:10* done

draw_digit(segments, numbers=True) writes each bar's entry number, 1 to 7, in the middle of the bar, on lit and dark bars alike, with two tests. Checked by eye on the blank digit and on the digit 1. The user's "8-segments" stays 7: the vector has seven entries and nothing in the lesson uses a decimal point.

## (63), (79): entries, components and questions every kid understands, in AGENTS.md
*2026-11-20 15:07* changed

AGENTS.md's Words table now has entry i (counted from 1; entry 1 is Python's [0]; the Part/entry memory hook) and -component / -coordinate, and slot is the introduction's word; Counting starts at 0 names entries as the one exception. Prose has the (79) rule, and COURSE_DESIGN.md's checklist points at it. The lesson side of (63) and the audit of (79) follow.

## notebook-i18n/ gets its folder; math and code translation thought through (98)
*2026-11-20 14:58* planning

The project now has `notebook-i18n/` (README, and `docs/` with the research report and a design note on math, code and consistency). AGENTS.md maps it; it is never published (site test). (98) summarizes the design note.

## i18n: a web UI to review new and stale segments (94)-(97)
*2026-11-20 14:05* planning

The user wants to step through untranslated and stale segments in a web UI after English updates. Existing PO translation servers (Weblate, Pontoon, Tolgee) and Poedit may cover it; what we need beyond them is listed in (96). This favors PO files for the database (85).

## i18n: Arabic as the right-to-left test language
*2026-11-20 14:03* planning

The user asked for a right-to-left language in the first set; Hindi was named, but Devanagari is left to right, so Arabic (93), with what it tests: bidirectional text around math and code, shaping, PDF fonts, digits.

## i18n: Chinese and brain-rot first; open source used liberally
*2026-11-20 14:02* planning

The user picked Chinese and brain-rot as the first two test languages (92 created for Chinese specifics), and asked AGENTS.md to say we borrow open-source ideas and code liberally, with human filtering: now rule 10, with the license caveat (permissive sources fine with their notice; copyleft only after asking).

## (82)-(91): other versions as i18n, and a notebook-i18n package
*2026-11-20 14:00* planning

The user chose an i18n system over three hand-kept copies. nbtranslate (2016, v0.0.1, not on PyPI) was read: line-based, no masking, its apply step only handles the old v3 format, so we build `notebook-i18n` on polib. AGENTS.md records the architecture.

## (81): notes and inputs in inputs/YYYY/MM/DD/
*2026-11-20 13:43* done

The alt-lingo notes moved to inputs/2026/11/20/. AGENTS.md maps inputs/ (internal, never published), the site test checks that inputs/ is on neither site, and check_gitignore knows it is source.

## (81) created: a dated folder for notes and inputs
*2026-11-20 13:39* planning

The user's alt-lingo notes got their copyright lines and a row in AGENTS.md's map, so `make check` passes again; (81) moves them, and later inputs, into `inputs/YYYY/MM/DD/`.

## (63), (66), (71) updated; (80) created
*2026-11-20 13:20* planning

(63): "slot" in the introduction, then "entry i" (counting from 1) and "-component" or "-coordinate" when precise; "strength of Knight k" means "strength-component of the Knight vector k"; memory hook: Part counts from 0, entry counts from 1. (66): the remembered labeled-digit picture was not found anywhere local; rebuild it from the description (small entry numbers on each bar, then the digit 1 with the numbers still showing). (71): the order picture goes after the Your turn. (80): discuss numbering parts as a vector, "Part = (0, 1, 2)".

## (60)-(79): review of Module 0, part 1
*2026-11-20 13:04* planning

From the user's review (more review is coming; nothing is changed yet): how to run a cell again (60, 61); the definition of a vector (62); position names instead of "The order is a promise" (63); a wordier calculator cell with a square root (64); the seven-segment digit with labeled bars (65-67, no such picture exists yet); pictures earlier in Part 0.1 and Part 0.2, including adding two points with a "?" and the order picture (68-71); the triangle inequality as two new coins (72-74); the general inner product (75); illustrations for the chase (76-78); questions every kid can understand (79).

## (46), and with it (36) and (27): Colab sends a cell id
*2026-11-20 06:34* done

Colab puts it at metadata["colab"]["cell_id"] (seen: 9hbZNSFOYCxh). Nothing changes: %%your_turn keeps its written names. Every item on the scratch list is now done.

## a letter read as a unit, where 5x first appears
*2026-11-20 06:30* done

The user noted that kids read "1 of a" in different ways ("1 count of a", or just "1 of a"); a unit smooths it: "5p" reads like "5 stacks of paper". Added to Part 0.2's "Counting copies", where 5x is introduced. (Only there, as the user meant.)

## (50), (53), (57), (47): Modules 2 to 4 in LaTeX, inner product only
*2026-11-20 06:25* done

Modules 2 to 4: points, vectors and sums are LaTeX (bold vector names, $2\mathbf{a} - \mathbf{b}$, $4x + 6y$, $\mathbf{k}_2$); code spans keep only Python names. Module 4's Deep 1 is "The inner-product shortcut", with the formula. The openings of Modules 0 to 4 already say what is coming (53). Nothing says "dot product" now except Part 0.4's note, so (47) is done.

## (50), (57) progress: Module 1 in LaTeX, inner product only
*2026-11-20 06:35* changed

Module 1's math is LaTeX (bold vectors, $c\mathbf{a} + d\mathbf{b}$, $\langle \cdot, \cdot \rangle$); code spans now hold only Python names. Deep 5 says inner product. Its opening already says what is coming (53). Modules 2 to 4 remain.

## (48): every module counts from 0
*2026-11-20 06:18* done

Notebooks 1 to 4 are titled "Module N" and their parts are N.0, N.1, ...; the navigation strips were regenerated; Part 6 of Notebook 1 became Part 1.5 of Module 1; README, AGENTS.md and the maintainer's manual name Modules. No %%your_turn names outside Module 0 needed changing.

## (59): About this notebook
*2026-11-20 06:11* done

Right after the setup cells: what a notebook is, Colab (Google, on the web) and Jupyter (your own computer or server), and %guess_first and %%your_turn by their proper name, notebook magic commands, with a try-it cell for each (%%your_turn 0.0.1). The %guess_first introduction moved here from Part 0.0; the Keep your work note stays in the opening. Teacher guide's Conventions mention it.

## (52): AGENTS.md's Prose rule
*2026-11-20 06:10* done

Openings and topic sentences first say what is coming; an attention grabber is one way, not a must. Added: one idea per paragraph, given before new, signposts, parallel lists, concluding sentences that say what was learned. (53), re-reading the openings, goes with the LaTeX pass (50).

## (54), (55), (56), (58): inner product only, with one note on other names and symbols
*2026-11-20 06:08* done

Part 0.4 has a marked cell, "Another name, and other symbols": dot product, the centered dot, and the times sign that will mean the cross product. check-latex honors the marker for that cell only (tested). The cheat sheet no longer repeats "dot product"; AGENTS.md's Words row and Symbols section and the teacher guide's Notation match. (57), Notebooks 1 and 4, waits for the LaTeX pass (50).

## (55) decided: one marked exception for the dot-product blurb
*2026-11-20 06:05* changed

Only the (54) blurb may show the centered dot and the times sign, through a marker on its cell; everywhere else the conventional commands. The physics package was ruled out: KaTeX does not know \vdot, \cross or \ip.

## (51)-(59): openings that inform, inner product only, the notebook's magics; (50) approved
*2026-11-20 05:47* planning

(51)-(53): a topic sentence should tell what is coming; grabbing attention is one strategy among good composition practices. (47) rescoped to "inner product" only, with one blurb on "dot product", the centered dot and the times sign (54)-(58); the blurb needs a narrow exception in check-latex (55). (59): a section near setup on notebook magic commands and on Colab against Jupyter. (50): LaTeX for Notebooks 1 to 4 approved, with (48) and (53).

## (21)-(24), and the finished parents (0), (1), (2), (3), (9), (13), (42), (45)
*2026-11-19 14:21* done

Notebooks 1 to 4 open with a sentence that pulls the reader in, an invitation to guess, and the save-a-copy note. A deeper prose pass waits for (50), the LaTeX conversion of Notebooks 1 to 4, so that each notebook is opened once. (50) created. Still open: (27) and (36) wait only on the optional Colab probe (46); (47) and (48).

## (49) Notebook 4 Deep 1's cross-reference
*2026-11-19 14:19* done

Now points to Module 0, Part 0.4 (the sign rule: a zero inner product means perpendicular).

## (32), (35), (39), (40), (43): workspaces in Notebooks 1, 2 and 4; the check joins make check
*2026-11-19 14:17* done

Notebook 1: Part 3's harder charger and Part 5's robot get copies to change (skeleton code with the example's answer, as decided); Part 6 points at the kid's copy. Notebook 2: Part 4's (0, 0) question gets its own cell. Notebook 4: Part 1's chargers get a cell. %%your_turn is used in Module 0 only (0.2.1, 0.6.1): the other workspaces show nothing that spoils a prediction. check-your-turn now runs in make check.

## (33): keep your work, on the home page
*2026-11-19 14:15* done

index.qmd says how to save a copy in Drive, and its "one rule" became an invitation. Module 0's introduction and the teacher guide already say it.

## (8), (17), (34), (25): teacher guide 00
*2026-11-19 14:13* done

Conventions: the three uses of heading, the two magics, and saving a copy in Drive (also in session 1's plan). Part 0.1: heading notes; Part 0.2: Many routes, one place, and the swap's answer; Part 0.3: the heading toward Q, the Your turn answer; Part 0.6: answers for %%your_turn 0.6.1. The car row says "heading" the new way. Prose pass (25): the guide already reads well; only these additions.

## (20): Module 0 prose pass
*2026-11-19 14:10* done

Topic sentences at the start of Parts 0.0, 0.2, 0.3, 0.4 and 0.5 and the calculator section; invitations instead of orders in a few prompts; the inner-product-with-itself pair now ends on a concluding sentence. The rest already read as prose and is unchanged.

## (31): Module 0's other "Your turn" cells
*2026-11-19 14:08* done

Part 0.3's cell has a line for the length-1 version; Part 0.4's has a place for two pairs; Part 0.6's exercise has its own `%%your_turn 0.6.1` cell that recomputes all three answers, and the coins moved to their own markdown cell.

## (4) refined: three uses of "heading", each said exactly
*2026-11-19 14:06* changed

The user added "heading toward a point Q": from P, the direction of Q - P, and the heading (Q - P)/||Q - P||. Part 0.1 lists the three phrases; Part 0.3 gives the formula; AGENTS.md's Words row says to always say which.

## (11), (12), (14), (15), (16): many routes, one place
*2026-11-19 14:04* done

Part 0.2: the swap is a `%%your_turn 0.2.1` workspace; a new "Many routes, one place" writes 0 + v = p as element-wise addition, then three routes to (5, 2) with `%guess_first` and a picture, and a concluding sentence on grouping. No new coin.

## (4)-(7), (10): heading in the direction of a vector, and the heading
*2026-11-19 14:02* done

Part 0.1 admits both everyday uses and says how the course uses the word, and reads a point one slot at a time. Part 0.3 defines the heading as the length-1 vector. Deep 9's first output is now `go` (length at most 1, (0, 0) stands still). AGENTS.md's Words table has the row.

## (19), (30): Module 0's introduction and Part 0.0's workspaces
*2026-11-19 13:59* done

The opening invites (a question, then "guess first") instead of giving a rule, and says how to keep work in Colab (part of (33)). Part 0.0: `%guess_first` is introduced after the calculator cell; the speed, color and seven-segment exercises each get their own cell, the digit already drawing a 7.

## (37), (38), (41), (44): the predict magics, their tests and the build override
*2026-11-19 13:50* done

`python/src/vecdraw/_predict.py` with `%guess_first` and `%%your_turn`, 12 tests; the setup cells load it; `run_notebooks.py` sets VECDRAW_ALWAYS_RUN=1. Kept the first-run fingerprint (decided 2026-11-19: after a restart a kid may need one more change); from the second unchanged run the message says "add or delete a ; at the end of a line" (the user's wording; `;;` is a syntax error, and a `;` on the last line hides a bare value in IPython).

## (18), (29), (47) conventions in AGENTS.md's Style
*2026-11-19 13:39* done

Style now has a Prose subsection, a "Your turn" rule, and "inner product, dot product" as two names with one per chapter. (47) stays open for balancing the chapters.

## (26) the coin count in teacher guide 00
*2026-11-19 13:37* done

The opening now says 71 Mastery Coins, like the "What changed" list and the notebook.

## decisions for step 1; (47), (48), (49) created
*2026-11-19 13:35* planning

(4) heading: admit both uses (a captain's compass angle; a velocity), then say "heading in the direction of v" or "the heading" = length-1 vector. (9) extend Part 0.1, one short piece in Part 0.2. (16) no new coin. (42) `%guess_first`, `%%your_turn`. (45) the third number counts "Your turn" exercises, not cells. (47) either "inner product" or "dot product", one per chapter, balanced across the course. (48) renumber modules from 0. (49) a stale cross-reference in Module 4.

## (45) changed: a human-readable name on the line, `%%your_turn 0.5.1`; (36) runs only after a change
*2026-11-19 12:53* changed

The author writes the name, so (39) is only a check (shape, no repeats). `%%your_turn` never runs an unchanged cell; its message goes in (42).

## (45) decided: the notebook's own cell id, written on the `%%your_turn` line
*2026-11-19 12:50* changed

The editor's `cellId` reaches the kernel only when sent (tested: sent gives the id, unsent gives None; nbclient sends none, Colab unknown). So a readable cell id goes on the magic line, written and checked by (39). (46) created: a Colab probe, optional.

## (36) changed: `%%your_turn` fingerprints the cell on its first run; (45) created
*2026-11-19 12:49* changed

No written hash: the first run's fingerprint is the original, then the same logic. (45): knowing which cell is which after an edit; nbclient sends no cell id, Colab untested.

## (44) Hide the magics' memory from the kids
*2026-11-19 12:47* created

Child of (36). The memory is a private `_asked` inside a private module, loaded with `%load_ext`; `from vecdraw import *` would otherwise leak a public submodule name. (37) updated to match.

## (36) reworked: a line magic and a cell magic, both asking once and then running
*2026-11-19 12:46* changed

`%you_predict <expression>` (no hash) and `%%your_turn <hash>`; first run asks for a prediction, second run shows the answer. Steps renumbered under (36): (37)-(41) rewritten, (42) names, (43) which cells.

## (36) A cell magic that runs a "Your turn" cell only once it has changed
*2026-11-19 12:43* created

Child of (27), steps (37)-(41). Make writes the hashes; the fingerprint ignores whitespace and comments; used only where needed (not the seven-segment cell), no `%%always`.

## (27) Every "Your turn" exercise gets its own place to work, with skeleton code in the early modules
*2026-11-19 12:37* created

New branch "Kid Comfort". A workspace cell after each "Your turn", with skeleton code in the first modules (a 7 to change into a 4), so kids can save their notebook and see their work. Steps (28)-(35); the audit found three "Your turn" exercises with no cell of their own.

## restructured into a hierarchy
*2026-11-19 09:23* planning

Grouped by aspect (Content, Style, Fixes), then module and part. Split (0) into (4)-(8), (1) into (9)-(12), (2) into (13)-(17) and (3) into (18)-(25). Added (26), a coin count found while checking. While splitting: Part 0.1 already has "One list of numbers, two ways to read it", which overlaps (1); and "heading" means a length-1 vector in Part 0.3 but can be (0, 0) in Deep 9.

## (3) All modules: read like good English prose, starting with Module 0's introduction
*2026-11-19 09:22* created

Module 0's "The one rule: predict, then run" reads as a command; make it friendly. Every module: a grabbing opening sentence, topic sentences for introductory paragraphs, concluding sentences where they fit; prose with math inside.

## (2) Lesson 0: show the associative property of vector addition with directions and destinations
*2026-11-18 14:38* created

Build on item (1): add directions first and then start from 0, or walk them one at a time from 0; every way reaches the same destination. Check Part 0.2's "Does the order matter?" first.

## (1) Lesson 0: a short "clarification" section after vector addition: one written vector, two meanings
*2026-11-18 14:38* created

A vector in parentheses as a direction (a dot from 0, one axis at a time) and as a point (0 + v = p by element-wise addition). After Part 0.2, or earlier.

## (0) Lesson 0: introduce the word "heading" early, where vectors first mean a direction
*2026-11-18 14:38* created

Heading = the direction a vector points, from a position (itself a vector). Starts the intuition direction to position: 0 + v = p.

## session started
*2026-11-18 14:38* planning

Scratch list for small lesson changes, each described in at most two short paragraphs. Collected now; formalized and applied later. Nothing in the lessons is edited yet.

## Superseded plans

Kept as they were when they were replaced on 2026-11-27, for the record. The live versions are in "# Current": "Main threads", "Decisions waiting for the user" and "Work packages". Done since then: packages 0, 10 and 16, and the sweep S0 to S5 (all merged on jia by 2026-11-27, with the Stand up / Talk about it / plane sweep).

### The old header of "# Open" (until 2026-11-27)

<!--
How this list is organized:
- Ids are plain numbers, handed out in order and never reused; the number in
  "# Open (N)" is the next one.
- "## Implementation plan" comes first: the open items grouped into ordered work
  packages, and the decisions the user still has to make.
- Then the open items, under topic headings: "## <aspect>" (Content, Words,
  Pictures, Active learning, Tooling, Style, i18n, Structure, Fixes), then
  "### <module>", then "#### <part>". Add a heading wherever a new item needs one.
  Each open item ends with a "Status" line (what is done, what remains) and a
  "Done when".
- "## Done" keeps every finished item, under the same aspects. Done items keep
  the words of their day ("mode", "drive mode", "Notebook N", coin and Deep
  numbers from before (142)); today the lessons say known move, supply move,
  exploration move, tool kit, move kit, range (Words table in AGENTS.md).
- A big item is a parent; its steps are indented checkboxes beneath it. Check off a
  parent only when all of its children are checked off. A done child of an open
  parent sits under Done, and the parent names it.
- Duplicates keep both ids; the later one is checked off as "Merged into (N)".
- New items, moves and check-offs get an entry at the top of the Log.
-->

### The old Main threads (2026-11-27)

Three named threads (user, 2026-11-27: "named main threads which are to continue developing the LA course, ingest problem catalog to create a classical LA style problem catalogs, and finally the large project to create a growing project for FOE"); AGENTS.md, "Main threads", describes them. Every item and package belongs to one:

- **LA course**: work packages 0 to 17 (the modules, words, doing, teacher guides, Module 5 and after, Colab, tooling, translations); the convention sweep S0 to S5; most items under "Content", "Style", "Tooling", "Fixes".
- **Problem Catalog**: work packages 18 and 19; items (185) (fresh sets, generators, the grades) and (187) (the exercise catalog, with (187.9) the user's catalog research first); research in `docs/research/`.
- **FOE**: work package 20; item (188), the Fountain of Exercises.

### Implementation plan (2026-11-24, with the pass of 2026-11-26)

Written 2026-11-24 from a check of every open item against `notebooks/`, `python/`, `tools/`, AGENTS.md and `git log`. The packages go in this order; packages that touch different notebooks can run side by side, each in its own worktree (they meet only in AGENTS.md's Words table, so merge those rows by hand). A package starts once the decisions it names are made; a part of it that needs none can start at once.

#### Pass of 2026-11-26: the convention sweep, in chunks

Since the plan was written the user settled: (161) rows first, columns as a second reading (decision 0); (174) plain capitals and $\mathbf{v}A$ (decision 1, as built); (178) "nontrivial" also for a supply move that is not the zero vector (decision 8); (184) the order after Module 4 (decision 25, its null-space naming still open); Module 5's review (186); and four conventions that every module must now follow (AGENTS.md): **official names, then plain use** (kid words in setups and titles, math words in reasoning and solutions, showing the move between them); **silent exercises** (foreshadow by showing, computing, discovering; never naming; the teacher guide marks them); **row and column notation** $M_{i\cdot}$, $M_{\cdot j}$ (Module 5 on); **robot moves** (known, supply, exploration; never "mode"). The sweep runs as one subagent per notebook, each in its own worktree, each owning its files, each working part by part with a commit per part (the chunks), each leaving the scratch list to the main session and putting AGENTS.md Words rows in a separate commit:

- **S0. Module 0** (`00_…`, teacher guide 00): official-names pass part by part (0.0 to 0.6, Deep End), the vocabulary audit's Module 0 items that the rule settles (origin, scalar multiple, norm, row and column vector, commutative / associative / distributive / parallelogram / negative where the idea appears), silent exercises marked in the guide, and (182)'s review leftovers (M 0.5.10 states the square-root rule it uses). Not: (163), (162), (168), which wait for decisions.
- **S1. Module 1** (`01_…`): official names part by part ((164), (176) "your moves", (165) coefficients), (110) its long reading runs, silent exercises listed for a future guide. Not: (169), (145) warm-ups.
- **S2. Module 2** (`02_…`, `tools/check_active.py` if Module 2 joins `STRICT_PRINTS`): official names ((164) scalar multiple, "vector", (165) plane), (122) active bits and labeled prints. Not: (176) "flat sheet", (154), (169).
- **S3. Module 3** (`03_…`, vecdraw and plot_tool comments): package 0's fixes ((177) "mode" in comments, (178) parts 0 to 2 with the nontrivial-vector Words row), official names. Not: (172), (179), (169).
- **S4. Module 4** (`04_…`): (173) the opening from Module 3, Parts 3.4 and 3.5 (exactly one way, the address; a third supply move only adds ways), **basis** and **standard basis** named there, "kit of moves" read as the move kit, (164) coordinates and the "(1,0)" labels, official names. Keeps the rover and its known moves (decision 4's story question stays open; flagged). Not: (162), (169), (176) "flat sheet" / "home".
- **S5. Module 5** (`05_…`, teacher guide 05, `tools/stage_site.py`, `tools/check_latex.mjs` and tests, vecdraw's `draw_matrix` / `draw_product`): all of (186), the "Remember..." box (a Style rule in AGENTS.md, the site and PDF version by `stage_site.py`), `check-latex` accepting exactly `_{i\cdot}` / `_{\cdot j}`, silent exercises with dependent rows, the guide marking every silent exercise.

#### Work packages

0. **Small fixes, no decision needed.** (177) "mode" in vecdraw's and plot_tool's comments and docstrings; (178) parts (0) and (1), Module 3's misplaced Check yourself question and its stale cell ids. Changes `python/src/vecdraw/__init__.py` (a comment only), `python/tests/test_drawing.py`, `python/src/plot_tool/module1/part5.py`, `python/src/plot_tool/module3/part6.py`, `notebooks/03_getting_back_home_dependence.ipynb` (cells `check-3-4-1-text`, `check-3-4-1`, `check-3-5-1-text`, `check-3-5-1`). Depends on nothing. Inline. Size S.
1. **Module 3, finishing touches.** (172) the Part 3.6 Stand up, (178) part (2), (179) the title, file name, supply tool, virus and Deep End, (169) Module 3's two searches. Changes `notebooks/03_…` (Part 3.5, Part 3.6, the Deep End); a rename would also touch `index.qmd`, the navigation strips (`make sync-setup`), README, AGENTS.md's map and the maintainer's manual. Depends on the decisions for (172), (178), (179), (169). Inline, or a subagent if the Deep End is retold. Size S (M with the Deep End).
2. **Module 4, rebuilt from Module 3.** (173) the opening, basis and standard basis; (176) Module 4's words; (164) coordinates, standard basis, the "(1,0)" labels, system of linear equations reused, "vector" in "The names for this"; (162) dimension; (123) Module 4's active bits; (145) Module 4's Check yourself ids; (165) subspace and set of vectors; (169) `count_ways`; (154) a turnable picture for Deep 3 if wanted. Changes `notebooks/04_basis_and_dimension.ipynb`, AGENTS.md Words rows, maybe `python/src/plot_tool/module4/`. Depends on the decisions for (173), (162), (161) (whether Part 4.1's "2D array" and `np.column_stack` stay), (176) (flat sheet; home or base), (169). Subagent in a worktree. Size L.
3. **Module 2, the doing pass.** (122) active bits and `STRICT_PRINTS`; (145) Module 2's Check yourself ids; (176) Module 2's words; (164) scalar multiple at `47cd2274` and "vector" in `fd5ecbb4`; (165) plane at `fd5ecbb4`; (154) Deep 2's turnable picture; (169) Deep 1 and Deep 4. Changes `notebooks/02_span_everywhere_the_rover_can_reach.ipynb`, `tools/check_active.py` (and its test), maybe `python/src/plot_tool/module2/`. Depends on the decisions for (176) (flat sheet), (154) (Deep End picture names), (169), (145) (warm-ups). Subagent in a worktree. Size M.
4. **Module 1, finishing.** (145) the rest of Module 1's ids; (110) Module 1's three long reading runs; (164) and (176) "your moves" in "The name for this"; (165) coefficients; (166) the identity rule $\lambda x.\, x$; (169) Deep 0 and Deep 3. Changes `notebooks/01_rover_moves_linear_combinations.ipynb`, AGENTS.md Words rows. Depends on the decisions for (169), (165), (145) (warm-ups). Subagent or inline. Size M.
5. **Module 0, words and doing.** (110) Module 0's 17 long reading runs; (145) Module 0's typed **On paper.** questions; (164) origin and scalar multiple; (165) norm, commutative, associative, distributive, parallelogram, negative, row and column vector; (166) the identity hooks; (163) the triangle inequality; (162) the bridge sentence at `how-many-slots`; (158) the scalar history, if it goes into Part 0.2. Changes `notebooks/00_vectors_and_inner_product.ipynb`, `notebooks/00_teacher_guide.ipynb` (notes, answers, Check the key), AGENTS.md Words rows. Depends on the decisions for (162), (163), (165), (158). Subagent in a worktree. Size L.
6. **Module 0, the orthogonality sub-part.** (168), (181), and (154)'s Module 0 picture. Changes `notebooks/00_…` (Part 0.4 or 0.5), teacher guide 00, a new `python/src/plot_tool/module0/part4.py` (or `part5.py`) with tests in `python/tests/test_plot_tool.py`, maybe `python/src/vecdraw/__init__.py` (`draw_histogram`), AGENTS.md's map. Depends on the decisions for (168), (181); after package 5 (same notebook). Subagent in a worktree. Size M.
7. **The switch to strict.** (110)'s last step and (123)'s threshold: `check-active --strict` in `make check` for Modules 0 to 2, and a rule for Modules 3 and later. Changes `tools/check_active.py`, its tests, the Makefile, AGENTS.md "Doing" and "Commands". Depends on packages 3 to 5 and the decision. Inline. Size S.
8. **Help appendix and vocabulary boxes.** (150), (167). Changes every student notebook (and teacher guide 00), maybe a new check in `tools/` with tests, AGENTS.md. Depends on the decisions for (150) and (167), (61)'s anchor test, and packages 2 to 5 (the words must have settled). Subagent. Size M.
9. **Teacher guides 01 to 04.** (175). Changes new `notebooks/01_teacher_guide.ipynb` to `04_teacher_guide.ipynb`. Depends on the coins decision in (175), and on each module's package (guide 03 after package 1, 04 after 2, 02 after 3, 01 after 4). One subagent per guide. Size L in all (M each).
10. **Module 5, matrices.** (174), then (159). Changes new `notebooks/05_<name>.ipynb` and `05_teacher_guide.ipynb`, a new `python/src/plot_tool/module5/` picture with tests, `index.qmd` (by `make sync-setup`), AGENTS.md (Fonts row for matrices, Words rows, rule 2 if (161) changes it). Depends on (161), the matrix-font and product-notation decisions in (174), and package 2 (Module 4's basis). Subagent in a worktree. Size L.
11. **A Colab session, by hand.** (61) the anchor, (148) the manual tests A to D of `docs/colab-work-and-save.md`, (180) tqdm and JAX in Colab. A person with a Google account, about 15 minutes; results go into the scratch list and that document. Depends on nothing. Not for an agent. Size S.
12. **Keeping work in Colab.** (148) after its decisions and package 11. Changes `index.qmd`, `tools/sync_setup.py` (links and the setup cell), maybe `python/src/vecdraw/_colab.py` with tests, the save notes in every notebook and teacher guide 00, AGENTS.md's map. Subagent. Size M.
13. **Tooling questions.** (180). Changes the Makefile (a `preview` alias), maybe a notice file for the site; posting the Quarto request is the user's (rule 6). Depends on the decisions. Inline. Size S.
14. **Translations.** (82) to (98), (91), following `notebook-i18n/docs/execution-plan.md`: phase 0 (decisions D-1 to D-20, spikes), then phase 1 (the generic tool, 1A, can start any time; course wiring, 1B; review UI, 1C). Translating (90) waits for packages 1 to 6, so the English stops moving. Changes `notebook-i18n/`, new `i18n/` and `notebooks-<lang>/` folders, the Makefile, `tools/copyright.py`, `tools/check_gitignore.py`, AGENTS.md. One subagent per phase or sub-phase. Size L (weeks).
15. **Decisions only, nothing to build yet.** (146) close on the user's word (S, inline); (80) part numbers as vectors (if yes, a scripted pass like (142), size L).
16. **Inner product practice** (added 2026-11-25 after the plan was written; do it before package 10, since Module 5's grid of inner products needs fluency). (182). Changes `notebooks/00_…` (Part 0.4, Part 0.5), teacher guide 00 (answers, a printable worksheet, "Check the key"). Depends on nothing; fits before or with package 6 (the orthogonality sub-part, same parts). A subagent in a worktree. Size M.
17. **The road after Module 4** (added 2026-11-25). (184): agree on the module list (inner product practice, matrices and the product, special matrices, the inverse, the spaces of a matrix, factoring), then fix the "*This leads to:*" pointers in Modules 0 to 4. Depends on the user; the pointers are an inline pass. Size S, then L per module.
18. **Problem generators and fresh exercise sets** (added 2026-11-25). (185): decide the package name and the shape of a set with the user, then build generators skill by skill, starting with the inner product (with package 16) and the matrix product (with package 10). A new package in `python/src/`, tests, a cell per skill in the teacher guides and a "Fresh set" cell in the student notebooks. A subagent per skill group. Size M per skill.
19. **The exercise catalog** (added 2026-11-27). (187): the hierarchy (from the user), the problem record, the skill list, harvesting the lessons, importing the user's collection, documenting the generator algorithms, grading, rendering, checks. Generators of (185) become catalog generators. First (187.9): the user's research for the catalog, cataloged in `docs/research/`, then the hierarchy and the record revised in its light; subagents per subtask after that. Size L.
20. **The Fountain of Exercises, foe** (added 2026-11-27). (188): spaced repetition from the catalog first, a private learner record, a notebook interface, then backing off to smaller problems and personalizing. After package 19's records exist. Size L.

#### Decisions for the user

Each is one question; the ids say where the details are.

0. (161), (174): Is a matrix a stack of row vectors with columns as a second reading (as (174) proposes), and do Modules 1, 3 and 4 keep `np.column_stack` for solving, with one sentence in AGENTS.md rule 2?
1. (174): Is a matrix written as a bold capital ($\mathbf{S}$) or a plain capital ($S$), and is the product written side by side, row vector on the left ($\mathbf{x}S$)?
2. (162): Is "dimension" bridged as "Module 0's number of slots is the dimension of the space the vectors live in; Module 4 extends it to lines and sheets inside that space"?
3. (163): Do kids hear the name "triangle inequality" in Module 0, and where (M 0.3.10, Deep 3 or Deep 7)?
4. (173): Does Module 4 keep the rover with known moves or switch to Module 3's supply robot, and may Part 3.4 end "We will come back to this in Module 4, coming right up." (an exception to AGENTS.md's "No promises")?
5. (172): Which Stand up replaces the tilted book in Part 3.6: flashlight on a page, the floor and jump, straws through cardboard, the quick-check race, a Roblox build, or another?
6. (179): Keep Module 3's title "Can the Supply Robot Follow?" and its file name `03_getting_back_home_dependence.ipynb` (renaming breaks Colab links already shared)?
7. (179): Use the `supply(c, d)` tool in more cells; bring back the Null Virus; retell Module 3's Deep End with the supply robot?
8. (178): Is a supply move that is not the zero vector called "nontrivial" (a Words row for the vector meaning), or does "nontrivial" stay for combinations only?
9. (176): Do Modules 2 and 4 stop saying "flat sheet" (say "plane", or Module 3's "range"), and does Module 4 say "home" or "base"?
10. (181): Should `draw_histogram` stay in vecdraw or move to plot_tool, and should the five random-cosine histograms share one height?
11. (169): Which grid searches stay: Module 1 Deep 0 and Deep 3, Module 2 Deep 1 and Deep 4, Module 3 Deep 0 and Deep 5, Module 4's `count_ways`?
12. (165), (164): Which medium words come in now, and does Module 0 Part 0.2 name the scalar multiple (with Module 3 keeping "parallel")?
13. (145): Do the warm-ups of Modules 1 to 4 get Check yourself ids (with which part number), or stay plain lists?
14. (110), (123): When does `check-active --strict` fail in `make check` for Modules 0 to 2, and are Modules 3 and later checked (say, at 5 paragraphs)?
15. (168): Does the orthogonality sub-part go in Part 0.4 or Part 0.5, and does the random-cosines experiment move into it?
16. (154): Which 3D pictures become turnable (Module 2 Deep 2, Module 4 Deep 3), and how is a Deep End picture's plot_tool module named (`module2/deep2.py`)?
17. (158): Does the history of "scalar" go in a Beyond the coins section of Part 0.2 or in a Deep End problem?
18. (150), (167): One help appendix per notebook or a shared help notebook, and a vocabulary box before or after each part (made by a tool or by hand)?
19. (175): Do Modules 1 to 4 get Mastery Coins like Module 0, or Check yourself cells only?
20. (148): The nine questions of `docs/colab-work-and-save.md`, section 8: `#copy=true` links, lesson wording, a borrowed-copy check, private Colab interfaces, `%save_my_work`, where the code lives, a teacher routine, running the manual test, JupyterLite.
21. (180): Make `make preview` an alias of `preview-watch`; post the drafted Quarto request; keep the names `notebook-live-preview` and `plot_tool`; ship plotly.js's license text next to the site pages?
22. (82) to (98): The i18n phase-0 decisions in `notebook-i18n/docs/execution-plan.md`, first D-1 (PO or YAML, (85)), D-2 (package name, (83)), D-5 (language tags and folders, (84), (92)), D-7 (scope, (89)) and D-11 (brain-rot terms and glossary, (86), (87)).
23. (80): Are parts numbered as vectors, "Part $= [0, 1, 2]$"?
24. (146): May (146) be closed (the warm-up is LaTeX; the odd paste is KaTeX's hidden MathML)?
25. (184): The order after Module 4 (matrices, special matrices, the inverse, the spaces of a matrix, factoring), and how the course names the null space that round trips live in, given row vectors (most books call it the left null space)?
26. (185): The package name for problem generators, how a kid gets a fresh set (a number or a button), printable sheets with keys in the teacher site, and how many sets per skill?
27. (187): The shallow hierarchy (the user will show it), the problem record's file format and folder, and whether the catalog (without solutions) is published.
28. (188): The scheduling algorithm (Leitner, SM-2, FSRS), where a kid's record lives (privacy), the package name (`foe`), and what a teacher sees.

## Done items

Every finished item, checked off, under the aspects of the open list. Items finished after 2026-11-24 carry a "Done" line naming the commits.

### Column vectors and indexing

- [x] (208) Added 2026-12-11: a sentence split across a display line reads in two fonts (user, 2026-12-11: "in part A 0.0.1.5, the number 0 is on the line above and not same font as the other "number 1" and "number 2" can we make this uniform? I think "number 1/2" are wrong font/size ???"). The column conversion left sentences like "are number 0, $$[col] \quad \text{number 1,} \quad [col] \quad \text{and number 2,} \quad [col]$$": the first label is prose, the others are KaTeX's `\text{}`, which has its own font and size.
  - Fixed 2026-12-11 in P 0.0.0.12 (A 0.0.1.5) and P 0.0.7.5: the prose names all the labels once ("are numbered 0, 1 and 2:", "Here is what Monday, Tuesday and Wednesday gave:") and each column gets an underbrace label, `\underbrace{[col]}_{\text{number 0}}`, so all labels share one font ("Unnamed vectors with a role" in `docs/conventions.md`).
  - Left: the bank has about 90 displays with words in `\text{}` between columns. Short joiners ("and", "to", "with velocity") between named vectors, $\mathbf{u} = \dots \quad \text{and} \quad \mathbf{v} = \dots$, are ordinary math style and stay. Change the ones where a sentence runs through the display, mostly a label in prose followed by `\text{}` labels (P 0.5.0.9 "with robot 3,", P 0.5.0.11 and 0.5.0.14 "Ben is ... and Zoe is", P 0.5.0.16 "and with song c,") or a long clause inside the display ("is heading toward a tree at", "and after a level-up they are", "every minute, and the river pushes it"): underbrace labels, or the clause back in prose with the columns named. A list is in the session's search of 2026-12-11 (`\end{bmatrix} \quad \text{...} \quad`); `check-latex` or `check-columns` could warn on a `\text{}` of four words or more inside a display.
  - Done when: no display carries a sentence's words in `\text{}`, and the user has looked at a few.
  - Done 2026-12-13: 7501f8c (check-columns warns on a `\text{}` of four words or more in a display), 0f20624 (30 bank displays: the clause back in the text between separate columns; short joiners stay); Sonnet agent. The user looks at a few (P 0.5.0.11, P 0.2.1.18).

- [x] (207) Added 2026-12-11: slot-name lists in plain prose stand sideways next to column vectors (user, 2026-12-11: "part 0 first sentence "(on paper) A fish tank is written as [goldfish, snails, plants]. Ms. " did we mean to put goldfish/snail name vector vertically? lmk which way, enqueue todo if change is needed."). Answer given: vertical; `docs/conventions.md` says "Slot names stand the same way as the numbers they name" (user, 2026-12-08): a short list is stacked next to its vector in display math with `\text{}` entries, as Module 0's pizza order is; a long one may be said in words ("in the order strength, stealth, armor, magic, luck"). Queued only: nothing changes until the user asks.
  - Why it was missed: the column switch (194) and `check-columns` look only inside math; these lists are plain Markdown text.
  - How many (2026-12-11, outside math, code spans and hover titles): 93. Module 0: 7 (`how-many-slots` [pencils, books, snacks, water bottles]; `keep-an-eye`; coins M 0.0.8's carts and light, M 0.0.9's doctor's charts; `863d08da` [I like pizza, I have a pet, I play Roblox]); the bank: 85, nearly all of section 0.0 (P 0.0.0.0 to 0.0.8.10) and a few in 0.1 to 0.5 (the Knight's five stats come back often); the bank key: 1 (`key-section-0-0-0`); the assignments copy the bank's (`make assignments`). Modules 1 to 5 have none in prose.
  - The change, per list: two or three names next to a written-out column become a labeled display line (the column with `\leftarrow \text{goldfish}` arrow labels, as in `good-for`), or a stacked `\text{}` column; four or more, or a list with no column nearby, said in words ("the slots, from the top: goldfish, snails, plants"); a list that names slots in a different order on purpose (P 0.0.5.1's [cars, dolls, blocks] and [blocks, cars, dolls], 0.0.5.9, 0.0.5.10, 0.0.7.14) needs both orders shown the same way. Code comments keep `# [goldfish, snails, plants]` on one line (they describe the flat array). Mind the Markdown-link rule: never put a bracket list right before `(` or `[`.
  - The check: `tools/columnize.py --check` (or `check-columns`) also reports a prose list of two or more words in square brackets outside math, code and hover titles, with the same allow marker; tests for the cases above (a link's `[text](url)` is not a list).
  - Package: a Sonnet agent, Module 0 and its bank and key, `make assignments`, then the full check; the user reads a few converted problems first (P 0.0.0.0 and a long list) before the rest.
  - Later, for readability (user, 2026-12-11: "if we introduced np.array([...]), then we can write `np.array(['goldfish','snail'...` without breaking any rules ... no, it's not introduced yet unfortunately. Later we can use that trick to improve readability"): once a section has taught `np.array`, a problem may name its slots in code, `np.array(["goldfish", "snails", "plants"])`, a flat array, which stays on one line like any code. Not in section 0.0.0, where NumPy is not introduced yet.
  - Done when: no slot-name list stands sideways in prose in any notebook, and `check-columns` fails on a new one.
  - Done 2026-12-13: 4bbd86d (Module 0, 7 lists), ae2b490 (bank 92 lists and key 2, assignments), 46ba43e (check-columns fails on a prose slot-name list); Sonnet agent. User, 2026-12-13: "can we stack goldfish snail and plants vertically?" Short lists stand as a stacked `\text{}` column (P 0.0.0.0); where the sentence gave the numbers, one display `[names] = [numbers]` (about 25 problems; the user may prefer arrow labels, docs/conventions.md); a list of six or more, or one ending in ..., said in words. Left: the `good-for` hover title still holds a sideways list.

- [x] (206) Added 2026-12-11: the user's animated right-hand model in Part 0.1 (user, 2026-12-11: "We had talked about right ahnded axis in one of the examples/exercise/sections.... This animation shows the handedness of axial system (and it's animated) Let's add to the plan to incorporate it into both the notebook and the website.").
  - The input, `inputs/2026/12/11/` (the user's, the CAehi.us Property License): `right_hand_rule.py` (`show()`, `to_html()`, `save()`: a three.js r128 model of a hand on the axes, drawn in an `<iframe srcdoc>`, three.js from cdnjs; options `mode` "fingers" (point rule: index +x, other fingers +y, thumb +z) or "curl", `hand` "right" or "left" (the left hand flips y), `view` "iso", "top", ...; buttons in the widget; z up, as our convention), `right_hand_rule_demo.ipynb` (its demo) and `right_hand_rule_corrected.png` (a still: a right hand, curl from +x toward +y, thumb +z; x green, y red, z blue).
  - Where it goes: Part 0.1's right-hand-rule cells (`right-hand-rule`, `right-hand-rule-picture`, `right-hand-rule-talk`, from (202)), next to or in place of `plot_tool`'s `right_hand_rule()` (ours, Roblox's and a flipped set; no hand). Likely: the hand first, to learn the rule (point, then curl, then the left hand), and then `right_hand_rule()`'s three axis sets, to apply it; gold coin M 0.1.10 and bank problems P 0.1.1.20 to 25 stay.
  - How: a `plot_tool` function (say `plot_tool.module0.part1.right_hand_model(mode, hand, view)`) whose value has the mimebundle plot_tool's pictures have: `text/html` (the iframe), `image/png` (a still for the PDF, the PNG above or one rendered from the model), `text/plain` (one sentence). Rule 4 does not bind plot_tool, but its code stays plain and commented.
  - three.js: the input loads r128 from cdnjs, so the model needs the internet (Colab has it; the site does too, but a CDN outage or a school filter blanks it). Better: ship three.js's minified file in the wheel next to the explorer's bundle (MIT, permissive, rule 10: its notice in `LICENSE.md`'s Third-party material and next to the file), inline it the way plot_tool inlines plotly (once per session), or keep the CDN with a still as fallback. Check that Quarto leaves the iframe and the script alone (`html-table-processing`, the plotly gotcha) and that the site's page does not jump to it.
  - On the site: the executed notebook's output carries the model, so the Part 0.1 page shows it; a site test checks it renders (a canvas inside the iframe) and the PDF shows the still. Perhaps also a standalone page next to `angle-explorer.qmd` (`save()`'s HTML), linked from Part 0.1.
  - Colors and words: the axes' colors should match `right_hand_rule()`'s and say the axis by name too (Color: never the only signal); the widget's captions in kid words, American spelling ("colours" in the input's comments becomes "colors"); "point rule" and "curl rule" are new names, to add to the Words table if the lesson uses them.
  - Before building, ask the user: (1) the code moves from `inputs/` (Property License) into `python/src/plot_tool/` (Prosperity 3.0) and the lesson (CC BY-NC-SA): is that relicensing all right (rule 6)? (2) the left hand flips y in the model but `right_hand_rule()` flips z: which one, or both? (3) the PNG still: is it ours to publish (where did it come from), and is it the PDF's picture? (4) three.js: ship it in the wheel, or the CDN?
  - Status 2026-12-11, the user's answers: (1) relicensing the model's code into `plot_tool` (Prosperity 3.0) and the lesson (CC BY-NC-SA) is all right ("yes"); (2) the model is correct as it is ("I've validated the picture, I believe the input is correct just from apparent inspection"): its left hand flips y, `right_hand_rule()` flips z, and both stay (flipping any one axis makes a left-handed set, worth saying); (3) the PNG still is gone ("I deleted the png file"), so the PDF's still is drawn by plot_tool; (4) vendor three.js ("Yes let's vendor three.js").
  - Done when: Part 0.1 shows the model in Jupyter, Colab and on the site (turnable, animated), the PDF shows a still, a site test checks it, and the guide's notes say what to do with it.
  - Done 2026-12-11: 8982ad3, 45e7f77, 9ffa72e, 72b75e6 (Sonnet agent): three.js 0.128.0 vendored in `plot_tool/static/` (pinned in package.json, checked byte for byte against npm), `right_hand_model()` (`plot_tool/module0/hand_model.py`), Part 0.1 learns the rule with the hand (point rule, curl rule, left hand) and then applies it with `right_hand_rule()`, guide 00's notes, a site test; the axes are ink-black with their names, like `right_hand_rule()`'s (the input's red, green and blue were dropped; the user may want them back). Follow-up: (212).
- [x] (210) Added 2026-12-11: a new notation for unit vectors (user, 2026-12-11: ""Part 0.3: Length..." the picture under definition of a hat has textual label that says "a_hat" instead of rendered hat on top of a. I think this makes me want to do a systematic change to update how we show a unit vector. I think the best way is to use a bold $1_v$ to show a unit vector in the direction of v, let's use a very special looking 1. Say in the introduction here that this is what physics text books use, other places they call them "u_v" or "norm_v" or "v^hat", but in our book, we use $1_v$. plan this change, since all chapters needs it. Later in introduction of norm's, we can introduce the method of computing normalized vector/matrices using numpy or pytorch, but not at this stage, at this stage just show computation."; then: "so new version shall show 1 with a sub-a instead of a-hat please"; "no no no, 1_a only for unit vector in direction of a, 1_b is unit vector in direction of b vector. 1_{a vertical numerical vector} for illustrative purposes...").
  - The rule: the subscript names the vector the unit vector points along: $\mathbb{1}_{\mathbf{a}}$ is the unit vector in the direction of $\mathbf{a}$; $\mathbb{1}_{\mathbf{b}}$ that of $\mathbf{b}$; and, to illustrate, a written-out column as the subscript, $\mathbb{1}_{\left[\begin{smallmatrix} 3 \\ 4 \end{smallmatrix}\right]}$. Pictures label the arrow the same way (a 1 with subscript $\mathbf{a}$, drawn as math, `r"$\mathbb{1}_{\mathbf{a}}$"`), never the text "a_hat".
  - Today (2026-12-11): $\hat{\mathbf{a}}$ appears only in Module 0 (22 in the book, 14 in guide 00), the bank (7) and its key (8), and the assignments that copy them; Modules 1 to 5 have none. `docs/conventions.md`: the Fonts table row "Its unit vector (length 1) | `\hat{\mathbf{a}}` | bold with a hat", the Words row "unit vector, normalize ... written $\hat{\mathbf{a}}$ ("a hat")", and the rule "The hat means a unit vector, and only that". The cheat sheet's unit-vector row ((205): $\hat{\mathbf{a}} = \mathbf{a} / \lVert \mathbf{a} \rVert$). Picture labels: cell `e39db699` draws `label="a_hat"` (the user's sighting). Code names: `a_hat`, `b_hat`, `c_hat`, `d_hat`, `my_hat` (40 uses in Module 0).
  - The glyph ("a very special looking 1"). Candidates, each to be seen in all four renderers (Jupyter and Colab: MathJax; the site: Quarto's MathJax; the PDF: LuaLaTeX; `check-latex`: KaTeX): $\mathbb{1}$, double-struck (KaTeX and matplotlib draw it; LaTeX's `\mathbb` has capitals only, so the PDF needs `bbm` or `dsfont`, `\mathbbm{1}`/`\mathds{1}`, or the Unicode 𝟙 through `unicode-math`; a MathJax macro can map one name to it); $\boldsymbol{1}$, bold (works everywhere, but looks ordinary). A course macro, say `\unit{\mathbf{a}}`, would let the glyph change in one place, if every renderer can be given it (MathJax macros in Jupyter and Quarto, a LaTeX preamble in the PDF); otherwise the lessons write the glyph out. matplotlib's mathtext draws `\mathbb{1}` as a thin outline (seen 2026-12-11).
  - Questions for the user before building: (1) **What the lesson says about other books.** Physics books mostly write the hat ($\hat{\mathbf{x}}$, $\hat{\mathbf{r}}$) or $\mathbf{e}$; a 1 with a subscript is rare there, so the lesson cannot say physics books use $1_{\mathbf{v}}$. Suggested: "Physics books and many others write $\hat{\mathbf{v}}$ ("v hat"); others write $\mathbf{u}_{\mathbf{v}}$, $\mathbf{e}_{\mathbf{v}}$ or "the normalized $\mathbf{v}$". In this book we write $\mathbb{1}_{\mathbf{v}}$." (2) **Clashes.** In many linear algebra and machine learning books, bold $\mathbf{1}$ is the vector of all ones, and double-struck $\mathbb{1}$ with a condition is the indicator (1 when true, 0 when false), which an ML class may use; the lesson could say so once, or the glyph could avoid both. (3) **Which glyph**, after seeing the candidates rendered. (4) **Code names**: keep `a_hat` in code, or `unit_a` / `one_a` to match.
  - Scope once answered: Module 0 (Part 0.3's definition and its introduction with the sentence about other books, every use after it, the cheat sheet row, picture labels), guide 00, the bank and key (then `make assignments`), `docs/conventions.md` (Fonts, Words, the hat rule: "a hat in other books may mean a unit vector or an estimate"), vecdraw/plot_tool labels, perhaps a `check-latex` rule that no lesson writes `\hat{\mathbf{`. Modules 1 to 5 follow when they need unit vectors.
  - Not now: computing a normalized vector or matrix with a library (NumPy, PyTorch) waits for the lesson that introduces norms (user); Module 0 keeps showing the computation, each entry divided by the length, `a / np.linalg.norm(a)`.
  - Status 2026-12-11, the user's answers: (1) Part 0.3 says "Physics books and many others write $\hat{\mathbf{v}}$ ("v hat"); others write $\mathbf{u}_{\mathbf{v}}$, $\mathbf{e}_{\mathbf{v}}$ or "the normalized $\mathbf{v}$". In this book we write $\mathbf{1}_{\mathbf{v}}$."; (2) the glyph is the **bold 1**, `\mathbf{1}_{\mathbf{a}}` (works in every renderer; no extra LaTeX package); (3) the clash: "I think a bold one without subscript is quite distinguishable from a bold one with subscript" (the all-ones vector is a bare $\mathbf{1}$; ours always has a subscript; bold also avoids the double-struck indicator); the main session suggested no sentence in the lesson and one line in guide 00 for teachers who know the all-ones $\mathbf{1}$; (4) code names become `unit_a`, `unit_b`, ... (no `_hat` in code).
  - Package: one agent (Sonnet; Module 0), after the user's answers; the user looks at the rendered Part 0.3 first.
  - Done when: no lesson, picture or convention writes a unit vector with a hat, every renderer shows the chosen 1, and Part 0.3 says once what other books write.
  - Done 2026-12-11: 37e44c4, c253ffc, 2074f2d (Sonnet agent; the book and guide commits squashed so the guide's key passes): Module 0, guide 00, the bank and key (assignments regenerated); Part 0.3's sentence on other books and the column-as-subscript example; picture labels in math; `unit_a` names; `docs/conventions.md`; `check-latex` fails on a hat over a bold vector except in a cell marked `<!-- check-latex: hat shown on purpose -->`. Also 30c81db: the PDF footer's version moved beside the page number (it overlapped the copyright line).
- [x] (199) Added 2026-12-08: in the seven-segment display examples, the top bar is index 0, not 1 (user, 2026-12-08: "the 7-segment display examples the top bar should have index '0' not '1', log this request don't change it"). Logged only: nothing changes until the user asks.
  - Today Module 0 numbers the bars by entry, 1 to 7 ("Entry 1 is the top bar. Entries 2 to 6 go clockwise ... Entry 7 is the bar in the middle"), and `draw_digit(digit, numbers=True)` writes 1 to 7 on the bars (`python/src/vecdraw/__init__.py`, its docstring says "entry number, 1 to 7"). The request would number them 0 to 6, Python's indices, so the picture matches `digit[0]`.
  - Touches: Module 0's digit cells (the agreement paragraph, "without each bar's entry number", the coin templates for 2 and 8), the slot/entry check cell, teacher guide 00, the bank and key's digit problems (then `make assignments`), `draw_digit`'s labels and docstring, and its tests. Settles the open wording question "entry number" vs "slot numbers" for the digit picture in favor of indices. Fits (195): call them indices, not entries, once they start at 0.
  - Done when: the user says to make the change, and every digit picture, its text and `draw_digit` agree on 0 to 6.
  - Done 2026-12-11: 6b45068 (Sonnet agent; built at the user's "Build all five", 2026-12-10).
- [x] (200) Added 2026-12-08: Part 0.1 should name the subtraction of points as element-wise (user, 2026-12-08: log the example where "With a partner. One of you says a column of two numbers, top number first. The other says it ..." should say "This is element-wise subtraction"). Logged only: nothing changes until the user asks.
  - The quoted **With a partner.** is the last paragraph of cell `call-it-a-point` (say a column as a point and as a move) and has no subtraction in it. The next cell, `pq-move`, is where $\mathbf{q} - \mathbf{p}$ is first computed, "computed one slot at a time"; the sentence most likely goes there, tying it back to Part 0.0's element-wise (entry-wise, componentwise) operations. Confirm the spot with the user when making the change.
  - Also check "one slot at a time" against the (195) wording ("entry by entry", or simply "element-wise"), and the guide's matching text (`f036ce85`) and Part 0.1's bank problems on moves between points.
  - Done when: Part 0.1 says the subtraction is element-wise where the user wants it.
  - Done 2026-12-11: 23f3f68 (Sonnet agent; built at the user's "Build all five", 2026-12-10).
- [x] (201) Added 2026-12-08: in Part 0.1's picture that draws $\mathbf{q} - \mathbf{p}$ twice (cell `pq-from-home`, after the text "Now draw $\mathbf{q} - \mathbf{p}$ twice in one picture: once from $\mathbf{p}$ to $\mathbf{q}$, as the answer to the subtraction, and once starting at the origin"), the higher copy, from $\mathbf{p}$ to $\mathbf{q}$, could be labeled with a dot-dashed "$\mathbf{p}$ +" in front of a solid "$\mathbf{q} - \mathbf{p}$" (user, 2026-12-08: "to show that that's the one that's added to p, it's located there, and does that. but the vector "(q-p)" is from origin. still logging my comments no changes."). Logged only: nothing changes until the user asks.
  - The idea: the vector $\mathbf{q} - \mathbf{p}$ itself is the arrow from the origin; the copy sitting at $\mathbf{p}$ is that vector added to $\mathbf{p}$, which is why it ends at $\mathbf{q}$. The dot-dashed "$\mathbf{p}$ +" says where it was put and what it does.
  - Today both copies are labeled "q - p", by `draw_arrow(p, q, ..., label="q - p", label_at="middle")` and `draw_vector(q - p, ..., label="q - p")`. `draw_arrow` and `draw_vector` take one plain label, so a label with a dot-dashed part and a solid part needs new drawing code in vecdraw (rule 4: plain loops and names, a comment per idea), or two labels placed side by side. The text before the cell, the guide's "The story, said out loud." (`f036ce85`) and Check yourself [0, 1, 0]'s "lands on" print may want the same words.
  - Pairs with (200) (element-wise subtraction), the user's other comment on this part. The user expects more changes to Part 0.1 "to establish a firm understanding".
  - Done when: the user says to make the change, and the picture and its text show the copy at $\mathbf{p}$ as $\mathbf{p}$ plus the vector from the origin.
  - Done 2026-12-11: 23f3f68 (Sonnet agent; built at the user's "Build all five", 2026-12-10).
- [x] (203) Added 2026-12-08: in Part 0.1, where "my house plus the school" lands nowhere, more words advising kids to add vectors carefully and to make sure a sum has a meaning (user, 2026-12-08: "more verbiage adivsing student to add vectors carefully, make sure they have meaning (in the section where we show "my hosue" + "school" ends up no where"). Logged only: nothing changes until the user asks.
  - Where: cells `points-and-moves-more` ("NumPy will happily add two points too, but the answer rarely means anything"), `house-plus-school` (the picture with the **?**) and `house-plus-school-talk` ("nothing in the story lives there ... That is why "point $+$ point" is missing from the table above"), after the table of point $-$ point, point $+$ vector, vector $+$ vector in `points-and-moves`.
  - What to add: a short piece of advice in kid words: before adding, ask what each vector means (a place or a move) and what the sum would mean; NumPy adds anything of the right size and never says whether the answer makes sense, so that check is the kid's job. Perhaps a quick **On paper.** or Check yourself that sorts a few sums into "means something" and "means nothing", with the table as the guide; and the teacher guide's note on why (the sum of two points changes when the origin moves).
  - Mind the reading runs (`check-active`, at most 3 paragraphs in Module 0) and feed the bank (section 0.1's problems on which sums mean something, then `make assignments`).
  - Done when: the section tells kids to check that a sum means something, with an active bit, and the guide and bank follow.
  - Done 2026-12-11: 33ead18 (Sonnet agent; built at the user's "Build all five", 2026-12-10).
- [x] (204) Added 2026-12-08 (first numbered (203), which another session had just given to the "my house plus the school" item; renumbered the same day): more copies of the same move in Part 0.1's "same vector" picture (user, 2026-12-08: "log that "The same move can start anywhere. It is still the same vector." the picture below it can draw a few more red vectors of "the same vector", even one starting at the end of another."). Logged only: nothing changes until the user asks.
  - Where: the markdown cell `6c42933f` ("The same move can start anywhere. It is still the same vector.") and the code cell under it, `7fffb3be`, after the car-and-gas-station cell `ef503245` (`move = q - p`, which is $\begin{bmatrix} 3 \\ 4 \end{bmatrix}$).
  - Today the picture has two arrows on `new_grid(8)`: `draw_vector(move, label="from home")` and `draw_vector(move, start=(-6, -5), label="same move")`. With no `color=`, vecdraw's cycle (`COLORS`) makes the first blue (`#0072B2`) and the second vermilion (`#D55E00`), the "red" the user means.
  - The change: a few more copies of `move` at other starts, all in the "same move" red (pass `color=` so the cycle does not give each a new color), and one that starts at the tip of another, tip to tail. `draw_vector` returns the tip (`start + v`), so the tip-to-tail copy can start from the value the earlier call returns: `tip = draw_vector(move, start=(-6, -5), ...)`, then `draw_vector(move, start=tip, ...)` (from $(-6, -5)$ to $(-3, -1)$, then to $(0, 3)$). Pick starts so every arrow stays on the grid (it runs from -8 to 8) and none overlaps another.
  - Labels: likely only one or two labeled ("same move"), so the picture is not crowded; the tip-to-tail pair previews adding a move to itself ($2\mathbf{m}$, Part 0.2's scaling), which the text could say in a sentence, or leave for later. The guide's notes for this cell may want the same words.
  - Done when: the user says to make the change, and the picture shows several red copies of the move, one starting where another ends.
  - Done 2026-12-11: c5e7cc8 (Sonnet agent; built at the user's "Build all five", 2026-12-10).
- [x] (195) Added 2026-12-08: "indexing", not "counting" (user, 2026-12-08): an ordinal that starts at 0 (Modules, Parts, coins, Python's `[0]`) or at 1 (entries) is an index; "count" means how many. Module 0's section becomes "Indexing from 0 or from 1, counting from 1" (renamed again by the user, 2026-12-08, with a table of index, entry and count), with the memory hook "If we say *Part*, that is indexing from 0. If we say *entry*, that is indexing from 1. Python indexes from 0.", and the lessons say often that two ways of indexing exist and that indexing from 0 is the more common one. "Count(ing) from 0/1" also appears in Module 1 and its guide, Module 5 and its guide, the bank and its key, and vecdraw's docstrings.
  - Status 2026-12-08: AGENTS.md, `docs/conventions.md` and the tools (with the text the assignments generator writes) say "indexed from" (Task 0). The lessons change with their (194) package. Done when: no lesson, guide, bank or docstring says "count(ing) from 0" or "from 1" for an ordinal.
  - Done 2026-12-10: every lesson with (194); the last ordinal, `plot_tool`'s "check number 22", in e2215e2.


### Content

- [x] (223) Added 2026-12-15: problem banks for every module, then their assignments (user, 2026-12-15: "please also enqueue the work of making problem banks for each part and then assignments after that. I'm going to bring over the Caheius problem bank for your reference, but definitely follow our project rules/format/ordering of problems when you incorporate them."; then: "you might want to use a subagent to distribute it's problems").
  - The user's collection is at `/yolo/linear_algebra_problems.tex`, outside the repository ("Challenging Linear Algebra Problems by Topic", 15 sections, about 125 problems, CAehi.us Property License). A distribution map, each problem's idea to a course section with a difficulty and an Assumes code, is kept outside the repository too. Open questions for the user: is it The CAheius Matrix Problems, and does the chapters 1 to 3 limit apply (which sections); how to credit it in the keys.
  - Steps: `part_1_problem_bank.ipynb` to `part_5_problem_bank.ipynb` and their keys, by the bank rules (sections mirror each book's deepest sections, 12 to 36 problems each, the staircase of number kinds, precision traps, Assumes codes, ideas only from the collection, credited); `make assignments` for every module; Module 5 with Opus (user, 2026-12-09).
  - Done when: every module has a bank, a key and assignments, `make check` passes, and the user has looked at each module's.
  - Done 2026-12-16: banks with keys and assignments for every module: Module 1 (501a0f0, 337 problems), Module 5 (b8c04c5, 501; Opus), Module 4 (c36994b, 163), Module 2 (be766b2, 138), Module 3 (9952910, 228); all assignments regenerated in one draw (bcbf8d6, 85 assignments); 1911 problems in all. Ideas from The CAheius Matrix Problems chapters 1 to 3, restated and credited (maps outside the repository, /yolo/book-extract/). Left for the user: star shares above 30% in Modules 1 and 3; hand-written key prose not machine-checked; Module 5's four defaults (variants in the practice sections, fewer stars from 5.6, letter answers as text, gallery names only in the key); P 5.6.1.6's notes wrongly say Silent; Module 2's book says "span" in Part 2.2's Silly time before naming it.

- [x] (209) Added 2026-12-11: list methods in the indexing section (user, 2026-12-11: "In the section that introduced index 0 or 1, count from 1. It might be fun/challenging to show them python array's `index(___)` function "Ask python what the index of 5 is, and it says...", show `arr[arr.index(5)]`, etc... and then point out to them the arr.count() method, and further down mention .sort() .reverse(). Maybe in a mastry coin.").
  - Where: Module 0, `### Indexing from 0 or from 1, counting from 1` (cells `counting` to `counting-games`), as a coin of Part 0.0 (appended after its last coin, no renumbering; a gold coin, or a "Beyond the coins" problem), with its template cell, a key row in guide 00 and `TEMPLATE_ANSWERS`.
  - The catch: the section's vectors are NumPy arrays (`knight = np.array(...)`), and a NumPy array has no `.index()`, `.count()` or `.reverse()` (only `.sort()`). These are methods of a Python list, so the coin uses one: `stats = [5, 8, 3, 5, 6]`, or `list(knight)`. Say in one sentence that a list is Python's own kind of list and an array is NumPy's.
  - The fun parts: `stats.index(8)` answers with an index, and `stats[stats.index(8)]` gives 8 back; `stats.index(5)` gives the first 5 only; `stats.count(5)` is 2, which is counting (how many), not indexing (which one), the very difference the section's title makes; `stats.sort()` and `stats.reverse()` change the list itself and answer `None`, so `print(stats.sort())` prints `None` (a good trap for a gold coin). Predict, then run.
  - Feed the bank: a few problems in section 0.0.4 (ids appended), key rows, then `make assignments`.
  - Done when: the coin and its template are in Part 0.0, the guide's key checks it, and the bank has the new problems.
  - Done 2026-12-13: 5d82cbf, df6ae97 (gold coin M 0.0.10 and its key), 78d9f9e (P 0.0.4.16 to 21, key), 77a2c6a (assignments); Sonnet agent. Built on the user's "build everything" (2026-12-13). For the user: the template is fuller than a gold coin's usual start, and lists are only taught in the coin.

#### Module 0

##### Getting to know the notebook

- [x] (59) Module 0, near the setup cells, where the reader is getting used to notebooks: a small section on the notebook itself (2026-11-20).
  - Colab and Jupyter, simply: Colab is a Google product that runs notebooks on the web; Jupyter runs them on your own computer or server. The same notebook works in both.
  - Use the proper name: `%guess_first` and `%%your_turn` are **notebook magic commands** (one `%` for a line, two for a whole cell), not Python. Let the reader try each one right there ("here, try this and that with it").
  - Move the `%guess_first` introduction from Part 0.0's calculator section into this section, and mention `%%your_turn` before its first use in Part 0.2. Also the "Keep your work" note may move here. Update teacher guide 00's Conventions to match.

##### Part 0.0: What is a vector?

- [x] (138) Review 2026-11-22: code comments that name slots use square brackets too, like the prose (AGENTS.md: slot-name lists are written in brackets): `# x, y, z in studs.  y is up.` becomes `# [x, y, z] in studs. y is up.` Found 2026-11-22 in Module 0: `9c4f93a5` and `your-turn-color-cell` (`# red, green, blue` -> `# [red, green, blue]`), `760169e9` (`# pepperoni, mushroom, olive`, `# cups of flour, eggs, cups of milk`), `5bd7009c` (the studs comment), `15a1bb8f` (`# meters, seconds`, and its `# kilometers, minutes`). Leave `# 3 steps east, 4 steps north` (it describes this move, not the slot names). Check Modules 1 to 4 and the teacher guide the same way, and add the rule to AGENTS.md's Symbols bullet on slot-name lists ("in prose, tables, hover hints and code comments").
- [x] (139) Review 2026-11-22: introduce the bracketed list of entry names as a **name vector** (or "column name vector"): [name of entry 1, name of entry 2, ...], such as [strength, stealth, armor, magic, luck] for the Knight and [x, y, z] for a Roblox spot. Place it in Part 0.0's "Position names: reaching into vectors", where entries and components are named, and use the word wherever a slot-name list appears (prose, tables, hover hints, code comments; ties to (138)).
  - Decided 2026-11-22 (user): just call it a **name vector**, and show one typed out, `name_vector = ["height", "weight", "age"]`; it may simply be obvious. (Its entries are words, not numbers; say so in one plain sentence, without making a puzzle of it.) Kids who find it confusing get the help appendix of (150).
  - Tension to resolve in the wording: Part 0.0 says a list earns the name **vector** only when adding two of them slot by slot means something, and two name lists cannot be added. Options: (a) call it a **name vector** anyway and say so in one sentence, as a small puzzle for kids ("Is a name vector really a vector? Try adding two of them."); (b) call it a **name list** or **slot names**, which keeps the definition clean; (c) use the machine-learning words the kids' ML class uses: **feature names**, or **column names** for a table of vectors (the "column name vector" fits a table whose rows are vectors, as in later modules and in pandas). Recommendation: (a) with (c) mentioned once, since the puzzle teaches the definition. Ask the user.
  - Code: a name vector in Python is a plain list of strings, `knight_names = ["strength", "stealth", "armor", "magic", "luck"]`; `knight_names[0]` gives the name of entry 1, a nice **Try it.** next to `knight[0]` (ties to (113)).
  - AGENTS.md's Words table: add the row once decided.
- [x] (143) Review 2026-11-22: a section of its own early in Module 0, "Counting from 0, counting from 1", that makes a big deal of the three kinds of counting (AGENTS.md has the table): chapters, sections and subsections count from 0 (Module 0, Part 0.0, coin M 0.1.0, Deep 0); Python's indexing counts from 0 (`knight[0]`); math entries and subscripts count from 1 (entry 1, $v_1$). Place it right after "Position names: reaching into vectors" and the first `knight[...]` cell, so kids have a vector and Python indexing in hand; the memory hook goes here. About 10 exercises, mixed kinds ((111)'s labels), easy first:
  1. **On paper.** The Knight is $[9, 3, 8, 1, 5]$. What is entry 1? What is `knight[1]`? (9, then 3: not the same!)
  2. **Try it.** `%guess_first knight[0]`, then `%guess_first knight[4]`: which entries are they?
  3. **On paper.** Fill in a table for a 5-slot vector: entry 1 to 5 in one row, the Python index under each (0 to 4).
  4. **Try it.** `len(knight)` is 5. What is the last Python index? What is the last entry's number? Check with `knight[len(knight) - 1]`.
  5. **Try it.** Run `knight[5]` and read the error (IndexError): why is there no `knight[5]`? (A kind note before it: errors are fine here.)
  6. **On paper.** The trap: for $\mathbf{v} = [7, -2, 5]$, what is $v_2$? What is `v[2]`? (-2, then 5.)
  7. **With a partner.** Speed round: one says "entry 3", the other answers "index 2"; then swap, "index 0", "entry 1".
  8. **On paper.** Module 0 has Parts 0.0 to 0.6. How many parts is that? (7: the fence-post puzzle.) Which is the second part?
  9. **Silly time.** Elevators: in many countries the ground floor is floor 0, in others it is floor 1. Which floor counting do the parts of this course use? And how old is a baby in its "first year"? (0: ages count from 0 too.)
  10. **Try it.** Fix the bug: `print("strength is", knight[1])` prints the stealth. Make it print the strength. (A `___` skeleton, item (129).)
  - Reinforce the conversion both ways with real small numbers, never a letter: $v_1$ is `v[0]`, $v_2$ is `v[1]`, $v_3$ is `v[2]`; and `v[0]` is $v_1$, `v[2]` is $v_3$ (user, 2026-11-22). Kids should be able to do it in their heads, very easily. So most of the 10 exercises are drills of exactly this, in both directions, with numerals 1, 2, 3 (at most 5): "Write $v_3$ in Python." "Which entry is `v[1]`, as math?" A small two-column table on paper ($v_1$ | `v[0]`, ...) that kids fill in, then a **Try it.** that checks it with `print("v_2 is", v[1])`. This numerals-only rule is for this subsection only (user, 2026-11-22); elsewhere letters are fine. The general rule "$v_i$ is `v[i - 1]`" goes in the teacher guide.
  - Then: Mastery Coins for the section (bronze: index to entry and back; silver: the trap; gold: write `entry(v, i)` that returns entry $i$ using Python's `[i - 1]`), with template cells ((130)). Teacher guide notes and answers; "Check the key" entries.
  - Do it after, or together with, the renumbering of (142), so the section's own examples (coin names, Deep numbers) already count from 0.
- [x] (62) Review 2026-11-20. Reword the definition: "A vector is a list of numbers in which each slot always means the same thing" suggests that a different number changes the meaning. Better: "each slot is always a number about the same thing". Then elaborate: the first number of a Knight vector is always its strength. It could be big (100), small (0.1), or even nonsense (-1); it is up to us to put useful data into vectors and to read their values sensibly. Space it out, or show the example as a small table with an extra column of notes, if that reads more clearly. Teacher guide 00, Part 0.0's "The idea", to match.
- [x] (63) Review 2026-11-20. Replace "### The order is a promise" (confusing) with "### Position names: reaching into vectors": how we name the positions in a vector.
  - Coordinates with one-letter names $(x, y, z)$: the **x-coordinate**, also called the **x-component**.
  - Other vectors: "the strength component of the Knight".
  - Counting positions: mathematicians count **entries** from 1 (1st entry, 2nd entry, ...).
  - In this course, by name: "the strength of Knight $\mathbf{k}_1$", or, if that is confusing, "the strength entry of the Knight vector $\mathbf{k}_1$". Later chapters may use the other names; they all mean the same thing: how to get to one number inside a vector.
  - Keep what the old section said: $(3, 4)$ and $(4, 3)$ are different spots, and red against blue.
  - Decided 2026-11-20 (words): "slot" is fine in the introduction, but the course moves toward **entry $i$** for a position's number and **-component** or **-coordinate** when being precise and formal. When relaxed, "the strength of Knight $\mathbf{k}$" formally means "the strength-component of the Knight vector $\mathbf{k}$". This is where a reader looks up "entry 5 of $\mathbf{v}$": entries are counted from the front, starting at 1, so the first number in a vector is entry 1. Make it obvious, so new learners do not mix it up with part numbers. A memory hook: "If we say *Part*, that is counting from 0. If we say *entry*, that is counting from 1." Entry 1 is Python's `[0]`; say so where code first reaches into a vector.
  - AGENTS.md: add entry, component and coordinate to the Words table (with the rule above and the memory hook), and update "Counting starts at 0" to name the one exception, entries.
- [x] (64) Review 2026-11-20. Chapter 0 may be more wordy. The calculator cell's comment: `# ** means "to the power of": 2 ** 5 is five 2s multiplied, 2 * 2 * 2 * 2 * 2`. And open the section with a square root as an example (for instance `np.sqrt(25)`: which number times itself makes 25?), which Part 0.3 needs later.
- [x] (65) Review 2026-11-20. The seven-segment digit needs more words on how seven numbers describe a digit, and a picture with each bar labeled by its position number.
  - [x] (66) Draw the labeled digit. The user remembers it from a summer chat; it is not in this repository's history (107 commits, all branches), the `linalg-circle` folder, or any Claude Code transcript here (searched 2026-11-20), so rebuild it from the description: the seven bars drawn faintly, each with its small entry number (1 to 7, counting from 1 as entries do, see (63)) placed on the bar. Then a small example, the digit 1, lit, with the small numbers still showing on every bar. Either a `labels` option on `draw_digit` (plain code, rule 4, with a test) or one drawing in the lesson. (The user said "8-segments": check whether a decimal point is meant; the vector has 7 slots today.)
  - [x] (67) The lesson text and the labeled picture before "Before you run it: which digit is this?"; check coin M 0.0.7's wording and its answer against the labels.

##### Part 0.1: Vectors as moves

- [x] (0) Lesson 0: introduce the word "heading" early, where vectors first mean a direction
  Where a vector is first read as a direction (Part 0.1, "Vectors as moves", or near it), name it: a vector's **heading** is the way it points, a direction taken *from a position*, and that position is itself a vector. Today "heading" first appears in Part 0.3 ("speed times heading") and then in Deep 9 (heading and facing), with no early introduction.
  Purpose: start the intuition that runs from direction to position. Converting a direction vector (from $\mathbf{0}$ toward point $\mathbf{p}$) into a position (point $\mathbf{p}$) means moving from the origin along that direction: $\mathbf{0} + \mathbf{v} = \mathbf{p}$. A vector can itself be a position.
  - [x] (4) Settle what "heading" means. Decided 2026-11-19: admit that people use the word two ways. A ship's captain orders a heading as an angle, measured from a fixed direction such as north on a compass; and people often call a velocity "the heading". In our documents we say either that something is **heading (or headed) in the direction of** a vector $\mathbf{v}$, of any length, or that **the heading** is the length-1 vector for that direction. Deep 9's first output, which can be shorter than 1 or $(0, 0)$, is therefore not called a heading.
  - [x] (5) Write the definition in Part 0.1, bold where defined and explained in plain words (AGENTS.md Style, Words). Likely next to "One list of numbers, two ways to read it".
  - [x] (6) Tie the later uses back to it: Part 0.3's "speed times heading" and Deep 9's heading and facing.
  - [x] (7) Add "heading" to the Words table in AGENTS.md, in the same commit as (5).
  - [x] (8) Teacher guide 00: mention the word in the Part 0.1 lesson notes.
- [x] (68) Review 2026-11-20. Pictures earlier: today a screen of reading comes before the first drawn vector. Show $\mathbf{P}$, $\mathbf{Q}$ and the move $\mathbf{Q} - \mathbf{P}$ as colored, labeled arrows near the start, and talk about them together. Then draw $\mathbf{Q} - \mathbf{P}$ again starting at home: as a direction its meaning on its own is clear, but "how to get from $\mathbf{P}$ to $\mathbf{Q}$" no longer shows. These are illustrations that match what Part 0.2 explains in detail later.
- [x] (137) Review 2026-11-22: Part 0.1's first picture (cell `pq-picture`): the arrows $\mathbf{P} = [1, 2]$ and $\mathbf{Q} = [4, 6]$ are too close together (from home they point about 63 and 56 degrees, so they nearly overlap). Choose points that point clearly different ways but keep the move $\mathbf{Q} - \mathbf{P} = [3, 4]$, so the rest of Part 0.1 (the move [3, 4], the heading paragraph, the length 5 in Part 0.3) stays the same. Candidates, all with non-negative coordinates so the subtraction stays easy: $\mathbf{P} = [1, 0]$, $\mathbf{Q} = [4, 4]$ (0 and 45 degrees apart, but $\mathbf{P}$ lies on the axis line); $\mathbf{P} = [2, 0]$, $\mathbf{Q} = [5, 4]$ (0 and 39 degrees); or allow a negative entry, $\mathbf{P} = [-2, 1]$, $\mathbf{Q} = [1, 5]$ (153 and 79 degrees, very clear, but $1 - (-2)$ is harder for an early example). Look at each picture before choosing. Update every place that names this P and Q: the text "The move from $\mathbf{P} = [1, 2]$ to $\mathbf{Q} = [4, 6]$ ...", the car and station cell, the "heading toward" sentence in "Which way is it headed?", and teacher guide 00's Part 0.1 worked example 1. Also cut the caption's promise "you will meet both properly in a moment" (item (110)): say in one line what `new_grid` and `draw_vector` do, right there.
- [x] (69) Review 2026-11-20. Draw "my house plus the school" (adding two points), with the landing spot marked "?".

##### Part 0.2: Adding, subtracting and scaling

- [x] (1) Lesson 0: a short "clarification" section after vector addition: one written vector, two meanings
  After element-wise addition is introduced (Part 0.2), add a small section that clarifies what a vector written in parentheses, such as $(3, 4)$, means. **As a direction:** a dot starting at $\mathbf{0}$ that takes each axis one at a time, moving the amount written in that slot. **As a point:** where you land when you go from $\mathbf{0}$ in that direction, worked out by element-wise addition, $\mathbf{0} + \mathbf{v} = \mathbf{p}$.
  Could instead sit early in the lesson; decide when writing it. Keep it short, and link it to item (0)'s "heading".
  - [x] (9) Compare with Part 0.1's existing "One list of numbers, two ways to read it". Decided 2026-11-19: extend that section (the one-axis-at-a-time walk, "headed in the direction of"); then one short piece in Part 0.2 right after "Does the order matter?" with $\mathbf{0} + \mathbf{v} = \mathbf{p}$ and the routes of (2).
  - [x] (10) Add what is new: the direction read one axis at a time, each slot's amount in turn.
  - [x] (11) Write $\mathbf{0} + \mathbf{v} = \mathbf{p}$ as element-wise addition, once addition has been taught.
  - [x] (12) Maybe a picture: `draw_path` walking each axis in turn, then the arrow from home; predict, then run.
- [x] (2) Lesson 0: show the associative property of vector addition with directions and destinations
  Build on item (1): several directions can be added first and then started from $\mathbf{0}$, or walked one at a time from $\mathbf{0}$, and every way reaches the same final destination, e.g. $(\mathbf{0} + \mathbf{u}) + \mathbf{v} = \mathbf{0} + (\mathbf{u} + \mathbf{v})$. A picture with two or three routes to the same point would make the build-up from direction to position "click".
  Check against existing material first (Part 0.2's "Does the order matter?" and the teacher guide's note on rules kids already know) so it extends rather than repeats them.
  - [x] (13) Read what exists: Part 0.2's "Does the order matter?" (order, not grouping) and the teacher guide's "Why this is easy" note (grouping does not matter, among five rules). Plan the extension.
  - [x] (14) A picture with two or three routes to the same point; a code cell with a prediction before it.
  - [x] (15) The prose that links it to (1): add the moves first and start from $\mathbf{0}$, or walk them one at a time.
  - [x] (16) Decided 2026-11-19: no new Mastery Coin and no "Beyond the coins"; the short Part 0.2 piece with a picture is enough.
  - [x] (17) Teacher guide 00: lesson note, and answers if (16) adds a problem.
- [x] (70) Review 2026-11-20. More pictures early in Part 0.2: adding tip to tail, subtracting and scaling, drawn next to the formulas; and the difference again, now with the detailed explanation that Part 0.1's picture (68) previewed.
- [x] (71) Review 2026-11-20. "Does the order matter?" needs a picture: $\mathbf{a}$ then $\mathbf{b}$, and $\mathbf{b}$ then $\mathbf{a}$, meeting at the same corner. Decided 2026-11-20: it goes after the "Your turn" (`%%your_turn 0.2.1`, draw $\mathbf{b}$ first), so it does not answer it before the kid tries.
- [x] (72) Review 2026-11-20. The triangle inequality in the Mastery Coins, in two steps.
  - [x] (73) Mastery Coins 0.2, where addition is defined: a qualitative coin, "Does the straight path look shorter than the two legs?" New id M 0.2.12 (add, never renumber), with an answer-key row.
  - [x] (74) Mastery Coins 0.3, after length: the same question with numbers, pointing back to M 0.2.12. New id M 0.3.11, with an answer-key row. Teacher guide: coin count 71 to 73 (opening and "What changed"); connect to Deep 4 and Deep 8, which already explore it.

##### Part 0.4: The inner product

- [x] (75) Review 2026-11-20. After the 2-slot example, the general definition: for $(a_1, a_2, \dots, a_k)$ and $(b_1, b_2, \dots, b_k)$, $\langle \mathbf{a}, \mathbf{b} \rangle = a_1 b_1 + a_2 b_2 + \dots + a_k b_k$. These subscripts count from 1 like the $L_p$ section's $v_1, \dots, v_n$; say once how they match Python's `[0]`, `[1]`, ... (ties to (63)). Teacher guide Part 0.4 to match.

##### Part 0.4 and Part 0.5: inner product practice

- [x] (182) More inner-product exercises, from the worksheet the user's kids have been using (user, 2026-11-25: "now that we have an understanding of the importance of familiarity with inner product, let's revisit the inner product section and put in more exercises ... a kid would do a few of these until they become familiar"). Sources, internal only (never cited, linked or quoted in course material; ideas and number choices may be reused, wording and notation rewritten in the course's): `inputs/2026/11/25/An Inner Product Worksheet.pdf` and `Inner Product Chat.txt`.
  - The worksheet: a reference page, then one 5-task template applied to each of 24 pairs (#11, #12 crossed out): the lengths, the unit vectors, the raw inner product, the inner product of the unit vectors, and the raw one divided by both lengths (two routes that must agree; each unit vector must have length 1). 2D up to 8D, small integers, a few with $\sqrt3$. The pairs are chosen so every length is whole or cancels: of 22 live problems, 11 give exactly 0 (right angles off the axes, such as $[12, 15, 16]$ and $[20, 0, -15]$, $[7, 5, 5, 1]$, $[3, 1, 1, 1, 1, 1, 1, 1]$ and $[1, -3, -1, -1, -1, 1, 1, 1]$), 4 give 1, 3 give $-1$, the rest 0.5, 0.96, $-0.192$, $8/9$. The chat's decisions (user's words): "easy inner product before and after normalization exercise, hopefully integers"; "is there a round number version in 3D?", "3 or higher dimensions"; "The child can do prime factorization", so "some examples can be kept with square roots and factors in the intermediate steps to end up whole numbers at the end"; lengths with only 2s and 5s give clean decimals; round late.
  - What the course has now: Part 0.4's coins M 0.4.0 to M 0.4.4 are about five plain inner products by hand, nothing by hand beyond 3D, one right angle (in 2D), no Check yourself, no Beyond the coins; Part 0.5 has both routes once ([3, 4] and [8, 6], M 0.5.5) and the random cosines.
  - **Why** (user, 2026-11-25): "'do a few more' means these are easy that younger kids, once learned mechanism, are eager to complete for fun... What I wanted to illustrate is a systematic and very patient guidance for human child to learn things, sometimes by repetition based on skills they've already mastered (integer/rational/radicals). This was important because now I can teach the child matrix multiplication with the satisfied knowledge that they can do inner product very well." So the practice is not a test and not filler: a long, gentle staircase of problems a kid can already do with the arithmetic they own (whole numbers first, then fractions and decimals, then square roots that cancel), done for the fun of getting them right, until the inner product is automatic; only then does Module 5 build on it. Consequences for the build: enough problems (the worksheet has 22, the kids do "a few" at a time and come back), each step a small one from the last, numbers chosen so the answers come out clean (the worksheet's whole lengths), never a problem that needs a skill not yet taught, and the generator should make the same kind of friendly problems, not random messy ones.
  - Proposal (subagent's read, 2026-11-25; to discuss):
    0. **Part 0.4, a practice round on the main path** (Module 5's matrix grid needs fluency): about 8 fixed pairs, raw inner product only, as Check yourself $[0, 4, 0]$ to $[0, 4, 7]$ with typed answers printed next to `np.dot`; harder in order (2D, with negatives, 3D, 4D, 6D, 8D); about half of them 0, off the axes; one pair both ways round ($\langle \mathbf{a}, \mathbf{b} \rangle = \langle \mathbf{b}, \mathbf{a} \rangle$).
    1. **A generator for "a few more until familiar"** (a **Try it.**): two random vectors of 3 or 4 entries from `rng.integers(-5, 6, size=k)`, the kid's answer in a blank, printed next to `np.dot`; "run it until you get 5 right in a row". Plain lesson code, not vecdraw; no `input()` (it would hang builds).
    2. **Part 0.5, Beyond the coins: both routes, step by step**: the worksheet's 5-task template on 4 to 6 round-number pairs, a table to fill (lengths, unit vectors, raw, route A, route B), its self-checks as questions (is $\lVert \hat{\mathbf{a}} \rVert = 1$? do the routes agree?). Pairs such as $[3, 4]$ and $[8, 6]$; $[3, 0, 4]$ and $[12, -16, -15]$; $[7, 5, 5, 1]$ and $[1, 5, 5, 7]$; the square-root and prime-factorization pairs for a gold coin or the Deep End.
    3. **Teacher guide 00: a printable worksheet** with more pairs and their answers, checked in "Check the key".
    3a. **The angles behind the numbers** (user, 2026-11-25: "these hint at angles/cosine etc too"). Every normalized inner product the worksheet produces is the cosine of the angle between the pair, and its values are angle landmarks: $1$ is $0^\circ$ (same way), $0.5$ is $60^\circ$, $0$ is $90^\circ$ (a right angle, orthogonal), $-1$ is $180^\circ$ (opposite); the others land between ($0.96$ is about $16^\circ$, $8/9$ about $27^\circ$, $-0.192$ about $101^\circ$, computed 2026-11-25). Add a sixth step to the both-routes table: name the angle (acute, right, obtuse or straight, from the sign, AGENTS.md Words) and, for the landmark values, its size; then check with `angle_between(a, b)` (vecdraw) or the explorer. A short **Try it.** collects the landmarks: which cosines give $0^\circ$, $60^\circ$, $90^\circ$, $120^\circ$, $180^\circ$? Keep "cosine" as Part 0.5 defines it (the normalized inner product); trigonometry itself stays out (no arccos by hand).
    4. **The bridge to Module 5 ((174))**: the last Check yourself of the practice round fills a 2-by-2 grid with $\langle \mathbf{r}_i, \mathbf{c}_j \rangle$ (3 entries each), without the word matrix; Module 5's first exercise is the same grid, named.
  - Conventions: $\langle \mathbf{a}, \mathbf{b} \rangle$, $\lVert \mathbf{a} \rVert$, $\hat{\mathbf{a}}$, square brackets, no raised dot or times sign, products as $(3)(4)$; lists and ids from 0 (the worksheet counts from 1); Check yourself cells with `Check_Yourself = [...]`, blanks, labeled prints; answers in teacher guide 00 (`TEMPLATE_ANSWERS` / `EXERCISE_ANSWERS`).
  - Done when: Part 0.4 has the practice round and the generator, Part 0.5 the both-routes table, teacher guide 00 the answers and the worksheet, all checked by "Check the key"; `make check` passes.
  - Done 2026-11-25 (82f36cd, 17bdd1c, 826bf63): Part 0.4's "Practice round: inner products by hand", Check yourself $[0, 4, 0]$ to $[0, 4, 8]$ (35 inner products, 17 of them 0, one pair both ways round, $[1, 1, 1]$ against a family it is orthogonal to, the 2-by-2 table of $\langle \mathbf{r}_i, \mathbf{c}_j \rangle$ with an On paper third row), and an On paper generator (five friendly problems, then an answers cell). Part 0.5's "Beyond the coins: both routes, step by step" sits after the random cosines, so $[0, 5, 0]$ keeps its id: six steps (the sixth names the angle), a worked pair, six pairs that land on the landmarks, a Your turn checker, Check yourself $[0, 5, 1]$ and $[0, 5, 2]$, and an On paper and Try it that collect the landmarks. The square-root pairs became gold coin M 0.5.10 (74 coins). Teacher guide 00: why the practice comes before Module 5, the answers, the landmarks, a three-sheet paper worksheet; Check the key recomputes all of it.

- [x] (183) A course-wide principle to write down in `docs/COURSE_DESIGN.md` (user, 2026-11-25, from (182)): **patient, systematic practice before the next layer.** Before a lesson builds on a skill (the inner product under matrix multiplication), kids practice that skill until it is automatic, with a staircase of easy problems built only on arithmetic they already own (integers, then rationals, then radicals that cancel), numbers chosen so answers come out clean, and enough of them that a kid can do "a few more" for fun. A module that builds on a skill checks that the earlier module gave this practice. Ask the user before changing COURSE_DESIGN.md's wording.
  - Done 2026-11-25: the user: "Important skills, in our system, should be patiently established through explanations and exercises." COURSE_DESIGN.md has a section "Important skills are established patiently" and a checklist line.

##### Part 0.5: random arrows in many dimensions (a child of (160), placed beside (168))

- [x] (171) Later (user, 2026-11-24): a coding experiment in the orthogonality sub-part ((168)): draw many random pairs of vectors, compute the cosine of the angle between each pair (the normalized inner product, Part 0.5), and show a histogram for 2D, 3D, 10D, 100D and 1,000,000D. Ask the kids what it means that the cosines crowd closer and closer to 0 (random directions in many dimensions are almost always nearly orthogonal, close to a right angle). Teacher's note: the relevant theorems, with care:
  - Concentration of measure: for directions drawn uniformly on the unit sphere in $n$ dimensions, the cosine has mean 0 and variance $1/n$, so its typical size is about $1/\sqrt{n}$.
  - Its exact density is proportional to $(1 - t^2)^{(n-3)/2}$, and $\sqrt{n}$ times the cosine tends to a standard normal (the Poincaré–Borel lemma, a central-limit-style result).
  - Nearly orthogonal families: exponentially many vectors in $n$ dimensions can be pairwise nearly orthogonal (the Johnson–Lindenstrauss lemma and its relatives).
  - The ML link: cosine similarity of embeddings, the "curse of dimensionality".
  - Check each statement against a source before it goes in the guide.
  - Notes for the cell (prototype run 2026-11-24 on a 16-core laptop, numbers measured):
  - The user's chain (2026-11-24): make 1001 random vectors one at a time and compare each new one with the one before, so 1000 cosines need only 1001 vectors and two live at a time. The neighboring cosines are still independent (a random direction's cosine with $\mathbf{v}$ does not depend on $\mathbf{v}$), so the histogram is fair.
  - `rng.standard_normal(n, dtype=np.float32)` (the course's `rng = np.random.default_rng()`). Gaussian entries give truly uniform directions; float32 halves memory and time. One call also fills a whole shape (`rng.normal(size=(1000, 2, n))`; `np.random.rand(...)` is the older spelling), fine up to 100D, but the chain is simpler for kids and works for every $n$.
  - Measured with the chain and float32: 2D to 100D take no time; 1,000,000D takes 7.9 s for 1000 pairs, about 50 MB of memory. (Holding all pairs as float64 chunks of 100 took 30 s and 870 MB; all 1000 pairs at once would be 16 GB.) Spreads match $1/\sqrt{n}$: 0.71, 0.58, 0.32, 0.100, 0.0010. Colab's CPUs are slower: expect perhaps 15 to 30 s.
  - A bonus **Try it.**: one pair at 100,000,000D (float32, 0.8 GB) took 2.1 s; its cosine was 0.000124, about $1/\sqrt{n} = 0.0001$.
  - A progress bar (user, 2026-11-24): `from tqdm.auto import tqdm` and `for i in tqdm(range(pairs), desc=...)`; tested, about 126 pairs a second at 1,000,000D. tqdm is not in `requirements.txt` yet: add it to `python/pyproject.toml` and `requirements.txt` (AGENTS.md "New dependency"). Colab is believed to have it preinstalled (verify).
  - Teacher's note (user, 2026-11-24, joking about buying a TPU): no special hardware is needed. For a teacher who wants to try a GPU anyway, recommend **PyTorch** or **JAX** (the tools ML classes use; CuPy is the closest to NumPy but less common), with the effort, to be checked when written:
    - Colab: Runtime, then Change runtime type, GPU (or TPU, for JAX): about a minute. Both libraries are believed to come preinstalled there (verify).
    - PyTorch: `torch.randn(n, device="cuda")`, `torch.dot`, `torch.linalg.norm`, `.item()` to bring a number back; about 5 changed lines, 15 to 30 minutes for someone who knows NumPy.
    - JAX: `import jax.numpy as jnp`; random numbers need explicit keys (`jax.random.key`, `jax.random.split`), the one real surprise; `jax.jit` optional; 30 to 60 minutes. The only one of the two that runs on Colab's TPUs.
    - On your own computer: needs an NVIDIA GPU with working drivers (`pip install torch` brings its own CUDA); from minutes to an afternoon, depending on the drivers. Not worth it for this experiment.
  - Done 2026-11-24 (worktree agent-a8a0d3f3c6c838ca0; commits 82bdd18, fea55db, 06f985b, e2fae23, 4526f5e on jia): placed as "### Beyond the coins: random arrows in many dimensions" after Part 0.5's coins (it needs the cosine, Part 0.5's normalized inner product, which Part 0.4 does not have yet; move it into (168)'s sub-part when that is built). Names **cosine**; a Try it with one random vector; the chain cell (float32, tqdm.auto, the blank on the cosine line, "which picture will be the narrowest?"), drawn by the new `vecdraw.draw_histogram` (same 41 bars from -1 to 1, answers the blank); **Check yourself $[0, 5, 0]$**; the meaning (nearly orthogonal, about $1/\sqrt{n}$); the bonus 100,000,000D Try it. tqdm added to `python/pyproject.toml` and `requirements.txt`; builds set `TQDM_DISABLE=1` (no bars or "IProgress" warnings with local paths on the site). Teacher guide 00: the theorems with sources, the ML link, timings, answers, and the experiment in **JAX** (the user chose JAX over PyTorch), as a paste-into-Colab code block, never executed (builds need no JAX); tested on CPU with JAX 0.12.1 from a scratch directory: about 20 s. Check the key runs the kids' cell with its blank filled and 50 pairs. Not checked here: that Colab ships tqdm and JAX, and the GPU or TPU speed.
  - Same bins and axis for every histogram so the narrowing shows (the prototype's 1,000,000D bar is one thin spike at 0, which is the point).
  - Decided 2026-11-24 (user): use float32, and put the full solution in the teacher's notes (teacher guide 00, with the theorems and the GPU note; its "Check the key" cell can run it with fewer pairs at 1,000,000D to stay fast). The kid's cell is a skeleton with `___` for the cosine line; the solution, tested in the prototype:
    ```python
    import numpy as np
    import matplotlib.pyplot as plt
    from tqdm.auto import tqdm

    rng = np.random.default_rng()

    def random_cosines(n, pairs=1000):
        # A chain of pairs + 1 random vectors: each new one is compared with the one before.
        cosines = []
        before = rng.standard_normal(n, dtype=np.float32)
        for i in tqdm(range(pairs), desc=str(n) + " dimensions"):
            new = rng.standard_normal(n, dtype=np.float32)
            cos = np.dot(before, new) / (np.linalg.norm(before) * np.linalg.norm(new))
            cosines.append(float(cos))
            before = new
        return cosines

    dimensions = [2, 3, 10, 100, 1_000_000]
    fig, axes = plt.subplots(len(dimensions), 1, figsize=(6, 9), sharex=True)
    for i in range(len(dimensions)):
        n = dimensions[i]
        axes[i].hist(random_cosines(n), bins=np.linspace(-1, 1, 81))
        axes[i].set_ylabel(str(n) + "D")
    axes[-1].set_xlabel("cosine of the angle")
    plt.show()
    ```
  - Asked 2026-11-24 (user): "why don't we just use pytorch out of the box ... that way it can leverage TPU/GPU where available." Proposal: the kids' cell stays NumPy (the only library they know; no multi-GB dependency in the course's builds). Decided 2026-11-24 (user): the GPU or TPU version goes **in the teacher's notes only, for now**, as code a teacher can paste into Colab (not run by the guide's "Check the key", so the builds need no PyTorch or JAX). Note for that cell: PyTorch uses a GPU with `device = "cuda" if torch.cuda.is_available() else "cpu"`, but **not a TPU** without the extra `torch_xla` package; **JAX** uses a GPU or TPU automatically when Colab has one (random numbers need keys). Both unmeasured here. The note can show both, or PyTorch for GPUs and JAX for TPUs.
  - Prediction first: "Which picture will be the narrowest?"
  - Labeled prints if 3 or more.
  - Open questions from this work: (181) (histogram heights, where `draw_histogram` lives) and (180) (tqdm and JAX in Colab).

##### The Deep End

- [x] (76) Review 2026-11-20. The chaser problems (Deep 9 and Deep 10) need more illustrations.
  - [x] (77) Deep 9: a picture of several time steps of a chase, numbered, ending with the chaser touching the NPC's box. Probably a small drawing function in Deep 9's setup cell.
  - [x] (78) Deep 10: a picture for "the same moment": two paths that cross, once with both there at the same step (caught) and once at different steps (missed).

#### Modules 1 to 4: review points

- [x] (144) Review 2026-11-22: Module 1, Part 1.5 says "Tiny leftovers like `0.0000000001` are just the computer rounding", but the kid never sees one. Tested 2026-11-22: with $\mathbf{a} = [1, 2]$, $\mathbf{b} = [3, 1]$, `-0.2 * a + 0.4 * b` is really `[1.0000000000000002, 0.0]`, but NumPy prints only about 8 significant digits, so it shows `[1. 0.]`; `0.1 * a + 0.3 * b` is `[0.9999999999999999, 0.5]` and prints `[1.  0.5]`. Fix: show the leftover on purpose, with a short explanation of what printing does, e.g. `print(trip.tolist())` (plain Python shows every digit) or `np.set_printoptions(precision=17)`; pick amounts that do leave a leftover; then say why `np.isclose` is the right test (Module 0, Deep 5 has the same idea: tie them together).
- [x] (149) Review 2026-11-22: introduce **lambda notation** in Module 1 (early, before the linear combinations get wordy), and take the space and time to do it well, with a dozen or two exercises and examples. Clarified by the user 2026-11-22, the shape of the introduction:
  1. One or two sentences about lambda calculus, then: "$\lambda x.\, 2x$ means: give me a number $x$, and I give back $2x$", the same rule as the Python block right below it.
  2. "In Python we type it out like this": `lambda x, y: 5 * x + 6 * y + 1` (Python uses a colon; the user's note wrote `=`), with its math form $\lambda (x, y).\, 5x + 6y + 1$.
  3. The same function written with `def`, as a block, and execution examples that call both and show they agree:
     ```python
     lambda_func = lambda x, y: 5 * x + 6 * y + 1

     def def_func(x, y):
         return 5 * x + 6 * y + 1

     print("lambda_func(1, 2) is", lambda_func(1, 2))   # 18
     print("def_func(1, 2) is", def_func(1, 2))         # 18, the same
     print("lambda_func(0, 0) is", lambda_func(0, 0))   # 1
     print("def_func(0, 0) is", def_func(0, 0))         # 1
     ```
     (labeled prints, item (128); a prediction prompt before the cell; maybe `%guess_first lambda_func(1, 2)`).
  4. Then say plainly: "`lambda_func = lambda x: 2 * x` is just an easier, shorter way to write the `def` version" (user, 2026-11-22): the same function in one line. Naming lambdas is on purpose here (user, 2026-11-22): it helps kids understand lambda calculus, where a rule is a thing you can name and pass around. Ignore PEP 8's E731 ("do not assign a lambda"); that advice is for larger projects. If a style checker is ever added for notebooks, exempt this.
  5. An idea to try (user, 2026-11-22), as a sneaky aside: "Hey, look at that: `double = lambda x: 2 * x` looks a lot like `x = 1`, an ordinary variable assignment. The only difference is the right-hand side: not a number or a string, but a function, a rule the computer can run." That is the "functions are values" idea, the heart of lambda calculus, in kid words. Then a **Try it.**: `print(double)` (Python shows `<function <lambda> at ...>`), `twice = double` and `twice(5)`, and a list of rules, `[double, add_three]`, applied one after another. Say "the computer" (or "Python") rather than "the VM" for kids; the teacher guide can say Python's interpreter. Keep it if it reads as fun, drop it if it feels like too much.
  - Three ways to write the same rule, side by side, for a few examples ($\lambda x.\, 2x$; $\lambda x.\, x + 3$; $\lambda x.\, x^2$; $\lambda (c, d).\, c\mathbf{a} + d\mathbf{b}$): math, `f = lambda x: 2 * x`, and the `def` form (`def f(x):` / `return 2 * x`).
  - Then use it to cut words from the linear combinations: $\text{trip} = \lambda (c, d).\, c\mathbf{a} + d\mathbf{b}$, so "where do 2 minutes of mode $\mathbf{a}$ and 1 of mode $\mathbf{b}$ take you?" is just $\text{trip}(2, 1)$, in math and in code (`trip = lambda c, d: c * a + d * b`). Module 3's `trip(c, d, e)` "Your turn" and Module 4's `address` can point back to it.
  - A dozen or two exercises, easy to harder, mixed kinds ((111)'s labels): evaluate by hand ($f(3)$ for $f = \lambda x.\, 2x$); match each lambda to its `def`; write the lambda for "add 5", "double then add 1"; **Try it.** cells with `%guess_first f(4)` and `___` skeletons ((129)); a vector-valued one ($\lambda t.\, t[1, 2]$, then $g(3)$); two inputs ($\lambda (x, y).\, x + 2y$); composing two lambdas ($f(g(2))$); a **Silly time.** machine that eats a number and spits out its double, drawn as a box; the linear-combination `trip` with a few minute amounts, drawn with `draw_path`; finding $c$ and $d$ so that $\text{trip}(c, d)$ hits a charger.
  - Style: math in LaTeX ($\lambda x.\, 2x$ renders fine in KaTeX); "Predict, then run" before each code cell; labeled prints when a cell has 3 or more ((128)). In Python, a lambda body is one expression; say so where a kid would try to put a `print` or two lines inside.
  - AGENTS.md rule 4 forbids lambdas in `python/src/vecdraw/__init__.py` (the library kids read); that rule is about the library, not the lessons. Say so explicitly in rule 4 when this lands, so no one reads it as "no lambdas anywhere".
  - Where: decided 2026-11-22 (user: "ok"): a new part early in Module 1, after "Two drive modes" and before "Reach the charger". It shifts the part numbers after it (Parts count from 0): update cross-references such as "Part 1.5 of Module 1" in Module 4, and any CY ids of (145).
- [x] (155) Review 2026-11-22: Module 1, Parts 1.2 and 1.3. The trip picture showed a lone red "b part": the cell starts at `c = 0`, `d = 0`, so both legs had length 0 and their names landed on one spot. Now `draw_path` names no leg of length 0, both cells mark the start with a dot, and Part 1.2 says how to read the picture (the a part is $c\mathbf{a}$, the b part $d\mathbf{b}$; why the first picture is empty). And `np.array_equal` gets a two-line **Try it.** before its first use, with named vectors `p`, `q`, `r` (not `v1`, `v2`, `v3`: Module 0 teaches that $v_1$ is entry 1 of $\mathbf{v}$). Commits c304b05, e55f8c2, b7c30d0, 48ee12e.

#### Module 3

- [x] (170) Idea 2026-11-24 (user): tell Module 3 (dependence, the null space) as a story. **Space Robot** has a few drive modes (vectors, as now). The **Null Virus** corrupts the system; its mean plan is to keep the robot at the base, $\mathbf{0}$. It takes over one mode (later more than one): with modes $\mathbf{a}, \mathbf{b}, \mathbf{c}$, once it holds $\mathbf{c}$, only the virus can drive along $\mathbf{c}$ (any minutes, at any time), and Space Robot drives only along $\mathbf{a}$ and $\mathbf{b}$. The virus wins a play when $x\mathbf{a} + y\mathbf{b} + z\mathbf{c} = \mathbf{0}$ with the robot having moved. Ties to the user's point that a round trip needs three modes (two modes: the virus can only undo a parallel move, which is walking backwards). Brainstorm, to discuss before writing:
  - The virus can undo a robot trip exactly when the trip lands on $\mathbf{c}$'s line: one weight from one slot, check the other (no search).
  - With $\mathbf{c} = \mathbf{a} + \mathbf{b}$, the virus's winning plays are $t[1, 1, -1]$: one play, stretched (the null space is a line).
  - The robot can escape by avoiding $\mathbf{c}$'s line; which mode should the virus take? With $\mathbf{a}, 2\mathbf{a}, \mathbf{b}$, taking $\mathbf{b}$ never wins, yet $2\mathbf{a} - \mathbf{k} = \mathbf{0}$: the robot sends itself home, no virus needed.
  - In 3D with independent modes the virus never wins: "virus-proof" means independent (answers "Does a round trip always exist?"). On flat paper, three modes always give the virus a win.
  - Order does not matter (adding is commutative), so "at any time" is fair to say.
  - Later: the virus takes two modes; how many different winning plays (Deep End: nullity).
  - Names at the module's end: null space, trivial and nontrivial ((164)).
  - Decided 2026-11-24 (user), replacing the virus-first telling: **exploration robots** and a **supply robot**. Each explorer drives in its own single direction $\mathbf{e}$ (any minutes $k$, forward or back); the supply robot has its own modes and must reach every spot an explorer can. An explorer **depends on** the supply robot when $\mathbf{e} = x\mathbf{s}_1 + y\mathbf{s}_2$; then $k\mathbf{e} = (kx)\mathbf{s}_1 + (ky)\mathbf{s}_2$, "no matter how far e goes it can be reached" (solve once, then scale). An explorer the supply robot cannot follow is **independent**, literally. Solve, never search. The virus may come later, as what disables a supply mode (redundant: nothing lost).
  - First section, flat paper (2D), the supply robot's modes in this order: the zero vector (reaches only the base: every explorer is independent); one mode (explorers on its line depend, others do not; one slot gives $k$, the other checks); a second mode parallel to the first (nothing new: redundant, $2\mathbf{s} - \mathbf{p} = \mathbf{0}$, walking backwards); two non-parallel modes (every explorer depends: try to place an independent one, and you cannot). Module 2, Part 2.3 already drew what zero and one mode reach: build on it.
  - Second section, 3D: two supply modes reach a tilted sheet through the base; explorers in the sheet depend, explorers that pierce it (meeting it only at the base) are independent; solve two slots, check the third. A plotly picture you can turn (`plot_tool.module3`), edge-on for the PDF; numbers like $\mathbf{s}_1 = [1, 0, 1]$, $\mathbf{s}_2 = [0, 1, 1]$ (the sheet: third slot = sum of the first two), $[1, 2, 3]$ on it, $[1, 1, 0]$ off it.
  - Done 2026-11-24 (commits 3eb0af3, 0a9738b, e3d84f6 on jia; 999ac09, 9ec35a4, f20388f; the hash first written here was its worktree copy, never merged): Module 3's main path rewritten in six parts: 3.0 Explorers and the supply robot (an explorer's line $k\mathbf{e}$; depends / independent; one slot gives the minutes, the other checks); 3.1 only the zero vector (every explorer is independent of $[0, 0]$; a silly lazy explorer); 3.2 one supply mode (solve once, then scale); 3.3 a parallel second mode (the tool `supply(c, d)` with `check_tool`; $2\mathbf{s}_1 - \mathbf{s}_2 = \mathbf{0}$ is walking backwards; redundant); 3.4 two modes that are not parallel ($\mathbf{s}_2 = [0, 1]$: the first slot gives $c$, the second $d$, no slot left to say no; try to place an independent explorer; three modes on flat paper contain a redundant one); 3.5 leave the paper ($\mathbf{s}_1 = [1, 0, 1]$, $\mathbf{s}_2 = [0, 1, 1]$; `plot_tool.module3.part5.supply_sheet` (now `plot_tool.module3.part6.supply_range`), tilted and edge-on). "The names for this" gives linearly dependent and independent, redundant, the trivial and nontrivial combination (round trip), and why the list $[0, 0]$, $[1, 2]$ is dependent although $[1, 2]$ is independent of $[0, 0]$. Title now "Can the Supply Robot Follow?"; the file name stays (Colab links). The Deep End is unchanged but for a setup cell (a, b, m, k, is_home). Open for the user: the title; whether the supply tool should be used in more cells (in a build its skeleton gives wrong output, so cells whose output the site shows write $c\mathbf{s}_1 + d\mathbf{s}_2$ out); the virus, if wanted, as what disables a mode; (164)'s trivial / nontrivial and parallel are now named in Module 3.
  - Since then, 2026-11-24 (checked in the 2026-11-24 reorganizing pass): "supply_sheet" became `supply_range` and "the sheet" the **range, or span** (febf850, 217d061); a new Part 3.5, A third supply move (04a73bc), so Leave the paper is Part 3.6 with `plot_tool.module3.part6` (5f857ad); "mode" became **supply move** and **exploration move**, defined as robot moves in Part 3.0 (de833fd, 88b61c2, 112d405); the tool kit, renamed move kit in Part 3.5 (a410880, f46dc47, 5c43897). The questions "Open for the user" above moved to (179).

#### Module 5

- [x] (174) Module 5: matrices (user, 2026-11-24, ideas to scratch up before a reboot; "a really good thing to talk about is matrices in part 5"). In order:
  0. **What a matrix is.** "Matrices are a collection of row vectors written together" (AGENTS.md rule 2: a matrix is a stack of row vectors). "But they can also be seen as column vectors": the same table read down instead of across. Settles most of (161) rows vs columns: rows first, columns as the second reading. Name rows and columns, the shape ($m$ rows by $n$ columns), and an entry by row and column, counting from 1 in math and from 0 in Python (AGENTS.md, Counting).
  1. **Matrices as data.** A few examples: a table of characters' stats (Module 0's Knight and friends, one row each), feature vectors from the ML class (one row per example, one column per feature), the seven-segment digits (one row per digit). "Quickly searching down one column to count the number of instances with a feature on": a 0/1 matrix, and `np.sum(M[:, j])` counts the rows whose feature $j + 1$ is on (column $j + 1$ in math is Python's `[:, j]`).
  2. **A matrix whose rows are linearly independent.** Build one from a basis (Module 4), each basis vector a row: a basis matrix. Ties back to Module 3's move kit (the supply moves stacked as rows) and Module 4's basis.
  3. **Matrix-matrix multiplication, starting with an atypical example** (user: "very atypical ... but it fits our row-major representation"): a row vector, a 1-by-$k$ matrix, multiplied on the right by the basis matrix whose rows are the basis vectors. $[c, d]$ times the matrix with rows $\mathbf{s}_1$, $\mathbf{s}_2$ is $c\mathbf{s}_1 + d\mathbf{s}_2$: the linear combination of the rows, Module 1's trip and Module 4's address turned back into a spot. In NumPy, `np.array([c, d]) @ S` with `S = np.array([s1, s2])`; say why `@`, not `*` (element-wise, Part 0.0). Then stack several weight rows into a matrix: many trips at once, which is the general product, row by row.
  - How to teach it (user, 2026-11-24): these kids are fine with some manual labor to learn a new rule, so work small matrices by hand, then show them in code. Keep one convention throughout: row vectors. Illustrate amply, in several small steps, making everything visible:
    - one row matrix times the basis matrix: write both matrices out, multiply by hand (each entry of the row is the minutes of one row of the basis matrix), then `@`, then draw where it lands;
    - two row matrices times the basis matrix: each row of the answer is one trip; visualize the supply robot reaching those two explorers (Module 3's story), with each answer row next to the spot it reaches;
    - list the matrices at each step (print them, labeled), and plot the 3D case with a turnable plot_tool picture (the supply robot's range, the basis rows as arrows, the answer rows as the spots reached), with a still for the PDF.
  - Another route (user, 2026-11-24), since Module 0 taught the inner product: introduce **column vectors** (the second reading of item 0), and present matrix-matrix multiplication as **inner products of row vectors with column vectors**: the entry in row $i$, column $j$ of the product is $\langle$ row $i$ of the left matrix, column $j$ of the right matrix $\rangle$ (the two must have the same length). This is the usual textbook rule, built from something the kids already own. It and the row-combination view of item 3 give the same numbers; showing both, on the same small example, is a strong check (compute one entry each way). Decided 2026-11-24 (user: "let's do both"): teach both views. The user's one-line version: "$\langle \mathbf{r}_1, \mathbf{c}_1 \rangle$, $\langle \mathbf{r}_2, \mathbf{c}_2 \rangle$, ... fill a matrix, simple": name the rows of the left matrix $\mathbf{r}_1, \mathbf{r}_2, \dots$ and the columns of the right one $\mathbf{c}_1, \mathbf{c}_2, \dots$; the product is the grid of all their inner products, $\langle \mathbf{r}_i, \mathbf{c}_j \rangle$ in row $i$, column $j$. A fill-in-the-grid exercise (a Check yourself with blanks for each entry) is the first thing kids do. Order (user: "inner product version first"): the inner-product view first (columns introduced, each entry of the product is a row-with-column inner product, built on Module 0), then the row-combination view (the supply-robot story: a row vector times the basis matrix is a trip, two rows are two trips, with the pictures above), then one small example computed both ways to show they agree.
  - **The plan for the product, slowly and patiently** (user, 2026-11-25: "describing the procedure of row-vector inner product with column vectors ... water-marked text showing where the row and column vectors are ... the product matrix written as row/column-vector inner products ... take this slowly and patiently, followed by many exercises ... also some degenerate ones like the structured matrices, or row-column vectors, and column-row vector product"). Steps, each with its own exercises before the next:
    **The module: "Introduction to Matrix and Arithmetics"** (user, 2026-11-25: "I think this would conclude this section which we shall call 'Introduction to Matrix and Arithmetics.'"). It holds, in order: the typographic transition, the opening (the procedure, small examples, `A @ B` agreeing), sections A to F (one row, two rows, square, dimensional analysis, all sorts of matrices unnamed, the properties with many exercises), and ends there. The trips view (step 7 below) and the names of the special matrices go to the next module.
    **The typographic transition** (user, 2026-11-25: "when we transition from row-vector to matrix, make the typographic transition clearly... from now on, we shall write row vectors in a matrix"): at the start of the matrix part, show side by side the old way, $[3, 4]$ (square brackets and commas, like Python's `[3, 4]`), and the new way, $\begin{bmatrix} 3 & 4 \end{bmatrix}$ (a 1-by-2 matrix: no commas, the numbers in a grid), say plainly that they are the same row vector, and that **from now on the course writes row vectors as 1-row matrices**. A short exercise rewrites a few vectors from Modules 0 to 4 the new way. In code nothing changes (`np.array([3, 4])`; a 1-row matrix is `np.array([[3, 4]])`, worth one sentence on the extra brackets). When this lands, AGENTS.md's Fonts and Symbols rows ("A written-out vector or point", "Vectors and points are written with square brackets") get the rule: commas up to Module 4, the matrix form from Module 5 on.
    The opening (user, 2026-11-25: "first do the procedural description and a few small examples. Show them computers can produce the same results."): the procedure in plain words (take row $i$ of the left matrix and column $j$ of the right one, take their inner product, write it in row $i$, column $j$; do that for every row and column), then a few small examples worked by hand with the watermarks, and after each one the same product in Python, `A @ B`, giving the same numbers. Steps 0 to 2 below are that opening; the rest follows once it lands.
    **The sections, in order** (user, 2026-11-25), each followed by its exercises:
    - A. **One row times a matrix.** Exercises: several row vectors, each with a compatible matrix, of various sizes (1-by-2 times 2-by-2, 1-by-3 times 3-by-2, 1-by-2 times 2-by-4, ...).
    - B. **Two rows times a matrix.** A separate section works the product of a two-row matrix with a compatible matrix (each row of the answer is section A again). Exercises.
    - C. **Two square matrices, suddenly.** Multiply two square matrices; say that they are square, so every row meets a column of the same length and everything fits. A few exercises of square times square.
    - D. **Dimensional analysis.** "Obviously rows and columns have to be compatible": the left matrix's rows must be as long as the right matrix's columns, so $m$-by-$k$ times $k$-by-$n$ gives $m$-by-$n$; show how to work out the size of the result. Exercises: given two shapes, write the result's shape, or "incompatible" when they do not fit (a Check yourself whose answers are shapes like `[2, 3]` or the string `"incompatible"`, printed next to what NumPy says: the `.shape` of `A @ B`, or the error it raises, caught and shown as "incompatible").
    - E. **An extended exercise section with all sorts of matrices** (user, 2026-11-25), each shown and then practiced. **No names yet** (user: "we don't say Identity and Eigenvectors yet. Just show them such interesting structures exist."): the lesson never says identity, inverse, triangular, eigenvector or eigenvalue in E or F; it shows the structures and lets kids notice ("this matrix with 1s on its diagonal hands back whatever it multiplies", "these two matrices multiply to that one", "this matrix only stretches these vectors"). The names in this plan are for us; they arrive with the special matrices ((159)) and later layers ((184)).
      - single row times single column (a 1-by-1), and single column times single row (a full grid, a times table); ask for the dimensions first;
      - the identity, unnamed, times a small rectangular matrix (3-by-3 identity, quick to do by hand), so kids see the product is the same matrix;
      - upper and lower triangular matrices, and products of them that come out upper or lower triangular;
      - a matrix times its inverse giving the identity (small, rational: an inverse with thirds or halves);
      - **vectors a matrix does not turn** (the eigenvectors, unnamed): small and rational. With rows, $\mathbf{v}A = \lambda\mathbf{v}$ (in most books these are left eigenvectors, the books' $A\mathbf{x}$ uses columns: say so in the teacher guide). Careful with "not change": most such vectors keep their direction and get stretched; only an eigenvalue of 1 leaves a vector truly unchanged. Verified examples (2026-11-25, exact fractions): $A = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]$ leaves $[1, -1, 0]$, $[1, 0, -1]$, $[0, 1, -1]$ exactly unchanged and turns $[1, 1, 1]$ into $[4, 4, 4]$; $A = [[1, 2], [4, 3]]$ (1, 2, 3, 4 snaking) sends $[1, 1]$ to $[5, 5]$ and $[2, -1]$ to $[-2, 1]$. **Repeat it** (user, 2026-11-25: "ask them to repeat a few times to see nothing changes"): multiply the answer by the same matrix again, and again, a few times, by hand and then in a short Python loop. $[1, -1, 0]$ stays $[1, -1, 0]$ every time: nothing changes. As a contrast, $[1, 1, 1]$ goes $[4, 4, 4]$, $[16, 16, 16]$, $[64, 64, 64]$: it keeps its direction and only grows; and an ordinary vector, such as $[1, 0, 0]$, keeps turning and changing ($[2, 1, 1]$, $[6, 5, 5]$, ...). No names.
      - **To end the section: three-matrix products that look like an eigen-decomposition**, rational, with a result that looks obviously planned, hinting that the three factors were found from it. Verified: $P^{-1}DP$ with $P = [[1, 1], [2, -1]]$ (its rows are the two vectors above), $D = [[5, 0], [0, -1]]$, $P^{-1} = [[1/3, 1/3], [2/3, -1/3]]$ gives exactly $[[1, 2], [4, 3]]$, the numbers 1 to 4 in a snake. A search of every 3-by-3 arrangement of 1 to 9 found 660 with whole-number eigenvalues but none in an obvious order (rows, snake, spiral, columns); for 3-by-3, pick a patterned matrix such as the one above ($[[2, 1, 1], [1, 2, 1], [1, 1, 2]]$, eigenvalues 4, 1, 1) or search other patterns.
    - F. **The properties of the product, a more serious dive** (user, 2026-11-25), after E's exercises: **associative**, $(AB)C = A(BC)$; **distributive** over element-wise addition, $A(B + C) = AB + AC$ and $(A + B)C = AC + BC$; **scalars** move freely, $(cA)B = c(AB) = A(cB)$, so $cA\,dB = (cd)AB$; and, as a reminder from C and E, **not commutative**, $AB \ne BA$ in general, so a property may regroup and pull out numbers but never swap two matrices. Each property: shown on a small example by hand, checked with `@` in Python, then named (the words come after the doing, like COURSE_DESIGN.md's pattern; AGENTS.md's Words table gets rows; vocabulary audit item 13 already wants commutative, associative, distributive in Module 0).
      - **Many, many exercises where the properties make the answer simple** (user: "the child gets a simple answer when they apply these properties, like $\pi M (M_2 / \pi)$"): $\pi M \,(\tfrac{1}{\pi} M_2) = M M_2$; $3A\,(\tfrac{1}{3}B) = AB$; $A B + A C$ where $B + C$ is E's matrix with 1s on the diagonal, so the answer is $A$; $(AB)C$ where $BC$ is that same matrix (E's pair that multiplies to it), so the answer is $A$; $A(B - B)$, a matrix of 0s; $2A\,B - A\,(2B)$, a matrix of 0s; (unnamed in the lesson, as in E) long chains that collapse. Each solved the short way first, then checked the long way in Python (the property is the shortcut, COURSE_DESIGN.md: "a theorem should arrive as relief").
      - **Really simple exercises to wander through** (user, 2026-11-25: "really simple mined exercises like M - M typed out, the kid is exploring this space, each exercise give many and let them amble along"): simple-minded, easy-to-knock-out questions where the lesson **renders** each matrix as a grid of numbers in the text (LaTeX `\begin{bmatrix} 1 & 3 & 5 \\ 2 & 3 & 1 \end{bmatrix}`, square brackets like the course's vectors; KaTeX supports `bmatrix`), never a letter such as $M$ (user, 2026-11-25: "in the material render the matrix, not the letter M"); the code cell below types the same numbers as `np.array([[1, 3, 5], [2, 3, 1]])` (user's example: "type out $[[1, 3, 5], [2, 3, 1]] - [[1, 3, 5], [2, 3, 1]]$ and ask them what the result is. should be a matrix of zeros"). The same matrix appears twice in plain numbers, and kids see the answer at a glance: $[[1, 3, 5], [2, 3, 1]] - [[1, 3, 5], [2, 3, 1]]$ is all 0s; the same matrix plus itself is every entry doubled; three copies added next to 3 times it; 0 times it; $-1$ times it plus it; it times the matrix with 1s on its diagonal; half of 2 times it. Kids write the answer, then Python checks. Many of each kind, at a relaxed pace, no trick and no hurry: the point is to stroll around the space of matrices until adding, subtracting and scaling them feels as ordinary as it does for numbers. These come before the shortcut exercises below and use only element-wise arithmetic and scalars (Module 0) plus the product.
      - **"Matrix + scalar"**: in math, adding a number to a matrix is not defined; NumPy's `A + 2` adds 2 to every entry (broadcasting), which is a different thing from adding 2 on the diagonal only (adding 2 times E's 1s-on-the-diagonal matrix; the name $I$ waits). Teach both with a small example and say which the course means; scalar times matrix ($2A$, every entry doubled) is the one that behaves well with the product. Exercises that tell them apart.
    These replace the order of steps 0 to 5 below where they differ; steps 5 (structured products) and 7 (the trips view) come after D.
    0. **Read a matrix two ways.** The same numbers as rows $\mathbf{r}_1, \mathbf{r}_2, \dots$ and as columns $\mathbf{c}_1, \mathbf{c}_2, \dots$. A picture with **watermarks**: faint, large labels "r1", "r2" behind each row, "c1", "c2" behind each column, so kids see where each vector sits. Exercises: read off a row, a column (counting from 1; Python's `A[0]`, `A[:, 0]`).
    1. **Row times column, the smallest product.** A 1-by-$k$ row times a $k$-by-1 column is a 1-by-1 matrix: one inner product. Nothing new, written a new way.
    2. **The product as a grid of inner products.** The left matrix watermarked by rows, the right by columns, the product written as $\langle \mathbf{r}_i, \mathbf{c}_j \rangle$ in row $i$, column $j$ (a `bmatrix` of inner products in LaTeX, then the numbers). Then one entry at a time: a sequence of pictures that highlights row $i$, column $j$ and the entry they fill. Sizes grow slowly: 1-by-2 times 2-by-2, 2-by-2 times 2-by-1, 2-by-2 times 2-by-2, then 2-by-3 times 3-by-2.
    3. **When it fits.** The inner product needs equal lengths, so the left matrix's row length must equal the right matrix's column length: $m$-by-$k$ times $k$-by-$n$ is $m$-by-$n$. Kids try one that does not fit and see why.
    4. **Left and right.** $AB$ and $BA$: different shapes, or same shapes and different numbers; the order matters.
    5. **Degenerate and structured products, as exercises:** column times row (a $k$-by-1 times a 1-by-$n$ is a $k$-by-$n$ grid of plain products: a times table, every entry an inner product of length 1); row times column again; the identity (nothing changes, either side); the zero matrix; a diagonal matrix (on the left it scales rows, on the right columns); a permutation matrix (swaps rows on the left, columns on the right); a matrix of all ones (sums). These preview the special matrices ((159)) through exercises, before they get names.
    6. **Many exercises**, the patient staircase (COURSE_DESIGN.md): fixed sets as Check yourself grids with a blank per entry, printed next to Python's `A @ B`; a generator of friendly ones; a built-in check (one entry by hand both ways, as an inner product and from the trips).
    7. **Then the second view, the trips:** a row of weights times a matrix of supply moves is a trip, two rows are two trips, with Module 3's pictures and a turnable 3D one (as planned above).
  - The watermark picture: a flat 2D drawing, so it belongs in vecdraw (AGENTS.md, "Where to make common changes"; rule 4: plain code, a comment per idea), e.g. `draw_matrix(A, rows=True)` and `draw_product(A, B, entry=(i, j))`, matplotlib text with low alpha behind each row or column, a PNG for the PDF; tests in `python/tests/test_drawing.py`. A static LaTeX version (`\underbrace` labels) for the PDF text if needed.
  - To decide first: how matrices are written (AGENTS.md Fonts has no row yet: a bold capital such as $\mathbf{S}$, or a plain capital $S$?), and how the product is written with no raised dot and no times sign (AGENTS.md Symbols): side by side, $\mathbf{x}S$. Most books put vectors in columns and write $S\mathbf{x}$; say once that this course reads rows, so the vector stands on the left.
  - Related: (159) the special matrix words (identity, zero, square, diagonal, transpose: rows become columns, which is item 0's second reading), (161), (162), vocabulary audit items 19 (row and column vectors) and 21 (matrix).
  - Status 2026-11-24 (checked against the repository): scratch only (added on jia at 15:35, c2ac5e7); `notebooks/` has Modules 0 to 4, no Module 5. Decisions before writing: the matrix's font (a bold capital $\mathbf{S}$ or a plain capital $S$; AGENTS.md Fonts has no row yet) and how the product is written with no raised dot or times sign (side by side, $\mathbf{x}S$, the row vector on the left). Item 0 settles most of (161) if the user agrees (rows first, columns as the second reading). What: `notebooks/05_<name>.ipynb` and `05_teacher_guide.ipynb` (maintainer's manual §5, `make sync-setup`), Parts 5.0 to 5.3 as items 0 to 3, active bits ((110)), Check yourself ids ((145)), both views of the product (inner products of rows with columns first, then rows of weights times the basis matrix as trips, one example both ways), a turnable `plot_tool.module5` picture of the 3D case with a still, Words rows for matrix, row, column, column vector, shape, entry, basis matrix; then (159)'s special matrices. Done when: the module and its guide exist and `make check` passes.
  - Done 2026-11-25 (in the Log: "(174): Module 5 written"): `notebooks/05_matrix_arithmetic.ipynb` and `05_teacher_guide.ipynb`; the trips view and the special-matrix names went to the next module ((184), (159)).

- [x] (186) Review of Module 5 (user, 2026-11-26), to plan together before any change ("Let's scratch/brainstorm/plan all these comments together first before any changes are made"):
  0. **Part 5.0, watermarks.** "Almost what I want." Spell out "row 1", "column 1" instead of "r1", "c1". If the faint text is too long, draw a thin box around the row or column being shown, with "row 1" written to the left of the matrix and "column 1" above it, slanted. (vecdraw `draw_matrix`.)
  1. **Part 5.0, a "Remember..." box** with a loud background (user: hot pink background, bright olive text): in LaTeX the upper left entry is $m_{1,1}$, in Python `m[0, 0]`. Notes: olive #808000 on hot pink #FF69B4 has a contrast ratio of 1.58 (WCAG wants 4.5 for text; AGENTS.md, Color: don't make accessibility worse); dark olive #3B3B00 on hot pink is 4.38. Rendering: a styled `<div>` shows in Jupyter (check Colab, which may strip `style`); for the site and the PDF, `stage_site.py` could turn the box into a Quarto callout, as it turns hover hints into footnotes. A new AGENTS.md Style entry for "Remember..." boxes.
  2. **Part 5.1:** keep r1, r2, c1, c2 there (they are needed inside the inner-product brackets), but subscript them: $\mathbf{r}_1$, $\mathbf{c}_1$ (in the pictures too, with matplotlib's mathtext).
  3. **Part 5.1, a "Remember..." box** (even though it is new): $M_{,1}$ selects the first column of $M$ and $M_{1,}$ the first row (the user's notation; most books write $M_{:,1}$ or $M_{*,1}$; decide), typed in NumPy as `M[:, 0]` and `M[0, :]`, in a **Try it.** In the same box: pull out $\mathbf{r}_1$, $\mathbf{r}_2$, $\mathbf{c}_1$, $\mathbf{c}_2$ with the new notation, build the product from their inner products, and show it equals `np.matmul(A, B)`; a comment says we skip the `@` operator for now, for clarity. (Decide: `np.matmul` only in this demo, or first in the whole module with `@` later.)
  4. **"The yellow highlighted example is very good, very clear: exactly the level of clarity I want."** (The `draw_product` picture lighting up a row, a column and their box.) Keep it; use it as the model for the rest.
  5. **Part 5.5, shapes.** The best illustration: write the two matrices with their shapes, "$n$ by $k$" and "$k$ by $m$", above them, and the shape arithmetic above giving the result's "$n$ by $m$". (A picture or a LaTeX layout with `\overset`/`\underbrace`; the course writes no times sign, so "by", not "X".)
  6. **Part 5.6, triangular examples:** in a matrix with 0s below (or above) the diagonal, every other entry should be non-zero; today some have a 0 in the corner (e.g. $[[1, 2, 0], [0, 1, 3], [0, 0, 2]]$, and $[5, 6, 5]$'s, $[5, 7, 3]$'s). Make the whole upper (lower) part non-zero.
  7. **What "turn" means in Part 5** (the user asked for an explanation): Part 5.7's heading "Rows that a matrix does not turn" means: a row $\mathbf{v}$ whose product $\mathbf{v}M$ stays on the line of $\mathbf{v}$ through the base, so it points the same way (or exactly the opposite way); it may get longer. $[1, -1, 0]$ comes back exactly the same ($\mathbf{v}M = \mathbf{v}$); $[1, 1, 1]$ becomes $[4, 4, 4]$ (same direction, 4 times longer: it changed, but did not turn); with the snake matrix $[2, -1]$ becomes $[-2, 1]$ (flipped, still on its line). The user: "does 'does not turn' mean 'does not change'? let's say 'does not change' if that's more clear." It is clearer only for the first kind. Proposal: split the heading's idea in two plain phrases, "rows that come back unchanged" for $\mathbf{v}M = \mathbf{v}$, and "rows that only stretch" (or flip) for the others, and drop "turn".
  8. **Part 5.9, official names, not shy:** "this is the section that formally teaches this, let's not be shy to demand that the reader learn these big words and phrases": say "matrix multiplication distributes over matrix addition", "matrix multiplication is associative", "matrix multiplication is not commutative", "scalar multiplication distributes over matrix addition", in the descriptions. (The user wrote "distributes into"; the usual phrase is "distributes over": decide.)
  9. **End of Part 5.9, a summary table:** each rule spelled out in words, with its demonstration in symbols, e.g. | scalar multiplication distributes over matrix addition | $c(M + N) = cM + cN$ |; and the others (associative, distributive on both sides, scalars move freely, not commutative with an example).
  10. **A Part 5.10 on independence of row vectors?** The user asks if there is room, or save it for later. Proposal: save it: the module already has 73 exercises, and independence of rows belongs with the spaces of a matrix (row space, rank, null space: (184) item 3), where Module 3's supply robot comes back. At most, a one-line foreshadow by showing (a matrix whose third row is the sum of the first two), without naming.
  - **Decided 2026-11-26 (user):**
    - (1), (3) the "Remember..." boxes: dark olive #3B3B00 text on hot pink #FF69B4 (contrast 4.38).
    - (7) "turn" means "stays on the line": say "rows that stay on their line" (and "rows that come back unchanged" for $\mathbf{v}M = \mathbf{v}$).
    - (8) official names: now an AGENTS.md rule, "Official names, then plain use"; the phrase is "distributes **over** matrix addition" ("distributes into" is for parentheses).
    - (10) no Part 5.10; instead several **silent exercises** with rows that depend on each other (a row that is the sum or a multiple of others), unnamed. "Silent exercises" is now an AGENTS.md rule and a COURSE_DESIGN.md bullet; the teacher guide marks each one and says what it foreshadows (also Part 5.7's three-matrix product).
    - (3) introduce $M_{i,}$ and $M_{,j}$ for row $i$ and column $j$ of $M$; NumPy's `M[i - 1, :]` and `M[:, j - 1]` reinforce it ("look, this is useful, they even programmed it"); a highlighted-matrix picture for it, even if redundant. Watermarks still spell out "row i", "column j". Then decided (user, 2026-11-26): the notation is the **centered dot in LaTeX**, $M_{i\cdot}$ and $M_{\cdot j}$, and the **colon in code**, `M[i - 1, :]`, `M[:, j - 1]` ("ultra clear"; Golub and Van Loan's colon is a computer book's keyboard habit); don't show MATLAB's `A(:, j)`. AGENTS.md Symbols has the rule; when building, teach `check-latex` to accept exactly `_{i\cdot}` / `_{\cdot j}` (with a test) and keep failing on any other `\cdot`. Decided 2026-11-26 (user: "No, let's just use $A_{i\cdot}$"): no short names $\mathbf{r}_i$, $\mathbf{c}_j$; the math writes $A_{i\cdot}$ and $B_{\cdot j}$ throughout, and the product rule is $\langle A_{i\cdot}, B_{\cdot j} \rangle$ (sent to S5).
  - **More, 2026-11-27 (user):**
    - `np.matmul` then `@`: "Let's introduce np.matmul but then also teach the '@' symbol, and use @ symbol. it is easier to read." So item 3's demo builds the product from inner products, shows it equals `np.matmul(A, B)`, then says `A @ B` is the same thing written shorter, and the module uses `@` from then on (replaces "skip @ for now").
    - Two examples the user made up and tried with a kid, to add as exercises (silent ones: compute, notice, never name): $\begin{bmatrix} 1 & -2 \\ -1 & 2 \end{bmatrix}$ times a compatible matrix: the second row is the negative of the first, so the second row of the product is the negative of the first ("he was quite pleased of the time savings"); and a **selection matrix** with rows like $\begin{bmatrix} 1 & 0 & 0 & 0 & 1 & 0 \end{bmatrix}$: a big inner product becomes picking out a few entries and adding them ("second, third entry calculation got really fast"). Both fit Part 5.6 or 5.7's gallery, or the silent dependent-row exercises of item 10.
  - [x] Done 2026-11-27: **The centered dot, shown big** (user, 2026-11-27): where Part 5.1 introduces $M_{i\cdot}$ and $M_{\cdot j}$, also show the two expressions large: two pictures of significant size, or the LaTeX at about 3 times the font size in a centered block ($\Huge$ or `\scaleto`-free: KaTeX supports `\Huge`; check it renders on the site and in the PDF), so kids see that the dot sits in the vertical middle of the line, not on the baseline like a period.
  - Also: the full `make check` passed on jia after Module 5 was merged (2026-11-25, 7 min).
  - Done 2026-11-27 (checked against the repository): every point carried out by S5 and after: (0) "row 1", "column 1" (250c30a); (1) the "Remember..." box for $m_{1,1}$ and `M[0, 0]` (0e6cf1c), pink on the site (3beb0f7); (2) superseded by $A_{i\cdot}$, $B_{\cdot j}$, no short names; (3) $A_{i\cdot}$, $B_{\cdot j}$ with `check-latex` taught exactly that `\cdot` (b05c066), `np.matmul`, then `@` (258fb20), shown big (6751a5b, 3beb0f7); (5) shapes above the matrices (fabbe61); (6) no other 0s in the triangular examples (5b02b47); (7) "rows that stay on their line" (17ab981); (8) official sentences in Part 5.9 (4cd21b6); (9) the summary table (c27ca19); (10) silent exercises with dependent rows, the guide marking each (8834de7), with the user's two examples as Check yourself $[5, 6, 7]$ (a row the negative of the other) and $[5, 6, 8]$ (a selection matrix); AGENTS.md (56d7146).

### Words

- [x] (157) Review 2026-11-22: "scalar" appeared nowhere; the user looked for where scalar-vector multiplication is taught (Module 0, Part 0.2: "5x means 5 copies", "c copies", the **Scaling** paragraph, "Typed out"). Done: Part 0.2 names a **scalar** (one number, a vector is a list) and **scalar multiplication**, says a scalar does the scaling but is not the same word ("scalar" from Latin *scala*, a ladder; Hamilton, 1846), and Module 1 builds linear combinations from it. Also **unit vector** (normalizing; replaces "length-1 vector" and "hat version" everywhere in Module 0 and teacher guide 00) and the **zero vector** $\mathbf{0}$ (Part 0.2, used in Modules 0 to 4), user 2026-11-22: "definitely define and use unit vectors and zero vector". AGENTS.md Words table. A vocabulary audit of every kid word that stands in for a linear algebra term is running (read-only), to decide which terms come next ("It is a linear algebra teaching tool, right? we're trying to teach linear algebra.").

- [x] (164) High priority: **origin** (M0, for "home"); **coordinates** with respect to a basis (M4's "address") and the **standard basis** $\mathbf{e}_1, \mathbf{e}_2$ (and fix M4's "(1,0)" labels); **trivial / nontrivial** linear combination (M3's "staying parked", "round trip"); **scalar multiple** and **parallel** (M0 Part 0.2, reused M2, M3); **system of linear equations** and **unknowns** (M1 Deep 0, M4); **matrix** (M4, after (161)); say **vector** in the "names for this" cells of M1 to M4.
  - Status 2026-11-24 (checked against the repository): term by term:
    - **origin**: not yet. Module 0 says "home" 51 times; "origin" appears only for Roblox's raycast (`f036ce85`). Name it in Module 0 `two-readings` ("Home is called the **origin**: where the axes cross"), then "home (the origin)" once per module; Module 3 calls the robots' home the **base** (Words row).
    - **coordinates** with respect to a basis, **standard basis**: not yet; with (173) in Module 4 (`fc6746b4`, `1fada9cf`). The labels "(1,0)", "(0,1)", "(1,1)", "(1,-1)" in `93afd649`'s prints still break the square-bracket rule.
    - **trivial / nontrivial combination**: done in Module 3's "The names for this" (`9f08a116`, commit 0a9738b), with a Words row.
    - **parallel**: done in Module 3, Part 3.3 (`parallel-redundant`, Words row). **scalar multiple**: nowhere yet; Module 0 Part 0.2 (near `scale-picture-intro`) and Module 2 Part 2.2's "What is special about $\mathbf{k}$?" (`47cd2274`) are the places; then Part 3.3 can say "one is a scalar multiple of the other".
    - **system of linear equations**, **unknowns**, **solution**: done in Module 1, Part 1.2 (`system-intro`, commit 9f2b2f8), reused in Part 1.5 and Module 3, Part 3.4 (`two-supply-solve`). Module 4 Part 4.1 (`af8366a0`) does not reuse it yet.
    - **matrix**: waits for (161).
    - **vector** in "The name(s) for this": done in Module 3 (`9f08a116`); not yet in Module 1 (`533b8ccd`: "your moves"), Module 2 (`fd5ecbb4`: "your moves") and Module 4 (`f461c843`: "A kit of moves").
  - Done when: every term above is bold where it first appears, has a Words row, and is used after that; the "(1,0)" labels are $[1, 0]$-style; `make check` passes.
  - Done 2026-11-27 (checked against the repository; the S0 to S4 sweep): **origin** in Part 0.1 (645f405); **scalar multiple** in Part 0.2 (51b91f9), reused in Module 2 (aab0490); **coordinates** and the **standard basis** in Module 4, Part 4.0 (d96150c), the "(1,0)" labels written $[1, 0]$ (db0d228); **system of linear equations** reused in Module 4, Part 4.2 (2b1cf42); "vector" in "The names for this" of Modules 1, 2 and 4 (33a027f, 8da510d, 58efcfe); **matrix** named in Module 5 ((174)) rather than Module 4. Words rows: c570aa9, d146704, 39c0644, 57ef335.
- [x] (166) Identity hooks now: $\mathbf{0}$ as the identity for addition; $1\mathbf{v} = \mathbf{v}$ in the dance move; $\lambda x.\, x$ as the **identity rule** in Part 1.1. The identity matrix with (159).
  - Status 2026-11-24 (checked against the repository): not yet. Part 0.2 (`typed-out-more`) says $\mathbf{a} + \mathbf{0} = \mathbf{a}$ ("adding the zero vector changes nothing") without the word; the dance move's "times 1" has no $1\mathbf{v} = \mathbf{v}$; Part 1.1 has no $\lambda x.\, x$. What: one sentence each, "the zero vector is the **identity** for adding", $1\mathbf{v} = \mathbf{v}$ at the dance move, and $\lambda x.\, x$ as "the identity rule" with a **Check yourself $[1, 1, n]$.** cell (numbered after $[1, 1, 4]$); a Words row for identity. Done when: the three hooks are in and `make check` passes.
  - Done 2026-11-27 (checked against the repository): Part 0.2 (`typed-out-more`) calls the zero vector the **identity** for adding, the **additive identity**; the dance move (`b64088aa`) says $1\mathbf{v} = \mathbf{v}$; Module 1, Part 1.1 has the **identity rule** $\lambda x.\, x$ (`lambda-identity`, e9371c3) with Check yourself $[1, 1, 5]$; a Words row (d146704).
- [x] (176) Found 2026-11-24: Modules 2 and 4 (and a few cells of Module 1) do not use the words of the 2026-11-24 passes yet. Commits de833fd and 88b61c2 made Modules 1 to 3 say **known move**, **supply move**, **exploration move** and "never a bare move for a robot's vector" (AGENTS.md Words row "robot move"), and Module 3 say **base**, **tool kit**, **move kit** and **range, or span**. Module 4 was not part of either pass.
  - Module 4: "kit of moves" and "list of moves" (title `5dd7f3bd`, `68398911`), "the moves" (`af8366a0`, `f461c843`), "the broken kit" (`e735cf3d`), "home" (Deep 3, `2b7e371d`). Follow the Words table: the rover's **known moves** $\mathbf{a}, \mathbf{b}, \mathbf{k}, \mathbf{m}$ (or the supply robot's supply moves, per (173)'s decision), its **move kit** (the title may keep "A Kit of Moves", the user's plan in (173)); code names such as `moves` and `kit` may stay.
  - Module 2: "your moves" in "The name for this" (`fd5ecbb4`), "two moves" in its Check yourself (`f793a1e3`) and "a flat sheet" in Deep 2 (`097acf4c`). Module 1: "your moves" in "The name for this" (`533b8ccd`).
  - "Flat sheet": Module 3 now says "a sheet of range" and then "the range"; Module 2 Deep 2 and Module 4 Deep 3 ("That is a flat sheet through home") still say flat sheet. Decision: keep, or say **plane** (audit row 22), or Module 3's words where a robot reaches it.
  - Done when: no bare "move" or "moves" for a robot's vector is left in the prose of Modules 1, 2 and 4 (read, do not search and replace: the verb stays), the flat-sheet decision is carried out, `make check` passes.
  - Done 2026-11-27 (checked against the repository): no bare "move" for a robot's vector is left in Modules 1, 2 and 4 (S1, S2, S4: 33a027f, f11d4ad, 8da510d, 9bcaf90, 58efcfe); Module 4 says move kit and known moves; the flat-sheet decision ("flat sheet, or a plane", then "plane") is carried out in Modules 2 to 4 (5d07c80, 608ef4d, d448815). Module 4's "home" stays with decision 4 (rover or supply robot).

#### Inner product and dot product

- [x] (47) Rescoped 2026-11-20: the course says **inner product** only, written $\langle \mathbf{u}, \mathbf{v} \rangle$. ("dot product" appears once, in the blurb of (54); `np.dot` stays in code.) Replaces the 2026-11-19 rule of one name per chapter.
  - [x] (54) Module 0, Part 0.4: a short blurb. "Dot product" is another name people use for the inner product on ordinary grid coordinates (a slight simplification). Other books write it with a centered dot, $\mathbf{u} \cdot \mathbf{v}$ (rendered, bold vectors); we write $\langle \mathbf{u}, \mathbf{v} \rangle$ so it is never confused with multiplication. Likewise the times sign of "$3 \times 4$" gets a new job later, the cross product, so be ready for a few new symbols and meanings. Fold in Part 0.4's current sentence and the cheat sheet's.
  - [x] (55) `check-latex` fails on `\cdot` and `\times` everywhere. Decided 2026-11-20: permit them only in the blurb of (54), and use the conventional commands everywhere else ($\langle \mathbf{u}, \mathbf{v} \rangle$ for the inner product). Mechanism: an explicit marker on that one markdown cell (for example a first line `<!-- check-latex: product signs shown on purpose -->`) that `check-latex` honors for that cell only; tests that the marker works and that the signs still fail in every other cell; AGENTS.md's Symbols section names the exception. (The `physics` package's `\vdot`, `\cross`, `\ip` were considered: KaTeX, which the site and the check use, has none of them; tested 2026-11-20.)
  - [x] (56) AGENTS.md: put the Words row back to "inner product only", noting the one blurb; fix the 2026-11-19 wording in Style.
  - [x] (57) Notebooks 1 and 4 say "dot product" (Notebook 1's warm-up and Deep 5, Notebook 4's Deep 1 "The dot-product shortcut"): change to inner product, written $\langle \cdot, \cdot \rangle$ in LaTeX. Do it in the same pass as (50).
  - [x] (58) Teacher guide 00, Conventions ("Many books call it the dot product ..."): match (54).

### Pictures (children of (151))

- [x] (152) The pictures live in a separate package, **not vecdraw** (user, 2026-11-22: vecdraw is the small library kids read, rule 4), named by where each picture is used, like `plot_tool.module1.part5` (the user's suggestion; the name is open). It ships in the same wheel as vecdraw (`python/pyproject.toml`'s `packages`), so the setup cell's one install brings it to Colab. Each picture gives back one object with an interactive `text/html` (plotly) and a still `image/png` (matplotlib), the pattern `vecdraw.explore.explore_angles` already uses, so Jupyter, Colab and the site show the turnable one and the PDF the still. Add plotly to `python/pyproject.toml` and `requirements.txt` (a test keeps them equal), note it in `LICENSE.md`'s third-party list if any of its code is copied in (as a dependency it is not), tests, AGENTS.md (map, "Where to make common changes"), a site test that the plotly picture renders, and the PDF using the still.
  - Done 2026-11-22 (commit 485746f on jia; 0bd03a4; the hash first written here was its worktree copy, never merged): `python/src/plot_tool/` in vecdraw's wheel (version 0.5.0), `plotly>=5.15` (Colab's 5.24.1 suffices; tests pass with 5.24.1 and 7.1.0). plotly.js goes inline into the first picture of a session (offline: JupyterLab, the site), later pictures reuse it; Colab fetches it from cdn.plot.ly with a sha256 integrity check. Checked: a git+file install (the Colab path) brings plot_tool; the site renders and turns the pictures (site test); the PDFs show the matplotlib stills. Not checked: a real Colab session. Open for the user: the name `plot_tool`; the full MIT text of plotly.js is not shipped next to the site pages (its header names the license).
- [x] (153) First user: Module 1, Part 1.5, rewritten (designed with the user 2026-11-22). The grid-search "robot" (two loops, 121 pairs) "isn't a smart thing to do; I wouldn't ask a child to do it this way", and it does not show what a loop inside a loop does.
  - **The leftover trick first, the smart way:** one loop over `d` prints the leftover `charger - d * b`; the kid spots the leftover that is a whole number of minutes of mode $\mathbf{a} = [1, 2]$ (its second number is twice the first). For $[7, 4]$: $d = 2$ leaves $[1, 2]$, one minute of $\mathbf{a}$. The computer subtracts, the kid thinks.
  - **The robot stays, honestly, as the dumb but tireless way**, to show what a loop inside a loop is: check every pair. Its picture, at the moment it checks a chosen pair ($c = 1$, $d = 2$): **top**, the map: where each checked trip $c\mathbf{a} + d\mathbf{b}$ landed, and the goal; **bottom**, its memory as 3D plots over the floor of pairs $(c, d)$, one for the east number and one for the north number (a point has two numbers, a height only one), each post colored and shaped: ▼ purple too low, ▲ yellow too high, ● green hit, with a clear sheet at the goal's height and a □ "?" on the pair being checked. No blue or orange (Color rules). The user approved the still prototype ("that png looks good") and wants to turn it with the mouse, hence (151).
  - What it teaches for free: a half hit (c = -2, d = 3 lands at $[7, -1]$: green for east, too low for north); a real hit needs green in both. **On paper.** "What goes in the ?" Later, all 36 checked: the post tops make a tilted flat sheet.
  - Then the robot's loop prints each check (numbered from 0, so it matches the picture), `c`, `d`, where the trip ends, and yes or no. Close: the robot needed 23 checks, the leftover trick 5.
  - Earlier prototypes, kept as options: a flat table of pairs filled row by row (order numbers from 0, "next c" arrows, markers (a) to (d) for "what we know at the start", "after c = -2 and -1", ..., "now checking c = 1, d = 2: what did we decide?"), with or without a 2D map beside it; two parallel planes in 3D (pairs below, landings above, joined by lines).
  - **Your turn:** the leftover trick for $[5, 0]$, then $[-2, 6]$, then a spot of your own; the robot's picture for your charger.
  - Part 1.6 starts from "your copy of the robot"; point it at the leftover trick instead (for $[1, 0]$ no leftover is a whole number of minutes of $\mathbf{a}$; $d = 0.4$, $c = -0.2$ as now). Keep the name "robot": Module 1's Deep End (charger $[107, 64]$) and Module 3 ("let the robot search") use it.
  - Prototype scripts (scratchpad, may be gone): `pairs_one.py`, `pairs_3d.py`, `planes.py`, `memory3d.py`.
  - Done 2026-11-22 (commits f81ece3, aa7aeaf on jia; cf90553, db082cf; the hash first written here was its worktree copy, never merged): as designed, plus the words of Part 1.2 (the leftover trick solves the system $c + 3d = 7$, $2c + d = 4$; the robot solves it by checking every pair) and two Check yourself cells, $[1, 5, 0]$ and $[1, 5, 1]$ ("What goes in the ?").
- [x] (156) Decided 2026-11-22 (user): **use plotly's convention, z is up**, in the course's own 3D, and say briefly that Roblox is different, with two pictures of 3D vectors, Roblox style and ours. Roblox problems keep Roblox Studio's numbers ($y$ up; Part 0.6, `LookVector`, the Studio notes must agree with Studio). Where: Module 0, where 3D first comes up (Part 0.1's "The Roblox world (3D)"; Part 0.0's table row says "$y$ is up" for Roblox, which stays true). The pictures (prototype `updown.py` in the scratchpad, approved shape): the same list $[3, 2, 4]$ drawn in both worlds, two different arrows: 4 up in ours ($z$ up), 2 up in Roblox ($y$ up, $z$ toward you); a floor of graph paper, the arrow's shadow on the floor and a dashed line straight down, so depth reads; view from azimuth -125. The point for kids: the same numbers make a different arrow; always check which slot is up (Part 0.0's "numbers mean nothing without the agreement about the slots"). Turnable (plotly) with a matplotlib still for the PDF, from the (152) package. AGENTS.md rule 2 and Style updated 2026-11-22. Check Modules 2 to 4's 3D (Module 2's matplotlib 3D cell, Module 3's 3D moves, Module 4's sheet) follow $z$ up.
  - Done 2026-11-22 (commit 8173da8 on jia; 34770e2; the hash first written here was its worktree copy, never merged): "**Which slot is up?**" in Part 0.1, after "One list of numbers, two ways to read it" (not in cell `2f26f9c0`, whose flow goes on to $\mathbf{Q} - \mathbf{P}$), with `plot_tool.module0.part1.which_way_is_up` and a **Stand up.** Checked Modules 2 to 4, nothing changed: Module 2 Deep 2 says east, north and **up** for $[x, y, z]$ and labels matplotlib's z axis "up" (z up, consistent); Module 3's 3D moves ($\mathbf{r}, \mathbf{s}, \mathbf{t}$ in Deep 0) have no picture and no up; Module 4 Deep 3's sheet $x + y + z = 0$ is symmetric in the three slots, no picture.

### Active learning

#### Something to do every few paragraphs (children of (110))

- [x] (128) Review 2026-11-22: prints in Module 0. A code cell has 1 or 2 prints; with 3 or more, every print carries a label that says what it shows, like `print("3 * 5 is", 3 * 5)`, so a kid can match each output line to its question. Write the rule in AGENTS.md (Style, near "Predict, then run"), and add it to the check of (112) (count `print(` lines per code cell; with 3 or more, each must start with a string). Measured 2026-11-22, Module 0 cells with 3 or more unlabeled prints (12): the calculator cell `081ff076` (4), "Your first vectors" `8c696360` (4), Part 0.1's first move `2acac0f7` (3), Part 0.2's arithmetic `9f164b71` (5), velocity `3310646f` (3), speed and heading `9a2145cc` (3), the length Your turn `11e82372` (3), the $L_p$ functions `73d9c1fb` (3), "What about the size?" `924f6040` (4), closing speed `eba32720` (3), Deep 1 `0daf1e44` (3), Deep 5 `812b9324` (3). Either split such a cell into smaller cells (often better: one prediction each, and room for a **Try it.** of (111)) or label the prints. Do it in the same pass over each part as (113) to (119). Decide whether Modules 1 and later follow the same rule.
- [x] (129) Review 2026-11-22: exercise skeletons keep the print's label and leave a blank for the kid's part. Decided 2026-11-22: the blank is `___` (three underscores), not `???`.
  - `???` was considered first, but `?` is not Python (IPython uses it only at the end of a line, for help: `np.dot?`), so `print("3 * 5 is", ???)` is a SyntaxError.
  - `___` is a real name. The setup defines it as a small object that prints as "(This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)", so an unfilled skeleton runs and says, right where the answer belongs: `3 * 5 is (This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)`. No crash, no `%%your_turn` needed (it may still be used where it helps).
  - Tested 2026-11-22 in a real kernel (nbclient): IPython normally keeps its last three outputs in `_`, `__` and `___`, but it does not overwrite a `___` that the user set; after three more outputs ours was still there.
  - Where it comes from: `load_ipython_extension` in `python/src/vecdraw/_predict.py` (already loaded by every setup cell) pushes `___` into the notebook's names (`from vecdraw import *` would not export it, since it starts with `_`). The "loading adds no names for the kids" test then allows exactly this one name. Plain kid-readable code: a tiny class with `__repr__` and `__str__` and a comment, in `_predict.py` or a new `_blank.py`.
  - Repeated reminders in the skeleton (user, 2026-11-22): a line at the top, "Fill in every ___ before you run this cell.", and a note on each line with a blank: `print("3 * 5 is", ___)   # fill in the blank: 3 * 5`.
  - Edge cases to handle kindly: arithmetic on a blank (`___ + 1`) or a blank inside a vector (`np.array([___, 4])`, then `draw_vector`): raise a short message, "You still have a ___ to fill in.", from the blank's own operators and from vecdraw's drawing functions (rule 4: plain code). Skeletons should put `___` where a whole answer goes, not inside expressions.
  - A check (with (112)): every `___` in a code cell sits in a cell that follows a "Your turn" (or carries `%%your_turn`), so an example never ships with a blank. The site shows the skeleton's reminder (builds run it); answers live in the teacher guide.
  - "About this notebook" introduces the blank once, next to the magic commands ("Try it: run `print(___)`").
  - Write the rule in AGENTS.md next to (128)'s and the "Your turn" rule: label first, `___` for the kid's part.
- [x] (111) The convention, in AGENTS.md (Prose, or a new "Doing" subsection) and docs/COURSE_DESIGN.md: an active bit at least every 3 paragraphs in Modules 0 to 2, thinning out later; each takes a minute or two; no "in a moment" or "later" promises a kid must remember. Give the kinds a fixed bold label each, so a check can count them: **Try it.** (a code cell of 1 to 3 lines, often with `%guess_first`), **On paper.** (draw, sort, circle, fill in), **Stand up.** (move or point with your body), **With a partner.** (a quick game), **Silly time.** (a funny twist on the same idea). The label is an invitation, not an order (Prose rule).
- [x] (112) A check, `check-active` (in `make check` for Modules 0 to 2, warning only at first): the longest run of markdown paragraphs with no code cell and no active label, per notebook, must be 3 or less; it prints the worst runs, like the measurement above. Tests in `tools/tests/`.
- [x] (113) Brainstorm, Module 0 Part 0.0 (the 27-paragraph start). Ideas:
  - After the Knight: **With a partner.** Make a 3-slot vector about yourself, such as [number of pets, favorite number, hours of sleep]. Say only the numbers; your partner guesses what each slot means.
  - After the table of examples: **On paper.** Spot the vector: circle the lists where adding slot by slot means something (two shopping lists, two phone numbers, two jersey numbers, two pizza orders).
  - **Silly time.** Make the most ridiculous Knight you can: strength 1000000, luck -5. Is it still a vector? (Yes: a vector only promises what each slot means, not that the numbers make sense.)
  - Position names: **Try it.** right there, `knight[0]` with `%guess_first`, instead of "You will see that in a moment". Then: which entry number is `knight[3]`?
  - Element-wise: **Try it.** add two pizza orders in one line, right after the word is defined (the pizza cell moves up).
  - Units: **Silly time.** A snack bar with [200 calories, 200 grams of protein]: which number is "bigger"? Is that even a fair question? (Answer now, not "later": no, they are different units.)
  - Dimension: **On paper.** Write the dimension of: your backpack vector, a color, the Knight, a calculator digit, a tic-tac-toe board.
- [x] (114) Brainstorm, Part 0.1 (moves). Ideas:
  - **Stand up.** Walk the move [3, 4]: 3 steps east, then 4 steps north. Then walk [-3, -4]. Where are you?
  - **With a partner.** Treasure hunt: one partner names a start point and a move on grid paper; the other says where the treasure is.
  - **Silly time.** "My house plus the school": add your own address numbers to a friend's. Where do you land? (Nowhere useful: that is the point.)
  - Bold letters: say why right there (bold means "this is a vector or a point"), instead of "Part 0.2 tells you why".
- [x] (115) Brainstorm, Part 0.2 (adding, subtracting, scaling). Ideas:
  - **On paper.** Draw 5 stacks of paper as 5$p$; draw $-2p$ (two stacks you owe).
  - **Stand up.** A dance move as a vector: do it, do it times 2 (twice as big), times -1 (backwards), times 0 (freeze).
  - **Silly time.** Does order matter for socks then shoes? (Yes.) For two moves? (No.) Why is adding moves different?
  - **Try it.** after each formula: one line of NumPy with `%guess_first` (subtraction, scaling).
- [x] (116) Brainstorm, Part 0.3 (length). Ideas:
  - **On paper.** Measure the diagonal of a sheet of paper with a ruler, then work it out with the Pythagorean theorem. How close?
  - **Stand up.** Taxi against crow: walk [3, 4] along the floor tiles (7 steps) and straight across (about 5).
  - **With a partner.** Chess king race on a grid ($L_\infty$) before the $L_p$ formula (ties to (104)).
- [x] (117) Brainstorm, Part 0.4 (inner product). Ideas:
  - **With a partner.** Arms as vectors: point your arms; same way is positive, a right angle is zero, opposite is negative. Call out the sign.
  - **Silly time.** Inner product of your snack order with the price list: what does the one number mean? (The bill.)
  - **Try it.** the general formula with 5 slots, the Knight and the Rogue.
- [x] (118) Brainstorm, Part 0.5 (normalized). Ideas:
  - **With a partner.** Quiz vectors: three yes/no questions as [1, 0, 1]; whose answers line up most with yours?
  - **Silly time.** A Knight that is 10 times bigger: same "kind" of character? (Normalized: yes.)
- [x] (119) Brainstorm, Part 0.6 (Roblox). Ideas:
  - **Stand up.** Act out the 60-degree view cone with your arms; a partner walks in and out of it.
  - **With a partner.** One is the NPC, one walks; call out "closer" or "farther" from the sign.
- [x] (120) The Deep End stays mostly as it is (it is optional and for kids who like reading), but cut its promises ("a `for` loop, which we will learn next time": either explain the loop in two lines or point to where Module 1 does it).
- [x] (121) Module 1 (rover): the same brainstorm and pass; ideas to start: **Stand up.** be the rover with two "drive modes" (a step pattern each); **With a partner.** one names a charger, the other finds minutes of each mode; **Silly time.** a rover with a reverse gear that only plays music.
- [x] (124) Teacher guide 00: a short note per part on running the **Stand up.** and **With a partner.** bits in a room (and what to do when a kid works alone: talk to a parent, a stuffed animal, or the screen).
- [x] (125) Each activity needs to stay inside the course's rules: square-bracket vectors, no product signs, "inner product", color never the only signal, a picture's prediction before its code cell, a workspace cell for any code a kid writes (`check-your-turn`).
- [x] (126) Order of work, when this is picked up: (111) and (112) first (the rule and the measuring check), then Module 0 part by part ((113) to (120)), teacher guide (124), then Modules 1 and 2 ((121), (122)).
  - Done 2026-11-24 (checked in this pass): the order was followed: (111) and (112), then Module 0 part by part ((113) to (120)), the teacher guide (124) and Module 1 (121), on 2026-11-22. What is left, (122) and (123), has its own items and its place in the Implementation plan.
- [x] (127) Fold in with the (79) audit items (99) to (109): several of those pictures (taxi and king, aim ahead, ride along) can be activities too, so do them in the same pass over each part.
- [x] (122) Module 2 (span): the same; ideas: **On paper.** color every spot the rover can reach; **Silly time.** a broken rover whose two known moves point the same way; **With a partner.** guess the shape of a span before the dots appear.
  - Status 2026-11-24 (checked against the repository): not done. Module 2 has no **Try it.**, **On paper.**, **Stand up.**, **With a partner.** or **Silly time.** (one **Your turn.**), no Check yourself ids, and is not in `STRICT_PRINTS` (`tools/check_active.py`: `{0, 1}`). What, part by part (Parts 2.0 to 2.3, "The name for this", "Your turn: name that span"): an active bit at least every 3 paragraphs and after each new idea, with the labels and the ideas above; a **Check yourself $[2, p, n]$.** cell for each typed answer ((145)); labeled prints; then add 2 to `STRICT_PRINTS`. Module 3, Parts 3.1 to 3.4 build on Part 2.3 now: keep the numbers that Module 3 quotes. In the same pass: (176)'s Module 2 words, (164)'s scalar multiple at `47cd2274` and "vector" in `fd5ecbb4`, (154)'s Deep 2 picture if chosen. Done when: Module 2 has the active bits, `check-active` passes with 2 in `STRICT_PRINTS`, `check-your-turn` passes, `make check` passes.
  - Done 2026-11-27 (S2: 8da510d, 81bbbee, b407d9c, 7c87331): active bits every few paragraphs, Check yourself $[2, p, n]$ cells, labeled prints, and Module 2 in `STRICT_PRINTS`; `check-active` reports no reading run in Module 2.

#### Mastery Coins with a template cell each

- [x] (130) Review 2026-11-22: give Module 0's Mastery Coins a code cell each, with a template for that problem, so a kid can try or check it right there. Example, M 0.0.6: `draw_digit(___)` then `show()`, and the kid types `[1, 1, 1, 1, 1, 1, 0]` in place of the blank. A more gradual start in the early modules: much scaffolding in Module 0, less in Module 1, little later.
  - Today (measured 2026-11-22): each part's coins sit in one markdown cell (10 to 12 coins), followed by one "Scratch space" code cell; only 5 coins are marked **(code)** (M 0.0.5, M 0.1.8, M 0.2.10, M 0.5.8, M 0.6.10); the rest are done on paper. Modules 1 to 4 have no Mastery Coins ("Check yourself" lists instead).
  - [x] (131) Layout: split each part's coin cell so every coin is its own markdown cell (`#### M 0.0.6` and its problem), followed by its own template code cell. Keep "### Mastery Coins 0.x" and the bronze, silver and gold labels. Check that `check-coins` (which reads the markdown joined together) still passes; teach it, if needed, that a coin's template cell belongs to it. Remove the old per-part "Scratch space" cells once every coin has its own.
  - [x] (132) What a template holds, by coin: the vecdraw or NumPy call that fits the problem, with `___` (item (129)) where the kid's answer goes, a label on every print (item (128)), and a reminder comment. Paper coins keep "Do it on paper first" and use the cell to check: for example M 0.2.0, `print("[2, 5] + [4, 1] is", ___)` with a comment "type your paper answer as np.array([...]), then check: print(np.array([2, 5]) + np.array([4, 1]))". Decide per coin; some (explain-in-words coins such as M 0.0.8, M 0.0.9) get a markdown answer cell instead, or no cell.
  - [x] (133) Gradual scaffolding: bronze coins get nearly complete templates (one blank), silver fewer lines, gold only a starting line or an empty cell; Module 1 less than Module 0, and so on. Keep coins earned by explaining to a partner: the template helps check, not replace the explanation. Do not give away the answer in the template's shape (for example, the number of entries is fine; the values are not).
  - [x] (134) Teacher guide 00: for each template, the filled-in version, and add the filled templates to "Check the key" where they can be checked by code, so a broken template fails `make check`.
  - [x] (135) Checks: `check-your-turn` (or the check of (112)) must accept blanks in coin template cells, not only after "Your turn"; and every coin is followed by its template cell or marked as paper-only. Decide whether coin templates use `%%your_turn` (probably not: with `___` they run safely and print the reminder).
  - [x] (140) Review 2026-11-22: what a Module 0 coin template should look like, with M 0.1.0 as the model ("Draw the vector $[4, 3]$ starting at home. Where is its tip?"). Its cell has a drawing call in the from-point, to-point form and a labeled print with blanks for the answer, for example:
    ```python
    # Fill in every ___ before you run this cell.
    new_grid(6)
    draw_arrow([0, 0], [4, 3], label="[4, 3]")   # an arrow from one point to another
    print("The tip is at:", [___, ___])          # fill in each blank with a number
    ```
    (The user wrote "The time is at:"; read as "The tip is at:".) Module 0 is a first tutorial on many skills at once (Python, NumPy, drawing, vectors), so its templates are the most complete in the course: they show the call, and the kid fills in numbers (ties to (133)).
    - [x] (141) The from-point, to-point form does not exist yet: `draw_vector(v, start=P)` takes a move and a start. Add `draw_arrow(start, end, label=None, ...)` (or `draw_vector(v, start=P, end=Q)`; decide) to vecdraw, in plain kid-readable code (rule 4), with a test; it draws the move `end - start` from `start`, and gives back the tip like `draw_vector` does. Also answers a blank kindly (136). Use it where a lesson thinks in points (Part 0.1's car and station, house and school).
    - [x] (142) Decided 2026-11-22 (user): chapters, sections and subsections all count from 0, so coins do too: M 0.1.1 becomes M 0.1.0. AGENTS.md's "Counting starts at 0" now says so. Scope, to do in one scripted pass with `check-coins` and `check-your-turn` enforcing the new numbering:
      - Mastery Coins: all 73 in Module 0, renumbered from 0 within each part; the teacher guide's answer key and "Check the key"; every mention ("M 0.2.11", "the coin M 0.2.12", "M 0.4.6"); the bronze/silver/gold ranges ("Coins 1 to 5 are bronze" becomes "Coins 0 to 4"); scratch items that name coins.
      - The Deep End: Deep 1 to Deep 10 become Deep 0 to Deep 9 in Module 0 (and Deep 1 to 5 or 6 in Modules 1 to 4), with every cross-reference ("Deep 4 tested this", "In Deep 9", "see Deep 8") and the teacher guide's Deep End table.
      - `%%your_turn` names: the third number counts from 0 (`0.2.1` becomes `0.2.0`; four cells in Module 0 today), and the docs that show examples (AGENTS.md, `_predict.py`'s docstring, tests).
      - Decided 2026-11-22 (user: "consistency is IMPORTANT"): numbered list items inside a problem count from 0 too (questions 0., 1., 2. of a Deep problem, the proficiency check, the "Your turn" lists, the counting section's 10 exercises). Markdown lets a list start at 0 (`0. first`; CommonMark sets `start="0"`): verify that Jupyter, Colab, the site (Quarto, Pandoc) and the PDF all show 0 and not 1, before converting; and update AGENTS.md's counting table (its "numbered list items: open" line).
      - Scratch-list ids already count from 0.
  - [x] (136) Review 2026-11-22: vecdraw's functions (`draw_digit`, `draw_vector`, `draw_point`, `draw_path`, `draw_dots`, `draw_skewed_grid`, `angle_between`, `new_grid`, ...) notice when they are given the blank, and answer like the blank itself does, "(This is an empty blank. Find the ___ in your code, delete it, and type your answer in its place.)", instead of a Python error.
    - Test with `is`: the blank is one object (a sentinel), so `if value is BLANK:` is exact. It must also catch a blank inside a list or array, such as `draw_digit([1, 1, ___, 0, 0, 0, 0])` or `np.array([___, 4])` (an array of objects): a plain loop over the entries, checking each with `is`.
    - Where the sentinel lives: in vecdraw itself (for example `python/src/vecdraw/_blank.py`, private so `import *` does not copy it), so `__init__.py` can import it; the magics extension (`_predict.py`) pushes that same object into the notebook as `___`. One object, so `is` works everywhere.
    - What happens: print the reminder (naming the function, e.g. "draw_digit got a blank: ...") and return without drawing; no traceback. Rule 4: one small helper with a plain loop and a comment, called at the top of each drawing function; no decorators.
    - NumPy and plain Python cannot be taught this, so the blank's own operators (`___ + 1`, `2 * ___`, `np.dot(___, b)` through `__array__`) print or raise the same short message where possible; test which ones can.
    - Tests in `python/tests/`: each function given `___`, and a list containing it, prints the reminder and does not raise; the reminder text is the same everywhere (one constant).

#### "Your turn": room to work

- [x] (27) Every "Your turn" exercise gets its own place to work, with skeleton code in the early modules
  A "Your turn" inside a chapter should be followed by a code cell that is the kid's own workspace, not an instruction to edit a cell further up. In the first few modules that cell starts with skeleton code to change: for the seven-segment display, the cell already draws a 7 and the kid changes it into a 4.
  The hope: kids save their copy of the notebook and can come back to see their own work.
  - [x] (28) Audit every "Your turn" in all modules (done 2026-11-19). No workspace cell of their own: Module 0 Part 0.0's seven-segment digit (the next cell is the pizza orders), Notebook 1 Part 5's "Change the charger", Notebook 4 Part 1's "Try three other chargers". They send the kid back to edit an example: Module 0 Part 0.0's "Change `speed` and `time` in the cell above", Part 0.2's "draw `b` first ... in the cell above", Part 0.6's "Go back to the cell where `v` and `f` are made" (four cells to re-run). Partial skeletons already there: Part 0.3 (length, no length-1 line), Part 0.3's L-p tests, Part 0.4's "two more pairs". Fine as they are: Notebook 2's and 3's "Your turn" sections and Notebook 4's slanted paper and basis check, which have `# change me` cells.
  - [x] (29) Write the convention in AGENTS.md's Style section: a "Your turn" is followed by its own code cell; in the first modules it starts as a copy of the example, with `# change me` marks (the pattern several cells already use).
  - [x] (30) Module 0: the seven-segment cell, already drawing a 7, ready to change into a 4.
  - [x] (31) Module 0: the other "Your turn" cells found by (28).
  - [x] (32) Modules 1 to 4: the "Your turn" cells found by (28). Decided 2026-11-19 (default): skeleton code that already shows the example's answer in Modules 0 and 1; from Notebook 2 on, `# change me` cells as they are now.
  - [x] (33) Tell kids how to keep their work. A notebook opened in Colab from the course link is not saved unless they make a copy (File, then "Save a copy in Drive"). Say so in Module 0's introduction and on the home page, and add a note to the teacher guide.
  - [x] (34) Teacher guide 00: answers or notes for any "Your turn" whose cell changes.
  - [x] (35) Maybe a check in `make check` (with a test in `tools/tests/`) that every "Your turn" cell is followed by a code cell.
  - [x] (36) Predict-then-run magics: the first run asks for a prediction, the second run shows the answer. Two forms, both tested in the repo's IPython on 2026-11-19:
    - a line magic for one expression, `%you_predict 1 + 1`. It remembers the expression text in the kernel, so it needs no hash and nothing for make to write. It can only evaluate, not assign, so "Run all" can never leave a name undefined.
    - a cell magic for a multi-line "Your turn" cell, `%%your_turn 0.0.1`, with no hash (changed 2026-11-19): the first run fingerprints the cell as its original, and the cell runs only once the kid has changed it. Unchanged, it prints a short message instead, along the lines of "Your turn: make a change and answer the question. This cell runs once you have changed something." (wording in (42)). It knows which cell is which by the name on its line (45).
    Decided 2026-11-19: the fingerprint is taken on the first run, so make writes nothing into the cells; authors write the name on the magic line ((39), (45)); the fingerprint ignores leading and trailing whitespace and comments; use the magics only where needed, with no `%%always` for the other cells. The seven-segment cell (30) uses neither, because seeing the 7 is the point. The memory resets with the kernel, so a restart asks again.
    - [x] (37) Put both in their own module, so `__init__.py` stays plain (rule 4); `register_magic_function` needs no decorator. Tests in `python/tests/`. The setup cell loads it as an IPython extension, `%load_ext vecdraw._predict` (the module defines `load_ipython_extension(ipython)`), so nothing new lands in the kids' variables.
    - [x] (38) Cell form: the fingerprint strips whitespace and removes comments with Python's `tokenize`, not by cutting at `#`, which would break strings such as `"#ff0000"`. Decided 2026-11-19 (default): blank lines and trailing spaces do not count either.
    - [x] (39) A check in `make check`, like `check-coins`: every `%%your_turn` has a name of the right shape, no name is used twice, and names are not renumbered once published. Tests in `tools/tests/`; AGENTS.md's map and Commands updated if it is a new script.
    - [x] (40) Cell form: on a first "Run all" every guarded cell is skipped, so a later cell that uses a name it defines fails with `NameError`. The tool in (39) rejects a guarded cell that defines a name used further down.
    - [x] (41) Builds: the site, PDF and teacher-guide runs execute each cell once and would publish the prompt in place of the answer. `run_notebooks.py` and `stage_site.py` set an environment variable that makes the magics always run (keep the teacher guide's "All N checks passed").
    - [x] (42) The names and the messages. Decided 2026-11-19: `%guess_first` (line) and `%%your_turn` (cell). `%%your_turn`'s message says, more gracefully: "Your turn: make a change and answer the question. This cell runs once you have changed something." Add the names to AGENTS.md's Style ("Predict, then run").
    - [x] (43) Pick the cells that use each form, from the audit (28).
    - [x] (44) Hide the magics' memory from the kids (decided 2026-11-19). The set of cells that already asked lives inside the module under a private name (`_asked`), never in the notebook's variables, so a kid cannot see it, overwrite it or trip over it. Watch out: the setup cell runs `from vecdraw import *`, and without `__all__` (rule 4 forbids it) that copies every public name in `vecdraw`, including a loaded submodule. A submodule named `predict` would land in the kids' variables as `predict` once loaded, so give the module a private name such as `_predict`. A test checks that loading the magics adds no name to the notebook's variables.
    - [x] (45) How `%%your_turn` knows which cell it is after the kid has edited it. Decided 2026-11-19: a human-readable name on the magic line, written by the author, `%%your_turn 0.5.1`: module, part, and which "Your turn" it is in that part (a book's unit, an exercise; not a Jupyter cell number). Counting follows the course: 0-based where the module is. Modules 1 to 4 still number parts from 1 (see (48)); their names follow the parts as they stand until then. No quotes needed; quotes accepted. The magic keeps `{name: first-run fingerprint}` in its private memory (44).
      Why not the editor's cell id: the kernel learns it only if the editor sends it with the run request (`cellId`, passed on as `info.cell_id`). Tested 2026-11-19: sent gives the id, not sent gives `None`. JupyterLab, Notebook 7 and VS Code send it; `nbclient`, which `make` uses, does not; Colab is undocumented and untested. A name on the magic line works everywhere, including a copy saved to Drive.
      - [x] (46) Optional, for curiosity: in Colab, run `print(get_ipython().kernel.get_parent()["metadata"])` and see whether Colab sends a cell id. It changes nothing above. Result 2026-11-20 (run by the user): `{'colab': {'cell_id': '9hbZNSFOYCxh'}}`. Colab does send one, under `metadata["colab"]["cell_id"]`, not under Jupyter's `cellId`. The names on the magic line stay: they work in every editor and in builds, and a kernel restart forgets the memory either way.

### Tooling

- [x] (213) Added 2026-12-11: a link that jumps past the setup (user, 2026-12-11: "queue up a link at top of most pages to jump directly past the "setup" block to "warmup" or section ?.0").
  - Today every notebook opens with the title cell, the `nav-top` strip (`<<` / `>>`, written by `sync_setup.py`), the **Setup.** paragraph and its two code cells, and then: Module 0 "About this notebook"; Modules 1 to 5 "## Warm-up: ..." or "## Part m.0"; a problem bank "How to use ..." and "## Part m.0"; the assignments their first "## Assignment".
  - The link: one short line near the top, in or under the `nav-top` strip ("Skip the setup: jump to the Warm-up" / "to Part 3.0"), pointing at the first section after the setup. Written by `sync_setup.py` (and `make_assignments.py` for the assignments), never by hand, like the strip, so `check-setup` keeps it right when a first section is renamed.
  - Where each target lives: on the site and in the PDF, a heading's id (`#warm-up-same-skills-new-numbers`; Quarto makes ids from the heading's words; `stage_site.py` already rewrites the strip's links and can rewrite this one; the PDF can drop it or keep an internal link); in Jupyter, a heading anchor (`#Warm-up:-same-skills,-new-numbers`); in Colab, headings show in the table of contents but a link to a heading in the same notebook may not scroll (to test, like (61)'s `run-a-cell` anchor). A stable anchor (an explicit `<a id="start"></a>` in the first section's cell) would make one target for all three, if each viewer honors it.
  - Which pages: "most pages" (user): the six modules, the banks and the assignments; not the teacher guides and keys unless they have the same setup block; not `index.qmd` or the explorer page.
  - Done when: the link sits near the top of those pages, lands on the first section on the site, in Jupyter and (if Colab allows) in Colab, and `check-setup` keeps it correct.
  - Done 2026-12-13: d922490 (Sonnet agent). The line under the top strip of the modules, the bank and the assignments links an anchor cell `start` before the first section; written by sync_setup.py and make_assignments.py, checked by check-setup and a site test. Colab not tested by hand.

- [x] (211) Added 2026-12-11: the site's text column is too narrow (user, 2026-12-11: "overall, I find the notebook not wide enough when rendered in a webpage. almost all python output overflows. Can we make the main text column wider as well as reduce python font slightly ? (and python code should have a little higher contrast please)"; then: "that width adjustment is also a project to queue up, don't change yet.").
  - Today: `_quarto.yml` uses the `cosmo`/`darkly` themes with Quarto's default grid (body 800px), a docked sidebar and the table of contents and other links on the right; `code-overflow: wrap` wraps code but not printed output, which scrolls sideways.
  - Tried and reverted the same day, as a starting point: `grid: body-width: 1000px` under `format: html`; in `site.css`, `div.sourceCode pre, div.sourceCode code, .cell-output pre, .cell-output code { font-size: 0.8rem; }` (Quarto's is 0.875em); `highlight-style: {light: a11y, dark: a11y-dark}`, made to meet WCAG contrast (today's comments are mid-gray).
  - To check: how many outputs still overflow at common screen widths (1280, 1440, 1920) before and after (a Playwright count of `.cell-output pre` whose `scrollWidth > clientWidth`, on every page; it could become a site test or a report); narrow screens and the collapsed sidebar; the explorer and plot_tool pictures inside the wider column (fixed widths?); the teacher site; dark mode; the PDF is not affected. Whether printed output should wrap (`white-space: pre-wrap`) or keep its columns (printed arrays line up).
  - Status 2026-12-11, the width (user: "now I think almost double the width of main page is fine"): the text column grows to nearly twice Quarto's 800px, about 1500px. With the docked sidebar (about 250px) and the right margin (table of contents and other links, about 250px) that is about 2000px, wider than a 1920px screen, so something has to give: Quarto's `page-layout: full`, a narrower or collapsible sidebar, the table of contents moved to the left under the sidebar (`toc-location: left`), or a body that takes all the space left (`body-width` as a maximum, the column shrinking on smaller screens). Long prose lines get hard to read at that width (about 75 characters is the usual comfort): perhaps only code cells and outputs take the full width and the prose keeps a reading width. To show the user side by side at 1440 and 1920.
  - Done when: almost no output overflows at 1440px, code is a little smaller and passes WCAG contrast in light and dark modes, and the user has looked at a few pages.
  - Done 2026-12-13: f2e28ac. Body up to 1500px, table of contents on the left, prose at 50rem, code and output at 0.8rem with long output lines wrapped, a11y code colors; overflowing outputs on the student site 997 of 1149 -> 0 at 1280, 1440 and 1920px; a site test checks 1440px. The user looks at a few pages.

- [x] (147) Review 2026-11-22: a live preview that refreshes when an agent (or anyone) edits a notebook. Today `make preview` stages once (`.build/site/`) and runs `quarto preview` on the staged copy, so edits in `notebooks/` do not reach it until `make stage` runs again; and `make check` stages into the same `.build/site/`, so the two collide (it happened 2026-11-22: a running preview and a `make check` broke each other's build). Plan: `make preview-watch` that stages into its own folder (`.build/preview/`), runs `quarto preview` there, and watches `notebooks/` (and the `.qmd` pages, vecdraw): when a file changes, it re-stages just that notebook (execute it, copy it in), and Quarto's preview reloads the browser. No watcher tool is installed (no entr, watchexec, inotifywait); a small standard-library polling loop (file times every second or two) in `tools/` is enough. Tests; AGENTS.md map and Commands.

### Style

#### Prose: read like good English

- [x] (3) All modules: read like good English prose, starting with Module 0's introduction
  Module 0's introduction gives orders ("The one rule: predict, then run. Before you run a cell, say out loud what you think it will print or draw. Being wrong is fine. Being surprised is how you learn."). Rewrite it to be friendly and inviting, keeping the predict-then-run idea but as an invitation rather than a command.
  Then do the same in every module: an opening sentence at the top of the document that grabs the reader, a good topic sentence at the start of each introductory paragraph, and, sometimes, a concluding sentence to close a concluding paragraph. The notebooks should read like good English prose that happens to contain a foreign language of graphs, math symbols and computation.
  - [x] (18) Write the convention first: a "Prose" subsection in AGENTS.md's Style section (grabbing opener, topic sentences, concluding sentences where they fit, invite rather than command). Keep "Predict, then run" as an invitation, since Style requires a prediction prompt before code cells.
  - [x] (19) Module 0: rewrite the introduction's "The one rule: predict, then run" paragraph.
  - [x] (20) Module 0: a prose pass over Parts 0.0 to 0.6, the cheat sheet, the proficiency check and the Deep End.
  - [x] (21) Module 1: prose pass (`01_rover_moves_linear_combinations`).
  - [x] (22) Module 2: prose pass (`02_span_everywhere_the_rover_can_reach`).
  - [x] (23) Module 3: prose pass (`03_getting_back_home_dependence`).
  - [x] (24) Module 4: prose pass (`04_basis_and_dimension`).
  - [x] (25) Decided 2026-11-19 (default, change if wanted): teacher guide 00 gets the same pass, lighter, since its readers are adults.
- [x] (51) Rethink what an opening does (2026-11-20). A topic sentence works best when it tells the reader what the coming section is about; grabbing attention is one strategy, not the definition of an introductory sentence or paragraph. Good English composition has many practices that make reading faster, communication clearer and the reading pleasant (an attention grabber helps with the last).
  - [x] (52) Rewrite AGENTS.md's Prose subsection: openings and topic sentences first inform (what this section is about, what you will be able to do); an attention grabber is one tool among several; list the other practices worth keeping (one idea per paragraph, given-before-new, signposts between sections, parallel structure in lists, concluding sentences that say what was learned).
  - [x] (53) Re-read the openings written on 2026-11-19 (Module 0's introduction and the openings of Notebooks 1 to 4, and the Part openings of Module 0) against (52): each should also tell the reader what is coming. Do it in the same pass as (50), so each notebook is opened once.

#### Questions every kid can understand

- [x] (79) Review 2026-11-20. Write in AGENTS.md (Style, and docs/COURSE_DESIGN.md if it fits there): even when a fifth grader cannot solve a problem, they should mostly understand what it asks. Then read the hardest questions (gold coins, Beyond the coins, the Deep End) against that rule and list the ones that need a picture, an example or simpler words.
- [x] (99) Found by (79), 2026-11-20. M 0.2.10 (gold): the three readings $(-5)\mathbf{x}$, $-(5\mathbf{x})$ and $5(-\mathbf{x})$ are hard to tell apart on sight. Needs a worked example with other numbers (say $-2[1, 1]$ read all three ways) or simpler words for each reading before the coin.
- [x] (100) Found by (79), 2026-11-20. M 0.3.8 (gold): "a chaser NPC moves 4 studs every frame toward a target, the move is $[12, 0, 9]$" asks for a 3D velocity with no picture. Needs a top view ($x$ and $z$; $y$ is up) of the chaser, the target and the move.
- [x] (101) Found by (79), 2026-11-20. M 0.4.9 (gold) and Deep 2: "a vector that points to the car's left" assumes kids can picture a car's left from a heading. Needs a picture of a car pointing along $\mathbf{h} = [3, 4]$ with its left and right sides marked.
- [x] (102) Found by (79), 2026-11-20. M 0.5.9 (gold): "the angle between two runners" is abstract. Needs a picture of the two [distance, time] vectors in meters and seconds and in kilometers and minutes, or simpler words for what that angle measures.
- [x] (103) Found by (79), 2026-11-20. M 0.6.8 (gold): the flying NPC at $[2, 3, 6]$ and $[2, 6, 3]$, with $\mathbf{f} = [0, 0, 1]$. Needs a side view ($y$ up) showing the two spots, the looking direction and the view cone.
- [x] (104) Found by (79), 2026-11-20. Part 0.3, Beyond the coins: the $L_p$ formula comes before kids have a reason to ask "how big is a vector, other ways?". Needs a picture of the three ways to measure $[3, 4]$ (taxi blocks, the crow's straight line, king moves) before the formula.
- [x] (105) Found by (79), 2026-11-20. Deep 6, question 3: "Give the NPC a field of view" does not say what that means in code. Needs an example pointing at Part 0.6's view number ($\langle \mathbf{f}, \hat{\mathbf{d}} \rangle$ at least 0.5).
- [x] (106) Found by (79), 2026-11-20. Deep 7, question 0: "a vector with $\lVert \mathbf{v} \rVert_1 = \sqrt{n} \, \lVert \mathbf{v} \rVert_2$" is hard to read. Needs a worked example with numbers (both sides for $[1, 2]$, not a tie, then for a tie) or simpler words for $\sqrt{n}$.
- [x] (107) Found by (79), 2026-11-20. Deep 8, question 2, "Aim ahead": needs a picture of the NPC now, its velocity arrow, the spot a moment ahead, and the chaser heading there while facing the NPC.
- [x] (108) Found by (79), 2026-11-20. Deep 9, question 1, "Ride along with the NPC": needs a picture of the move $\mathbf{r}_0 + s\mathbf{d}$ from you to the NPC at a few moments $s$ between 0 and 1 (numbered, like `draw_steps`).
- [x] (109) Found by (79), 2026-11-20. Deep 9, question 5: "its graph is a curve with a lowest point" needs the graph itself: size squared against $s$, with the lowest point and the part between $s = 0$ and $s = 1$ marked.

### Structure

- [x] (48) Renumber every module to count from 0, like Module 0: "Module N" titles, parts N.0, N.1, ...; today Modules 1 to 4 are titled "Notebook N" with Part 1, Part 2, .... Update the chapter navigation, `index.qmd`, every cross-reference ("Part 6 of Notebook 1"), and the `%%your_turn` names (45).
- [x] (50) Notebooks 1 to 4 still write math as code, in the old style: `3 * (2, -1) + 2 * (1, 4)`, `c * a + d * b`, `1*c + 3*d = 107`, `(2, -1)` dot `(3, 6)`. AGENTS.md's Style wants LaTeX with bold vectors, `2\mathbf{a}` for scaling and no `*` outside code (Lesson 0 was converted on 2026-11-18). Converting changes lesson wording everywhere in those notebooks. Decided 2026-11-20: yes, LaTeX is better; do it together with (48), and with a deeper prose pass (21) to (24), so each notebook is opened once.
- [x] (81) Organize the user's notes and inputs into a dated folder, for example `inputs/YYYY/MM/DD/descriptive_filename.md` (requested 2026-11-20). First: move `alt-lingo-brain-rot.md` and `alt-lingo-comics.md` (added 2026-11-20, now at the repo root). Decide whether `inputs/` sits at the top or under `docs/` (internal: never published; a site test checks `docs/`, so a top-level `inputs/` needs the same guard). Update AGENTS.md's map (it lists the two files at the root until then), `tools/copyright.py`'s rules if a new folder needs one, and `tools/check_gitignore.py`'s lists.

### Fixes

- [x] (49) Module 4, Deep 1 points to "Notebook 0, Part 5" for what is special about $\mathbf{p}$ and $\mathbf{q}$ (they are perpendicular). Perpendicular and the sign rule are Part 0.4 today.
- [x] (26) Teacher guide 00 says "the answer key for all 70 Mastery Coins" in its opening paragraph, but its "What changed" list says "There are now 71 coins", and the student notebook has 71. Make the opening say 71.
- [x] (177) Found 2026-11-24: "mode" is left in code after de833fd and 88b61c2 (AGENTS.md: "never 'mode'"). `python/src/vecdraw/__init__.py` line 140, a comment kids read: `# A leg of length 0 (like 0 minutes of a mode) has no arrow,`; `python/tests/test_drawing.py` line 36 (`0 minutes of each mode`); `python/src/plot_tool/module1/part5.py`'s docstrings, lines 6, 45, 47, 48 ("mode a", "the two drive modes"); `python/src/plot_tool/module3/part6.py`, a loop variable `mode` (lines 161 to 165 and 270 to 272).
  - What: "known move" in the Module 1 places, "supply move" in the Module 3 ones (the loop variable `move`); no behavior change.
  - Done when: `grep -rniw 'modes\?' python/src python/tests` finds only plotly and matplotlib keywords (`aspectmode`, `mode=`), `make test-python` passes.
  - Done 2026-11-27 (13058e9): known move and supply move in vecdraw's comment, the test and plot_tool; `grep -rniw 'modes\?'` finds only plotly keywords.
- [x] (178) Found 2026-11-24: Module 3 after the new Part 3.5 (04a73bc).
  - (0) **Check yourself $[3, 4, 1]$.** (cell `check-3-4-1-text`) asks, after $c$ and $d$ for $[-3, 8]$, "on flat paper, can three supply moves ever be independent?" Part 3.5 answers that, not Part 3.4 (before 04a73bc, Part 3.4 said it). Move the second question into its own id $[3, 5, 1]$, keeping $[3, 4, 1]$ for $c$ and $d$; the end list then reads $[3, 1, 1]$, $[3, 2, 1]$, $[3, 3, 1]$, $[3, 4, 1]$, $[3, 5, 1]$, $[3, 6, 1]$.
  - (1) The cells `check-3-5-1-text` and `check-3-5-1` hold $[3, 6, 1]$ (Part 3.6). Cell ids are never shown, but they key the translation database ((82)) and the cross-version links ((91)): rename them to `check-3-6-1-text` and `check-3-6-1` now, while nothing is translated, and give the new $[3, 5, 1]$ cells the freed names.
  - (2) Part 3.5 (`third-mode-redundant`) calls supply moves that are not the zero vector "three **nontrivial** supply moves", bold, while "The names for this" defines the **nontrivial combination** and AGENTS.md's Words row has only the combination. Decision: keep the vector meaning and add it to the Words row ("a nontrivial vector is one that is not the zero vector"), or write "three supply moves that are not the zero vector" and keep nontrivial for combinations.
  - Done when: (0) and (1) are done, (2) is decided and carried out, `check-your-turn` and `make check` pass.
  - Done 2026-11-27 (S3): (0) and (1) in 13c8f49 ($[3, 5, 1]$ gets Part 3.5's question; `check-3-6-1-text`, `check-3-6-1`); (2) decided (decision 8: "nontrivial" means "not all zeros", for vectors and combinations) and carried out in a1d15f8, with the Words row in d5cc042.
