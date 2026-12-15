# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The worksheet assignments: the draw, the notebooks and make_assignments.py."""
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import assignments as asg  # noqa: E402


def problem(section, n, stars=0):
    pid = "P " + ".".join(str(x) for x in section) + f".{n}"
    heading = f"#### {pid}" + (" " + "\\*" * stars if stars else "")
    return asg.Problem(pid, section, stars, f"{heading}\n\n**(on paper)** Problem {n}.", f'print("{pid}, answer:", ___)', f"answer {n}", "")


def section(sid, count, title="Section", optional=False):
    s = asg.Section(sid, title, f"Part {sid[0]}.{sid[1]}: Part title", optional)
    s.problems = [problem(sid, n) for n in range(count)]
    return s


def course():
    return [section((0, 0, 0), 15), section((0, 0, 1), 12), section((0, 1, 0), 20), section((0, 1, 1), 4),
            section((0, 2, 0), 30), section((1, 0, 0), 14)]


def test_new_picks_spread():
    s = section((0, 0, 0), 15)
    assert [p.pid for p in asg.new_picks(s, 6)] == [f"P 0.0.0.{n}" for n in (0, 3, 6, 8, 11, 14)]
    small = section((0, 0, 0), 4)
    assert asg.new_picks(small, 6) == small.problems


def test_first_section_has_no_old():
    assert asg.draw(course(), seed=1, new=6, old=6)[0].old == []


def test_old_only_from_earlier_sections():
    for a in asg.draw(course(), seed=1, new=6, old=6):
        assert all(p.section < a.section.sid for p in a.old)
        assert all(p.section == a.section.sid for p in a.new)
        assert len(a.old) == (0 if a.section.sid == (0, 0, 0) else 6)


def test_no_repeat_within_assignment():
    for seed in range(20):
        for a in asg.draw(course(), seed=seed, new=6, old=6):
            pids = [p.pid for p in a.old + a.new]
            assert len(set(pids)) == len(pids)


def test_old_sorted_by_section_then_bank_order():
    for seed in range(20):
        for a in asg.draw(course(), seed=seed, new=6, old=6):
            keys = [(p.section, int(p.pid.split(".")[-1])) for p in a.old]
            assert keys == sorted(keys)


def pids(assignments):
    return [[p.pid for p in a.old + a.new] for a in assignments]


def test_same_seed_same_output():
    assert pids(asg.draw(course(), seed=7, new=6, old=6)) == pids(asg.draw(course(), seed=7, new=6, old=6))


def test_other_seed_other_output():
    assert pids(asg.draw(course(), seed=7, new=6, old=6)) != pids(asg.draw(course(), seed=8, new=6, old=6))


def test_unused_preferred():
    # weights go by problems, so a section of 50 problems is drawn far more often than one of 1
    big = 0
    for seed in range(2000):
        sections = [section((0, 0, 0), 1), section((0, 0, 1), 50), section((0, 0, 2), 1)]
        last = asg.draw(sections, seed=seed, new=0, old=1)[-1]
        big += last.old[0].section == (0, 0, 1)
    assert big > 0.9 * 2000


def test_reuse_when_pool_small():
    # only 2 problems come before the last three sections, so each of them reuses both
    sections = [section((0, 0, 0), 2), section((0, 0, 1), 0), section((0, 0, 2), 0), section((0, 0, 3), 0)]
    for seed in range(10):
        for a in asg.draw(sections, seed=seed, new=6, old=2)[1:]:
            assert [p.pid for p in a.old] == ["P 0.0.0.0", "P 0.0.0.1"]


def test_read_bank_part0():
    sections = asg.read_bank(ROOT / "notebooks/part_0_problem_bank.ipynb", ROOT / "notebooks/part_0_problem_bank_teacher_key.ipynb")
    assert len(sections) == 27
    assert sum(len(s.problems) for s in sections) == 544
    optional = {s.sid: s.optional for s in sections}
    assert optional[(0, 3, 1)] and not optional[(0, 3, 0)]
    assert [s.sid for s in sections] == sorted(s.sid for s in sections)
    assert all(p.answer for s in sections for p in s.problems)
    first = sections[0]
    assert first.title == "What is a vector?" and first.part_title == "Part 0.0: What is a vector?"
    assert first.problems[0].markdown.startswith("#### P 0.0.0.0\n")
    assert first.problems[0].code.startswith("# Fill in every ___")


def test_settings():
    assert asg.load_settings() == {"seed": 20261207, "new": 6, "old": 6}


# ---- The notebooks ---------------------------------------------------------

BANK = ROOT / "notebooks/part_0_problem_bank.ipynb"
BANK_KEY = ROOT / "notebooks/part_0_problem_bank_teacher_key.ipynb"
BOOK_TITLE = "Vectors, length and the inner product"


def module0():
    sections = asg.read_bank(BANK, BANK_KEY)
    settings = asg.load_settings()
    return sections, asg.draw(sections, settings["seed"], settings["new"], settings["old"])


def cell_text(cell):
    return "".join(cell["source"])


def test_relabel_whole_ids():
    code = 'print("P 0.2.0.1, sum:", ___)\nprint("P 0.2.0.13, sum:", ___)\n# as in P 0.2.0.1.'
    out = asg.relabel(code, "P 0.2.0.1", "A 0.4.2.3")
    assert out == 'print("A 0.4.2.3, sum:", ___)\nprint("P 0.2.0.13, sum:", ___)\n# as in A 0.4.2.3.'


def test_heading_and_stars():
    plain = problem((0, 5, 3), 2)
    md, code = asg.render_problem(plain, "A 0.5.3.2", True, None)
    assert cell_text(md).startswith("#### A 0.5.3.2 \\*\n\n**(on paper)**")
    assert cell_text(code) == 'print("A 0.5.3.2, answer:", ___)'
    starred = problem((0, 5, 3), 2, stars=1)
    md, _ = asg.render_problem(starred, "A 0.5.3.2", True, None)
    assert cell_text(md).startswith("#### A 0.5.3.2 \\*\\*\n")
    md, _ = asg.render_problem(starred, "A 0.5.3.2", False, None)
    assert cell_text(md).startswith("#### A 0.5.3.2 \\*\n")


def test_hint_only_on_starred_old():
    sections, assignments = module0()
    home = {s.sid: s for s in sections}
    nb = asg.render_assignments(0, BOOK_TITLE, assignments, json.loads(BANK.read_text()), sections)
    cells = {c["id"]: cell_text(c) for c in nb["cells"]}
    seen_hint = seen_sub0_hint = 0
    for a in assignments:
        for aid, p, part in asg.numbered(a):
            source = cells["a-" + aid[2:].replace(".", "-")]
            starred = "\\*" in source.splitlines()[0]
            hint = source.splitlines()[-1]
            if part == "old" and starred:
                s = home[p.section]
                assert hint == f'*Hint: this uses Part {s.sid[0]}.{s.sid[1]}, "{s.title}".*'
                seen_hint += 1
                if s.sid[2] == 0:
                    assert s.title == s.part_title.split(": ", 1)[1]
                    seen_sub0_hint += 1
            else:
                assert "*Hint:" not in source
    assert seen_hint and seen_sub0_hint
    beyond = asg.hint_for(home[(0, 3, 1)])
    assert beyond == '*Hint: this uses Part 0.3, "Beyond the coins: other ways to measure size".*'


def test_cell_ids_unique():
    sections, assignments = module0()
    nb = asg.render_assignments(0, BOOK_TITLE, assignments, json.loads(BANK.read_text()), sections)
    ids = [c["id"] for c in nb["cells"]]
    assert len(ids) == len(set(ids))
    used = [p.pid for a in assignments for p in a.old + a.new]
    assert len(used) > len(set(used))       # some bank problem is in more than one assignment
    key = asg.render_key(0, BOOK_TITLE, assignments, "summary", json.loads(BANK_KEY.read_text()), sections)
    ids = [c["id"] for c in key["cells"]]
    assert len(ids) == len(set(ids))


def test_layout():
    sections, assignments = module0()
    nb = asg.render_assignments(0, BOOK_TITLE, assignments, json.loads(BANK.read_text()), sections)
    cells = nb["cells"]
    assert cell_text(cells[0]).startswith(f"# Admath worksheet assignments for Module 0: {BOOK_TITLE}\n")
    assert [c["id"] for c in cells[1:6]] == ["nav-top", "setup-md", "setup", "imports", "how-to"]
    assert [c["id"] for c in cells[-2:]] == ["nav-bottom", "copyright"]
    assert all(c.get("outputs", []) == [] and c.get("execution_count") is None for c in cells if c["cell_type"] == "code")
    heads = [cell_text(c) for c in cells if cell_text(c).startswith(("## ", "### "))]
    first = heads.index("## Assignment 0.0.0: What is a vector?")
    assert heads[first + 1] == "### New" and heads[first + 2].startswith("## Assignment 0.0.1")
    at = heads.index("## Assignment 0.4.2: The sign rule")
    assert heads[at + 1: at + 3] == ["### Old", "### New"]
    count = [c for c in cells if cell_text(c).startswith("#### A 0.4.2.")]
    assert len(count) == 12
    assert len(heads) == 27 + 26 * 2 + 1


def test_key_rows():
    sections, assignments = module0()
    key = asg.render_key(0, BOOK_TITLE, assignments, "summary", json.loads(BANK_KEY.read_text()), sections)
    bank_rows = asg.read_key(BANK_KEY)
    tables = [cell_text(c) for c in key["cells"] if cell_text(c).startswith("## Assignment ")]
    assert len(tables) == 27
    for a, table in zip(assignments, tables):
        lines = table.splitlines()
        assert lines[2] == "| Problem | Bank id | Answer | Notes |"
        rows = lines[4:]
        assert len(rows) == len(a.old) + len(a.new)
        for (aid, p, _), row in zip(asg.numbered(a), rows):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", row)[1:-1]]
            assert cells[0].split(" \\*")[0] == aid and cells[1] == p.pid
            assert (cells[2], cells[3]) == bank_rows[p.pid]


def test_key_checks_itself():
    sections, assignments = module0()
    key = asg.render_key(0, BOOK_TITLE, assignments, "summary", json.loads(BANK_KEY.read_text()), sections)
    code = cell_text(next(c for c in key["cells"] if c["id"] == "check-the-key-cell"))
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert re.fullmatch(r"All \d+ checks passed\.\n", out.stdout), out.stderr
    broken = code.replace('("A 0.4.2.0",', '("A 0.4.2.1",', 1)
    assert subprocess.run([sys.executable, "-c", broken], capture_output=True, text=True).returncode != 0


# ---- make_assignments.py ---------------------------------------------------

def notebooks_copy(tmp_path):
    """A notebooks/ folder with Module 0's book, bank and key (and nothing generated)."""
    folder = tmp_path / "notebooks"
    folder.mkdir(parents=True)
    for name in ("00_vectors_and_inner_product.ipynb", "part_0_problem_bank.ipynb", "part_0_problem_bank_teacher_key.ipynb"):
        shutil.copy(ROOT / "notebooks" / name, folder / name)
    return folder


def make(folder, *args, hash_seed="0"):
    env = dict(os.environ, PYTHONHASHSEED=hash_seed)
    return subprocess.run([sys.executable, str(TOOLS / "make_assignments.py"), "--notebooks", str(folder), *args],
                          cwd=TOOLS, capture_output=True, text=True, env=env)


def test_check_passes_on_fresh_output(tmp_path):
    folder = notebooks_copy(tmp_path)
    assert make(folder).returncode == 0
    assert (folder / "part_0_worksheet_assignments.ipynb").exists()
    assert (folder / "part_0_worksheet_assignments_teacher_key.ipynb").exists()
    result = make(folder, "--check")
    assert result.returncode == 0, result.stderr
    assert "assignments: 27 assignments in 1 module, 318 problems drawn" in result.stdout


def test_check_fails_on_edit(tmp_path):
    folder = notebooks_copy(tmp_path)
    make(folder)
    path = folder / "part_0_worksheet_assignments.ipynb"
    nb = json.loads(path.read_text())
    cell = next(c for c in nb["cells"] if c["id"] == "a-0-4-2-6")
    cell["source"] = ["#### A 0.4.2.6\n", "\n", "A problem someone typed in by hand."]
    path.write_text(json.dumps(nb, indent=1))
    result = make(folder, "--check")
    assert result.returncode == 1
    assert "part_0_worksheet_assignments.ipynb: cell a-0-4-2-6" in result.stderr


def test_check_fails_on_missing_file(tmp_path):
    folder = notebooks_copy(tmp_path)
    make(folder)
    (folder / "part_0_worksheet_assignments_teacher_key.ipynb").unlink()
    result = make(folder, "--check")
    assert result.returncode == 1
    assert "part_0_worksheet_assignments_teacher_key.ipynb is missing" in result.stderr


def test_check_fails_on_a_late_section(tmp_path):
    # a key row that says it also uses a later section makes the assignment that holds it too early
    folder = notebooks_copy(tmp_path)
    make(folder)
    key = folder / "part_0_problem_bank_teacher_key.ipynb"
    key.write_text(key.read_text().replace("| P 0.0.0.0 | 2 snails and 7 plants. |  |", "| P 0.0.0.0 | 2 snails and 7 plants. | Also uses: 0.6.0. |"))
    result = make(folder, "--check")
    assert result.returncode == 1
    assert "A 0.0.0.0 (P 0.0.0.0) needs section 0.6.0, which comes after its assignment, 0.0.0" in result.stderr


def test_hash_seed_independent(tmp_path):
    outputs = []
    for seed in ("1", "2"):
        folder = notebooks_copy(tmp_path / seed)
        summary = make(folder, "--print-summary", hash_seed=seed).stdout
        make(folder, hash_seed=seed)
        files = [(folder / name).read_bytes() for name in ("part_0_worksheet_assignments.ipynb", "part_0_worksheet_assignments_teacher_key.ipynb")]
        outputs.append((summary, files))
    assert outputs[0][0].startswith("Module 0: 27 assignments")
    assert outputs[0] == outputs[1]


# ---- The other tools agree with the generator --------------------------------

def course_copy(tmp_path):
    """A throwaway course: the tools, every notebook and course.toml, nothing generated."""
    shutil.copytree(TOOLS, tmp_path / "tools", ignore=shutil.ignore_patterns("tests", "__pycache__"))
    (tmp_path / "notebooks").mkdir()
    for path in (ROOT / "notebooks").glob("*.ipynb"):
        if "worksheet_assignments" not in path.name:
            shutil.copy(path, tmp_path / "notebooks" / path.name)
    shutil.copy(ROOT / "course.toml", tmp_path / "course.toml")
    return tmp_path


def run_tool(course, *args):
    return subprocess.run([sys.executable, *args], cwd=course / "tools", capture_output=True, text=True)


def generated(course):
    return {p.name: p.read_bytes() for p in sorted((course / "notebooks").glob("part_*_worksheet_assignments*.ipynb"))}


def test_tools_agree_after_generation(tmp_path):
    course = course_copy(tmp_path)
    assert run_tool(course, "make_assignments.py").returncode == 0
    before = generated(course)
    modules = sorted(p.name for p in (ROOT / "notebooks").glob("part_*_problem_bank.ipynb"))
    names = [n for m in modules for n in (m.replace("problem_bank", "worksheet_assignments"), m.replace("problem_bank.ipynb", "worksheet_assignments_teacher_key.ipynb"))]
    assert sorted(before) == sorted(names)
    check = run_tool(course, "sync_setup.py", "--check")
    assert check.returncode == 0, check.stderr
    assert run_tool(course, "sync_setup.py").returncode == 0
    assert run_tool(course, "check_clean.py", "--fix").returncode == 0
    fix = ("import copyright\n"
           f"for name in {names!r}:\n"
           "    rel = 'notebooks/' + name\n"
           "    assert copyright.problem(rel, 'notebook') is None, (name, copyright.problem(rel, 'notebook'))\n"
           "    copyright.fix(rel, 'notebook')\n")
    result = run_tool(course, "-c", fix)
    assert result.returncode == 0, result.stderr
    assert generated(course) == before
    again = run_tool(course, "make_assignments.py", "--check")
    assert again.returncode == 0, again.stderr


def test_skip_link_in_the_generated_assignments(tmp_path):
    course = course_copy(tmp_path)
    run_tool(course, "make_assignments.py")
    cells = json.loads((course / "notebooks/part_0_worksheet_assignments.ipynb").read_text())["cells"]
    ids = [c["id"] for c in cells]
    assert ids[ids.index("imports") + 1:ids.index("imports") + 3] == ["start", "how-to"]
    top = "".join(next(c for c in cells if c["id"] == "nav-top")["source"])
    assert 'href="#start">Skip the setup: jump to' in top and "How to use these assignments" in top
    assert "skip" not in "".join(next(c for c in cells if c["id"] == "nav-bottom")["source"]).lower()


def test_strip_names_the_assignments(tmp_path):
    course = course_copy(tmp_path)
    run_tool(course, "make_assignments.py")
    nb = json.loads((course / "notebooks/part_0_worksheet_assignments.ipynb").read_text())
    strip = "".join(next(c for c in nb["cells"] if c["id"] == "nav-top")["source"])
    assert 'title="The book for these worksheet assignments: Module 0: ' in strip
    assert "00_vectors_and_inner_product.ipynb" in strip


def test_colab_zip_has_the_assignments_and_no_keys(tmp_path):
    course = course_copy(tmp_path)
    run_tool(course, "make_assignments.py")
    result = run_tool(course, "bundle_colab.py")
    assert result.returncode == 0, result.stderr
    with zipfile.ZipFile(course / "dist/colab/admath-notebooks.zip") as z:
        names = z.namelist()
    assert "part_0_worksheet_assignments.ipynb" in names
    assert "part_0_problem_bank.ipynb" in names
    assert not [n for n in names if "teacher" in n]


def test_how_to_explains_every_star():
    # a "Beyond the coins" problem gets one more star, up to three: the how-to says why
    sections, assignments = module0()
    nb = asg.render_assignments(0, BOOK_TITLE, assignments, json.loads(BANK.read_text()), sections)
    how_to = cell_text(next(c for c in nb["cells"] if c["id"] == "how-to"))
    assert "Beyond the coins" in how_to and "one more star" in how_to
