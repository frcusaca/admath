<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Admath Worksheet Assignments Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Generate one worksheet assignment per deepest section of the book (Old review + New practice) from the Admath worksheet problem bank, reproducibly, with a generated key and a check that the committed copies match a fresh run.

**Architecture:** A pure library, `tools/assignments.py` (read the bank and its key, draw, render notebooks), a CLI `tools/make_assignments.py` (write or `--check`), settings in `tools/assignments.toml`. The generated notebooks are wired into the existing tools the same way the problem bank is (`git show a178f60` lists every place).

**Tech Stack:** Python 3 (`.venv/bin/python`), NumPy's legacy `numpy.random.RandomState`, `tomllib`, pytest (`make test-tools`), the repo's `tools/nbutil.py`.

**Spec:** `docs/superpowers/specs/2026-12-07-worksheet-assignments-design.md` (approved by the user 2026-12-07). Read it and AGENTS.md first.

## Global Constraints

- Names: "Admath worksheet problem bank" (files stay `part_N_problem_bank*.ipynb`), "Admath worksheet assignments" (`part_N_worksheet_assignments.ipynb`, key `part_N_worksheet_assignments_teacher_key.ipynb`).
- Old pool for a.b.c: every bank problem in a section lexicographically before a.b.c, across all modules; never a.b.c.
- Draw weight e^(-k_p), k_p = uses so far; k_p += 1 after each draw and for each New pick; weight 0 for problems already in the current assignment.
- `numpy.random.RandomState(seed)`, never `default_rng`; one pass through all banks, modules in order.
- `tools/assignments.toml`: `seed = 20261207`, `new = 6`, `old = 6`.
- New: positions `round(j * (n - 1) / (new - 1))`, j = 0..new-1, of the section's n problems (all of them if n <= new); bank order.
- Old shown sorted by section (oldest first), then bank order.
- Ids `A a.b.c.n`, n from 0 through the assignment, Old first; stars kept; "Beyond the coins" sections' problems get one more star (`\*` if none).
- Every starred Old problem's markdown cell ends with `\n\n*Hint: this uses Part a.b, "<section title>".*` (sub-section 0: the Part's title).
- Problem text and code copied exactly, except every occurrence of the bank id (`P a.b.c.n`) becomes the A id, and the heading gets the new stars.
- Committed notebooks carry no outputs; American spelling; copyright lines (`make copyright`); commit trailers per AGENTS.md rule 9; `make check` before every commit; never push.

## Review Focus

1. Running `make sync-setup`, `make strip` and `make copyright` right after `make assignments` changes nothing (the tools must agree on every cell, or the checks fight each other). Test in Task 4.
2. Same output under different `PYTHONHASHSEED` values (no iteration over sets). Test in Task 1.
3. A bank id appearing inside another id (`P 0.2.0.1` inside `P 0.2.0.13`) is not half-replaced. Test in Task 2.
4. The key and its answers never reach the student site or the Colab zip. Test in Task 4 (extend the existing site/bundle tests).
5. Cell ids are unique in each generated notebook even when one bank problem appears in several assignments. Test in Task 2.

---

### Task 0: Rename to "Admath worksheet problem bank"

**Files:** Modify: `notebooks/part_0_problem_bank.ipynb` (title cell, how-to cell), `notebooks/part_0_problem_bank_teacher_key.ipynb` (title cell), `index.qmd` (column header, sentence below the table), `_quarto-student.yml` (Home text), `AGENTS.md` (Style heading "The admath problem bank" and every prose mention; map rows), `tools/*.py` docstrings and messages that say "the admath problem bank", `explorer/e2e-site/*.ts` if a test matches the old wording.

- [ ] **Step 1:** `git grep -n -i "admath problem bank\|Problem bank for Module\|problem bank:"` and list every hit.
- [ ] **Step 2:** Change the display name to "Admath worksheet problem bank" (titles: `# Admath worksheet problem bank for Module 0: ...`; prose: "the worksheet problem bank" after the first mention). File names, tool names (`check-problem-bank`), function names and ids stay.
- [ ] **Step 3:** `make check` → passes.
- [ ] **Step 4:** Commit: `Rename the problem bank to the Admath worksheet problem bank (scratch (191))`.

### Task 1: Read the bank and draw (`tools/assignments.py`)

**Files:** Create: `tools/assignments.py`, `tools/assignments.toml`, `tools/tests/test_assignments.py`.

**Interfaces:**
- Consumes: `check_problem_bank.headings`, `SECTION`, `PROBLEM`, `KEY_ROW`; `nbutil.load`, `text`, `problem_bank_notebooks`, `problem_bank_keys`, `problem_bank_module`.
- Produces:
  - `Problem` (frozen dataclass): `pid: str` (`"P 0.3.1.2"`), `section: tuple[int, int, int]`, `stars: int`, `markdown: str`, `code: str`, `answer: str`, `notes: str`.
  - `Section` (dataclass): `sid: tuple[int, int, int]`, `title: str` (deepest-section title without the id), `part_title: str` (`"Part 0.3: Length and unit vectors"`), `optional: bool` (title starts with `"Beyond the coins:"`), `problems: list[Problem]`.
  - `Assignment` (dataclass): `section: Section`, `old: list[Problem]` (display order), `new: list[Problem]`.
  - `read_bank(bank_path, key_path) -> list[Section]`.
  - `load_settings(path=TOOLS / "assignments.toml") -> dict` (`seed`, `new`, `old`).
  - `new_picks(section: Section, count: int) -> list[Problem]`.
  - `draw(sections: list[Section], seed: int, new: int, old: int) -> list[Assignment]` (sections in lexicographic order).

- [ ] **Step 1: Write the failing tests** (synthetic `Section`s built in the test, no notebooks):
  - `test_new_picks_spread`: n = 15, count 6 → indices `[0, 3, 6, 8, 11, 14]` (Python `round`); n = 4 → all 4.
  - `test_first_section_has_no_old`: `draw(...)[0].old == []`.
  - `test_old_only_from_earlier_sections`: every `p.section < a.section.sid` for every assignment.
  - `test_no_repeat_within_assignment`: `len(set(pids)) == len(pids)` over old + new.
  - `test_old_sorted_by_section_then_bank_order`.
  - `test_same_seed_same_output` and `test_other_seed_other_output`.
  - `test_unused_preferred`: two earlier sections of 1 and 50 problems, old = 1, 2000 draws over seeds: the 50-problem section is drawn in > 90% (weights by problem count).
  - `test_reuse_when_pool_small`: one earlier section of 2 problems, 3 later assignments with old = 2 → every assignment still has 2 Old problems.
  - `test_read_bank_part0`: `read_bank` on the real Module 0 files → 27 sections, 485 problems, section `(0, 3, 1)` optional, every problem has a non-empty answer.
  - `test_hash_seed_independent`: run `make_assignments.py --print-summary` in subprocesses with `PYTHONHASHSEED=1` and `=2` → identical stdout (add this test in Task 3, when the CLI exists).
- [ ] **Step 2:** `.venv/bin/python -m pytest tools/tests/test_assignments.py -q` → fails (module missing).
- [ ] **Step 3: Implement.** `draw` follows the spec's 5.2 pseudocode exactly: `k` is a dict keyed by pid; for each draw, `w = np.exp(-np.array([k[p] ...], dtype=float))`, zero for already picked, `rng.choice(len(pool), p=w / w.sum())`; the pool is the problems of all earlier sections in section order, then bank order. Old display order: sort by `(section, bank index)`. Settings via `tomllib`.
- [ ] **Step 4:** Tests pass.
- [ ] **Step 5:** Commit: `Worksheet assignments: read the bank and draw with weights e^(-uses) (scratch (191))`.

### Task 2: Render the notebooks

**Files:** Modify: `tools/assignments.py`; Test: `tools/tests/test_assignments.py`.

**Interfaces:**
- Consumes: Task 1's types; the bank notebook's first cells (title, `nav-top`, `setup-md`, `setup`, `imports`) and last cell (footer).
- Produces:
  - `assignment_id(a: Assignment, n: int) -> str` (`"A 0.4.2.3"`).
  - `render_problem(p: Problem, aid: str, extra_star: bool, hint: str | None) -> list[dict]` (a markdown and a code cell, ids `a-0-4-2-3` and `a-0-4-2-3-code`).
  - `render_assignments(module: int, book_title: str, assignments: list[Assignment], bank_cells: list[dict]) -> dict` (a notebook).
  - `render_key(module: int, book_title: str, assignments: list[Assignment], summary: str) -> dict`.

- [ ] **Step 1: Write the failing tests:**
  - `test_relabel_whole_ids`: a code cell printing `"P 0.2.0.1, ..."` and `"P 0.2.0.13, ..."` relabeled for `P 0.2.0.1` changes only the first (match with `re.escape(pid) + r"(?![0-9.])"`... careful: `"P 0.2.0.1,"` ends with a comma, `"P 0.2.0.1."` at sentence end must still match; use `(?!\d)`).
  - `test_heading_and_stars`: optional section, bank stars 0 → heading `#### A 0.5.3.2 \*`; bank stars 1 → `\*\*`.
  - `test_hint_only_on_starred_old`: starred Old ends with `*Hint: this uses Part 0.3, "Beyond the coins: other ways to measure size".*`; sub-section 0 uses the Part's title; unstarred Old and all New have no hint.
  - `test_cell_ids_unique`: render Module 0 → all cell ids distinct.
  - `test_layout`: notebook has `## Assignment 0.0.0: What is a vector?` with only `### New`; `0.4.2` has `### Old` then `### New`; 6 + 6 problems.
  - `test_key_rows`: each assignment's table `| Problem | Bank id | Answer | Notes |` has one row per A id, answer and notes equal to the bank key's.
- [ ] **Step 2:** Run → fail.
- [ ] **Step 3: Implement.** Assignments notebook: title cell `# Admath worksheet assignments for Module N: <book title>` plus the bank title cell's `<small>` copyright line; then the bank's `nav-top`, `setup-md`, `setup`, `imports` cells as they are; a how-to cell (id `how-to`, 2 to 4 sentences: one assignment per section of the book, do them in order, Old reviews earlier sections, starred problems are harder and their hint says where to look back); then per assignment `## Assignment a.b.c: <title>`, `### Old` (omitted when empty), `### New`; the bank's footer cell last. Key: title `# Answer key: Admath worksheet assignments for Module N: <book title>`, "For the teacher. Do not share with the kids." and the summary; per assignment `## Assignment ...` with the table; a last code cell `ROWS = [("A 0.0.0.0", "P 0.0.0.0"), ...]` that asserts every A id's section is the assignment's, every bank section <= it, ids count from 0, and ends `print(f"All {checked} checks passed.")`. No outputs, `execution_count: None`.
- [ ] **Step 4:** Tests pass.
- [ ] **Step 5:** Commit: `Worksheet assignments: render the notebooks and the key (scratch (191))`.

### Task 3: CLI, settings and `check-assignments`

**Files:** Create: `tools/make_assignments.py`; Modify: `Makefile` (targets `assignments`, `check-assignments` after `check-problem-bank` in `check` and in the quick-check list); Test: `tools/tests/test_assignments.py`.

**Interfaces:**
- Consumes: Tasks 1 and 2.
- Produces: `python tools/make_assignments.py` (write all modules), `--check` (exit 1 with the first differing cell, naming file and cell id), `--print-summary` (uses per problem: max uses, reuses, never used, per module); `generate(notebooks_dir: Path) -> dict[Path, dict]`.

- [ ] **Step 1: Write the failing tests:** `test_check_passes_on_fresh_output` (generate into a tmp copy of `notebooks/`, `--check` passes); `test_check_fails_on_edit` (change one problem's text in the tmp copy → `--check` fails, message names the cell); `test_check_fails_on_missing_file`; `test_hash_seed_independent` (Task 1).
- [ ] **Step 2:** Run → fail.
- [ ] **Step 3: Implement.** `--check` compares cell type, id and source only. Takes `--notebooks DIR` for the tests (default `nbutil.NOTEBOOKS`). Prints `assignments: N assignments in M modules, K problems drawn, R reuses` on success.
- [ ] **Step 4:** Tests pass.
- [ ] **Step 5:** Commit: `Worksheet assignments: make assignments and check-assignments (scratch (191))`.

### Task 4: Wire them into the course tools and the sites

**Files:** Modify (follow `git show a178f60` for each): `tools/nbutil.py` (`assignment_notebooks()`, `assignment_keys()`, `assignment_module(path)`; `all_notebooks()` includes them), `tools/sync_setup.py` (assignments get the bank's setup cells and one link back to the book; `book_of` and `bank_nav_html` accept either kind, with the link's title naming what it is), `tools/stage_site.py`, `tools/run_notebooks.py` (the key must print "All N checks passed."), `tools/check_active.py`, `tools/bundle_colab.py` (assignments, never keys), `tools/live_preview.toml`, `_quarto-student.yml` (render `notebooks/part_*_worksheet_assignments.ipynb`), `_quarto-teacher.yml` (keys already match `*teacher*`), `index.qmd` (a "Worksheet assignments" column after the bank's), `Makefile` (`NOTEBOOKS` glob includes `part_*_worksheet_assignments*.ipynb`), `tools/copyright.py` if needed; Test: `tools/tests/test_checks.py`, `explorer/e2e-site/site.spec.ts`.

- [ ] **Step 1: Write the failing tests:** `test_tools_agree_after_generation` (in a tmp copy: generate, then run `sync_setup.py --check`, `check_clean.py`, `copyright.py` check → all pass, nothing to fix); extend the bundle test: the zip has `part_0_worksheet_assignments.ipynb` and no `*teacher*`; extend the site test: the student site has the assignments page and a link to it from `index.html`, and no page with "Answer key: Admath worksheet assignments".
- [ ] **Step 2:** Run → fail.
- [ ] **Step 3:** Implement the wiring. If `sync_setup.py` would write any cell differently from the generator, change the generator to call `sync_setup`'s functions for those cells (one source for the strip and setup cells).
- [ ] **Step 4:** `make assignments && make check` → passes (site, teacher site and PDFs included).
- [ ] **Step 5:** Commit: `Worksheet assignments: Module 0, generated, on the student site and in the Colab zip (scratch (191))` with the generated notebooks.

### Task 5: Documentation

**Files:** Modify: `AGENTS.md` (map rows for the two notebooks, `tools/assignments.py`, `make_assignments.py`, `assignments.toml`; Commands table and the `make check` list; Style: a short "Admath worksheet assignments" paragraph after the bank's: generated, never edit by hand, regenerate after any bank change with `make assignments`), `maintainer.readme.md` (how to regenerate), `docs/todo/scratch.todo.md` (191: assignments done for Module 0; freezing as a later item).

- [ ] **Step 1:** Edit. **Step 2:** `make check` → passes (`check-agents` sees every new tool and target). **Step 3:** Commit: `AGENTS.md and manual: worksheet assignments (scratch (191))`.
