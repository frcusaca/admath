# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Each check must fail when it should. Synthetic notebooks in a temp folder."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent.parent
ROOT = TOOLS.parent


def notebook(*cells):
    out = []
    for kind, source in cells:
        cell = {"cell_type": kind, "id": f"c{len(out)}", "metadata": {}, "source": source}
        if kind == "code":
            cell["outputs"] = []
            cell["execution_count"] = None
        out.append(cell)
    return {"cells": out, "metadata": {}, "nbformat": 4, "nbformat_minor": 5}


@pytest.fixture
def course(tmp_path):
    """A throwaway copy of the tools with its own notebooks/ and course.toml."""
    shutil.copytree(TOOLS, tmp_path / "tools", ignore=shutil.ignore_patterns("tests", "__pycache__"))
    (tmp_path / "notebooks").mkdir()
    (tmp_path / "course.toml").write_text(
        '[repository]\nurl = "https://github.com/CHANGE-ME/example"\nref = "main"\n'
    )
    return tmp_path


def write(course, name, nb):
    (course / "notebooks" / name).write_text(json.dumps(nb, indent=1))


def run(course, script, *args):
    return subprocess.run(
        [sys.executable, str(course / "tools" / script), *args],
        cwd=course, capture_output=True, text=True,
    )


STUDENT = notebook(("markdown", "### Mastery Coins 3.1\n\n#### M 3.1.0\n\none\n\n#### M 3.1.1\n\ntwo"))


def key(*rows):
    return notebook(("markdown", "| Coin | Answer |\n| --- | --- |\n" + "\n".join(f"| {r} | x |" for r in rows)))


class TestCoins:
    def test_passes_when_every_coin_has_one_row(self, course):
        write(course, "03_lesson.ipynb", STUDENT)
        write(course, "03_teacher_guide.ipynb", key("M 3.1.0", "M 3.1.1"))
        assert run(course, "check_coins.py").returncode == 0

    @pytest.mark.parametrize(
        "rows, message",
        [
            (("M 3.1.0",), "no answer-key row for M 3.1.1"),
            (("M 3.1.0", "M 3.1.1", "M 3.1.2"), "M 3.1.2, which"),
            (("M 3.1.0", "M 3.1.1", "M 3.1.1"), "M 3.1.1 has 2 answer-key rows"),
            (("m3.1.1", "M 3.1.0", "M 3.1.1"), "old coin id m3.1.1"),
        ],
    )
    def test_fails_on_mismatch(self, course, rows, message):
        write(course, "03_lesson.ipynb", STUDENT)
        write(course, "03_teacher_guide.ipynb", key(*rows))
        result = run(course, "check_coins.py")
        assert result.returncode == 1
        assert message in result.stderr

    def test_fails_on_duplicate_or_wrong_module_in_student(self, course):
        write(course, "03_lesson.ipynb", notebook(("markdown", "#### M 3.1.0\n\na\n\n#### M 3.1.0\n\nb\n\n#### M 2.1.0\n\nc")))
        write(course, "03_teacher_guide.ipynb", key("M 3.1.0", "M 2.1.0"))
        result = run(course, "check_coins.py")
        assert "defined 2 times" in result.stderr
        assert "belongs to module 2" in result.stderr

    def test_fails_on_old_id_or_bad_layout(self, course):
        write(course, "03_lesson.ipynb", notebook(("markdown", "#### M 3.1.0\nno blank line\n\n- **m3.1.2** old")))
        write(course, "03_teacher_guide.ipynb", key("M 3.1.0"))
        result = run(course, "check_coins.py")
        assert "M 3.1.0 must be a level-4 heading" in result.stderr
        assert "old coin id m3.1.2" in result.stderr

    def test_coins_in_a_part_count_from_0_in_order(self, course):
        write(course, "03_lesson.ipynb", notebook(("markdown", "#### M 3.1.1\n\na\n\n#### M 3.1.2\n\nb")))
        write(course, "03_teacher_guide.ipynb", key("M 3.1.1", "M 3.1.2"))
        result = run(course, "check_coins.py")
        assert result.returncode == 1
        assert "M 3.1.1 should be M 3.1.0" in result.stderr

    def test_template_parts_need_a_cell_per_coin(self, course):
        write(course, "00_lesson.ipynb", notebook(
            ("markdown", "#### M 0.0.0\n\none"), ("code", "print(___)"),
            ("markdown", "#### M 0.0.1\n\n**(on paper)** two"),
            ("markdown", "#### M 0.0.2\n\nthree\n\n#### M 0.0.3\n\nfour"),
            ("markdown", "#### M 0.0.4\n\nfive"),
        ))
        write(course, "00_teacher_guide.ipynb", key("M 0.0.0", "M 0.0.1", "M 0.0.2", "M 0.0.3", "M 0.0.4"))
        result = run(course, "check_coins.py")
        assert "M 0.0.2, M 0.0.3 share a cell" in result.stderr
        assert "M 0.0.4 needs its own code cell" in result.stderr
        assert "M 0.0.0 needs" not in result.stderr and "M 0.0.1 needs" not in result.stderr

    def test_fails_without_a_teacher_guide(self, course):
        write(course, "03_lesson.ipynb", STUDENT)
        assert "no teacher guide" in run(course, "check_coins.py").stderr


class TestYourTurn:
    def test_passes_with_workspaces_and_safe_guarded_cells(self, course):
        write(course, "03_lesson.ipynb", notebook(
            ("markdown", "**Your turn.** Change it."),
            ("code", "%%your_turn 3.1.0\nb = 2\nprint(b)"),
            ("markdown", "## Your turn: name it"),
            ("code", "x = 1"),
            ("code", "print(x)"),
        ))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 0, result.stderr
        assert "1 %%your_turn cells" in result.stdout

    def test_fails_without_a_workspace(self, course):
        write(course, "03_lesson.ipynb", notebook(("markdown", "**Your turn.** Try three."), ("markdown", "## Part 2")))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 1
        assert "needs its own code cell" in result.stderr

    @pytest.mark.parametrize("line, message", [
        ("%%your_turn", "needs a name"),
        ("%%your_turn 3.1", "needs a name"),
        ("%%your_turn 4.1.1", "belongs in Module 4"),
    ])
    def test_fails_on_a_bad_name(self, course, line, message):
        write(course, "03_lesson.ipynb", notebook(("code", line + "\nb = 1")))
        result = run(course, "check_your_turn.py")
        assert message in result.stderr

    def test_fails_on_a_repeated_name(self, course):
        write(course, "03_lesson.ipynb", notebook(("code", "%%your_turn \"3.1.0\"\nb = 1"), ("code", "%%your_turn 3.1.0\nc = 1")))
        assert "used 2 times" in run(course, "check_your_turn.py").stderr

    def test_fails_when_run_all_would_hit_a_name_error(self, course):
        write(course, "03_lesson.ipynb", notebook(("code", "%%your_turn 3.1.0\nb = 1"), ("code", "print(b)")))
        assert "`b` is made only in %%your_turn 3.1.0" in run(course, "check_your_turn.py").stderr

    def test_a_name_made_elsewhere_too_is_fine(self, course):
        write(course, "03_lesson.ipynb", notebook(
            ("code", "b = 0"), ("code", "%%your_turn 3.1.0\nb = 1"), ("code", "print(b)"),
            ("code", "%%your_turn 3.1.1\nc = 1"), ("code", "c = 5\nprint(c)"),
        ))
        assert run(course, "check_your_turn.py").returncode == 0

    def test_exercises_in_a_part_count_from_0_in_order(self, course):
        write(course, "03_lesson.ipynb", notebook(("code", "%%your_turn 3.1.0\nb = 1"), ("code", "%%your_turn 3.1.2\nc = 1")))
        assert "3.1.2 should be 3.1.1" in run(course, "check_your_turn.py").stderr

    def test_a_blank_only_in_an_exercise(self, course):
        write(course, "03_lesson.ipynb", notebook(
            ("markdown", "**Your turn.** Fill it in."), ("code", 'print("3 * 5 is", ___)'),
            ("markdown", "**Try it.** One line."), ("code", "print(___)"),
            ("markdown", "#### M 3.1.0\n\nA coin."), ("code", "x = ___"),
            ("code", "%%your_turn 3.1.0\ny = ___"),
            ("code", 'print("a string with ___ is fine")'),
        ))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 0, result.stderr

    def test_guess_first_cells(self, course):
        write(course, "03_lesson.ipynb", notebook(
            ("code", "a = 1"),
            ("markdown", "Guess, then run."), ("code", "%%guess_first\nb = 2 * a\nprint(b)"),
            ("code", "print(a)"),
        ))
        assert run(course, "check_your_turn.py").returncode == 0
        write(course, "03_lesson.ipynb", notebook(
            ("markdown", "**Try it.** Guess."), ("code", "%%guess_first\nprint(___)"),
            ("code", "x = 1\n%%guess_first\nprint(x)"),
        ))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 1
        assert "a %%guess_first cell is an example" in result.stderr
        assert "only as the cell's first line" in result.stderr

    @pytest.mark.parametrize("later", [
        "print(b)",                                   # a plain cell
        "%%guess_first\nprint(b + 1)",               # another %%guess_first cell
        "%guess_first b * 2",                         # a %guess_first line
        "b += 1",                                     # an augmented assignment reads first
        "c = b\nb = 5",                              # read before this cell sets it
        "def twice():\n    return 2 * b",            # read inside a function
        "rows = [b * i for i in range(3)]",           # read inside a comprehension
        "for i in range(3):\n    print(i * b)",      # read inside a loop
        "%%your_turn 3.1.0\nprint(b)",               # an exercise
    ])
    def test_fails_when_a_later_cell_uses_a_guess_first_name(self, course, later):
        write(course, "03_lesson.ipynb", notebook(
            ("code", "%%guess_first\nb = 2\nprint(b)"),
            ("code", later),
        ))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 1, result.stdout
        assert "uses `b`, made in the %%guess_first cell c0" in result.stderr

    @pytest.mark.parametrize("name, made", [
        ("double", "double = lambda x: 2 * x"),
        ("i", "for i in range(3):\n    pass"),
        ("twice", "def twice(x):\n    return 2 * x"),
        ("Robot", "class Robot:\n    pass"),
        ("m", "import math as m"),
        ("total", "total = 0\ntotal += 1"),
    ])
    def test_every_kind_of_name_a_guess_first_cell_makes(self, course, name, made):
        write(course, "03_lesson.ipynb", notebook(("code", "%%guess_first\n" + made), ("code", f"print({name})")))
        assert f"uses `{name}`" in run(course, "check_your_turn.py").stderr

    def test_guess_first_names_set_again_or_kept_inside_are_fine(self, course):
        write(course, "03_lesson.ipynb", notebook(
            ("code", "import numpy as np\na = np.array([1, 2])"),      # a plain cell, like the setup cell
            ("code", "%%guess_first\nimport numpy as np\nb = 2 * a\nprint(b)"),   # reads a plain cell's names
            ("code", "b = 7\nprint(b + 1)"),          # this cell sets b first
            ("code", "print(b, np.sum(a))"),          # b is the plain cell's now; np was imported by a plain cell
            ("code", "%%guess_first\nc = 1"),
            ("code", "c = 3"),                        # a plain cell sets c again
            ("code", "%%guess_first\nprint(c)"),      # a guess cell may read it
            ("code", "%%guess_first\nd = 1"),
            ("code", "def f(d):\n    return d + 1\nprint([d for d in range(3)])\n# print(d)"),  # its own d, and a comment
        ))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 0, result.stderr

    def test_fails_on_a_blank_in_an_example(self, course):
        write(course, "03_lesson.ipynb", notebook(("markdown", "An example."), ("code", "print(___)")))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 1
        assert "has a blank ___ but is not an exercise" in result.stderr


    def test_check_yourself_ids_pass_when_labels_and_lines_agree(self, course):
        write(course, "03_lesson.ipynb", notebook(
            ("markdown", "## Part 3.1: One\n\n**Check yourself $[3, 1, 0]$.** What is 2 + 2?"),
            ("code", "Check_Yourself = [3, 1, 0]\nmy_answer = ___"),
            ("markdown", "**Check yourself $[3, 1, 1]$.** And 3 + 3?"),
            ("code", "Check_Yourself = [3, 1, 1]\nmy_answer = ___"),
            ("markdown", "## Check yourself\n\n**Check yourself $[3, 1, 2]$.** Back to Part 3.1."),
            ("code", "Check_Yourself = [3, 1, 2]   # the part it checks\nmy_answer = ___"),
        ))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 0, result.stderr

    def test_the_warm_up_opens_part_0s_check_yourself_ids(self, course):
        write(course, "03_lesson.ipynb", notebook(
            ("markdown", "## Warm-up: same skills, new numbers\n\n**Check yourself $[3, 0, 0]$.** What is 2 + 2?"),
            ("code", "Check_Yourself = [3, 0, 0]\nmy_answer = ___"),
            ("markdown", "## Part 3.0: Zero\n\n**Check yourself $[3, 0, 1]$.** And 3 + 3?"),
            ("code", "Check_Yourself = [3, 0, 1]\nmy_answer = ___"),
        ))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 0, result.stderr

    @pytest.mark.parametrize("cells, message", [
        ((("markdown", "## Warm-up: same skills\n\n**Check yourself $[3, 1, 0]$.** Q?"), ("code", "Check_Yourself = [3, 1, 0]")),
         "sits in the warm-up, which opens Part 3.0; its id needs 0 in the middle"),
        ((("markdown", "## Warm-up: same skills\n\n**Check yourself $[3, 0, 0]$.** Q?"), ("code", "Check_Yourself = [3, 0, 0]"),
          ("markdown", "## Part 3.0: Zero\n\n**Check yourself $[3, 0, 0]$.** Q?"), ("code", "Check_Yourself = [3, 0, 0]")),
         "is used twice"),
        ((("markdown", "## Part 3.1: One\n\n**Check yourself $[3, 1, 0]$.** Q?"), ("code", "Check_Yourself = [3, 1, 1]")),
         "needs a code cell right after it that starts with Check_Yourself = [3, 1, 0]"),
        ((("markdown", "## Part 3.1: One\n\n**Check yourself $[3, 1, 1]$.** Q?"), ("code", "Check_Yourself = [3, 1, 1]")),
         "should be [3, 1, 0]"),
        ((("markdown", "## Part 3.2: Two\n\n**Check yourself $[3, 1, 0]$.** Q?"), ("code", "Check_Yourself = [3, 1, 0]")),
         "its id needs 2 in the middle"),
        ((("markdown", "**Check yourself $[4, 1, 0]$.** Q?"), ("code", "Check_Yourself = [4, 1, 0]")),
         "belongs in Module 4"),
        ((("markdown", "Just text."), ("code", "Check_Yourself = [3, 1, 0]")),
         "has a Check_Yourself line but no"),
    ])
    def test_check_yourself_ids_fail_when_they_should(self, course, cells, message):
        write(course, "03_lesson.ipynb", notebook(*cells))
        result = run(course, "check_your_turn.py")
        assert result.returncode == 1
        assert message in result.stderr


class TestActive:
    def test_reports_a_long_reading_run_and_strict_fails(self, course):
        write(course, "01_lesson.ipynb", notebook(
            ("markdown", "One.\n\nTwo.\n\n## A heading\n\nThree.\n\nFour."),
            ("code", "x = 1"),
            ("markdown", "One.\n\n**Try it.** Go.\n\nTwo.\n\nThree.\n\n---\n\n$$x$$"),
        ))
        result = run(course, "check_active.py")
        assert result.returncode == 0
        assert "1 reading runs longer than 3 paragraphs (4 at c0)" in result.stdout
        assert run(course, "check_active.py", "--strict").returncode == 1

    def test_the_deep_end_and_other_modules_are_not_counted(self, course):
        write(course, "01_lesson.ipynb", notebook(("markdown", "# The Deep End\n\na\n\nb\n\nc\n\nd\n\ne")))
        write(course, "05_lesson.ipynb", notebook(("markdown", "a\n\nb\n\nc\n\nd\n\ne")))
        result = run(course, "check_active.py", "--strict")
        assert result.returncode == 0, result.stderr

    def test_prints_need_labels_from_three_on(self, course, monkeypatch):
        write(course, "01_lesson.ipynb", notebook(
            ("code", "print(1)\nprint(2)"),
            ("code", 'print("a is", 1)\nprint(f"b is {2}")\nprint("c is", 3)'),
            ("code", 'print("a is", 1)\nprint(2)\nprint("c is", 3)'),
        ))
        result = run(course, "check_active.py")
        assert "cell c2 has 3 prints, 1 without a label" in result.stdout + result.stderr
        assert "c0" not in result.stdout + result.stderr and "c1 has" not in result.stdout + result.stderr

    def test_unlabeled_prints_fail_in_module_2(self, course):
        write(course, "02_lesson.ipynb", notebook(("code", "print(1)\nprint(2)\nprint(3)")))
        result = run(course, "check_active.py")
        assert result.returncode == 1
        assert "cell c0 has 3 prints, 3 without a label" in result.stderr

    def test_prints_are_checked_beyond_the_reading_modules(self, course):
        write(course, "03_lesson.ipynb", notebook(("code", "print(1)\nprint(2)\nprint(3)")))
        write(course, "04_lesson.ipynb", notebook(("code", "print(1)\nprint(2)\nprint(3)")))
        result = run(course, "check_active.py")
        assert result.returncode == 1
        assert "03_lesson.ipynb: cell c0 has 3 prints, 3 without a label" in result.stderr
        assert "warning: 04_lesson.ipynb: cell c0 has 3 prints" in result.stdout


class TestClean:
    def test_fails_on_outputs_and_fix_removes_them(self, course):
        nb = notebook(("code", "print(1)"))
        nb["cells"][0]["outputs"] = [{"output_type": "stream", "name": "stdout", "text": "1\n"}]
        nb["cells"][0]["execution_count"] = 1
        write(course, "01_x.ipynb", nb)
        assert run(course, "check_clean.py").returncode == 1
        assert run(course, "check_clean.py", "--fix").returncode == 0
        assert run(course, "check_clean.py").returncode == 0


class TestRunNotebooks:
    def test_fails_on_an_error(self, course):
        write(course, "01_x.ipynb", notebook(("code", "1 / 0")))
        result = run(course, "run_notebooks.py")
        assert result.returncode == 1
        assert "ZeroDivisionError" in result.stderr

    def test_teacher_guide_must_print_the_key_line(self, course):
        write(course, "01_teacher_guide.ipynb", notebook(("markdown", "## Check the key"), ("code", "print('oops')")))
        result = run(course, "run_notebooks.py")
        assert result.returncode == 1
        assert "did not print" in result.stderr

    def test_teacher_guide_passes_with_the_key_line(self, course):
        write(course, "01_teacher_guide.ipynb", notebook(("markdown", "## Check the key"), ("code", "print('All 3 checks passed.')")))
        assert run(course, "run_notebooks.py").returncode == 0

    def test_figures_reach_the_notebook_even_with_mplbackend_agg(self, course):
        # `make` exports MPLBACKEND=Agg; the kernel must still use the inline backend.
        write(course, "01_x.ipynb", notebook(("code", "import matplotlib.pyplot as plt\nplt.plot([0, 1])\nplt.show()")))
        out = course / "executed"
        result = subprocess.run(
            [sys.executable, str(course / "tools" / "run_notebooks.py"), "--write", str(out)],
            cwd=course, capture_output=True, text=True, env={**os.environ, "MPLBACKEND": "Agg"},
        )
        assert result.returncode == 0, result.stderr
        executed = (out / "01_x.ipynb").read_text()
        assert "image/png" in executed
        assert "non-interactive" not in executed


    def test_no_progress_bars_or_tqdm_warnings_reach_the_notebook(self, course):
        code = "from tqdm.auto import tqdm\nfor i in tqdm(range(3), desc='2D'):\n    pass\nprint('done')"
        write(course, "01_x.ipynb", notebook(("code", code)))
        out = course / "executed"
        result = run(course, "run_notebooks.py", "--write", str(out))
        assert result.returncode == 0, result.stderr
        outputs = json.loads((out / "01_x.ipynb").read_text())["cells"][0]["outputs"]
        assert [(o["name"], "".join(o["text"])) for o in outputs] == [("stdout", "done\n")]


class TestSyncSetup:
    @staticmethod
    def chapter(title):
        return notebook(
            ("markdown", f"# {title}\n\nIntro."),
            ("markdown", "**Setup.** old"),
            ("code", "%%writefile vecdraw.py\nx = 1"),
            ("code", "import vecdraw"),
            ("markdown", "<small>Copyright</small>"),
        )

    def test_check_reports_drift_and_sync_fixes_it(self, course):
        write(course, "01_x.ipynb", self.chapter("Notebook 1: X"))
        assert run(course, "sync_setup.py", "--check").returncode == 1
        assert run(course, "sync_setup.py").returncode == 0
        assert run(course, "sync_setup.py", "--check").returncode == 0
        nb = json.loads((course / "notebooks" / "01_x.ipynb").read_text())
        ids = [c["id"] for c in nb["cells"]]
        assert ids[1] == "nav-top" and ids[-2] == "nav-bottom"
        setup = "".join(nb["cells"][3]["source"])
        assert "CHANGE-ME" in setup and "#subdirectory=python" in setup
        assert "".join(nb["cells"][4]["source"]) == "import vecdraw"

    def test_navigation_links_neighbors_in_new_tabs(self, course):
        for n in range(3):
            write(course, f"0{n}_x.ipynb", self.chapter(f"Notebook {n}: Title <{n}>"))
        assert run(course, "sync_setup.py").returncode == 0
        strips = {}
        for n in range(3):
            nb = json.loads((course / "notebooks" / f"0{n}_x.ipynb").read_text())
            top, bottom = ("".join(c["source"]) for c in nb["cells"] if c["id"] in ("nav-top", "nav-bottom"))
            assert top.count('class="run-all"') == 1 and "Restart session and run all" in top
            assert top.split("\n<p class=\"run-all\">")[0] == bottom      # the strip, then the run-all line
            strips[n] = bottom
        assert "&lt;&lt;" not in strips[0] and "01_x.ipynb" in strips[0]
        assert "00_x.ipynb" in strips[1] and "02_x.ipynb" in strips[1]
        assert "&gt;&gt;" not in strips[2]
        assert strips[1].count('target="_blank" rel="noopener"') == 2
        assert "Title &lt;0&gt;" in strips[1]          # titles are escaped
        # running again changes nothing (no duplicate strips)
        assert run(course, "sync_setup.py").stdout.count("updated") == 0
        nb = json.loads((course / "notebooks" / "01_x.ipynb").read_text())
        assert [c["id"] for c in nb["cells"]].count("nav-top") == 1

    def test_skip_link_and_anchor(self, course):
        nb = self.chapter("Notebook 1: X")
        nb["cells"].insert(4, {"cell_type": "markdown", "id": "w", "metadata": {}, "source": ["## Warm-up: same skills\n\nGo."]})
        write(course, "01_x.ipynb", nb)
        assert run(course, "sync_setup.py").returncode == 0
        assert run(course, "sync_setup.py", "--check").returncode == 0
        cells = json.loads((course / "notebooks" / "01_x.ipynb").read_text())["cells"]
        ids = [c["id"] for c in cells]
        assert ids.index("start") + 1 == ids.index("w")                 # the anchor sits right before the first section
        assert "".join(cells[ids.index("start")]["source"]) == '<a id="start"></a>'
        top = "".join(cells[ids.index("nav-top")]["source"])
        assert 'href="#start">Skip the setup: jump to the Warm-up</a>' in top
        assert "skip" not in "".join(cells[ids.index("nav-bottom")]["source"]).lower()
        # a renamed first section: the check fails until sync-setup rewrites the line
        cells[ids.index("w")]["source"] = ["## Part 1.0: Other\n\nGo."]
        write(course, "01_x.ipynb", {"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 5})
        assert run(course, "sync_setup.py", "--check").returncode == 1
        assert run(course, "sync_setup.py").returncode == 0
        top = "".join(next(c for c in json.loads((course / "notebooks" / "01_x.ipynb").read_text())["cells"] if c["id"] == "nav-top")["source"])
        assert "jump to Part 1.0</a>" in top and top.count("skip-setup") == 1
        # a deleted anchor cell is caught too
        cells = [c for c in json.loads((course / "notebooks" / "01_x.ipynb").read_text())["cells"] if c["id"] != "start"]
        write(course, "01_x.ipynb", {"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 5})
        assert run(course, "sync_setup.py", "--check").returncode == 1


class TestHintsToFootnotes:
    def test_hint_becomes_a_numbered_footnote(self):
        sys.path.insert(0, str(TOOLS))
        from stage_site import hints_to_footnotes

        src = 'Two <span title="One &amp; two." style="x">pizza orders</span> and <span title="B">b</span>.'
        out = hints_to_footnotes(src, "hint3")
        assert out.startswith("Two pizza orders[^hint3-1] and b[^hint3-2].")
        assert "[^hint3-1]: One & two.\n[^hint3-2]: B" in out
        assert hints_to_footnotes("no hints here", "hint0") == "no hints here"

    def test_a_repeated_note_points_back_at_its_first_footnote(self):
        # Module 3 repeats one hint in every part; pandoc would copy it as a new
        # footnote each time (user 2026-11-24: "too many footnotes saying same thing").
        sys.path.insert(0, str(TOOLS))
        from stage_site import hints_to_footnotes

        seen = {}
        first = hints_to_footnotes('A <span title="Same." style="x">move</span>.', "hint1", seen)
        other = hints_to_footnotes('B <span title="Other." style="x">b</span>.', "hint2", seen)
        again = hints_to_footnotes('C <span title="Same." style="x">move</span>.', "hint5", seen)
        assert first.startswith("A move[^hint1-1].") and other.startswith("B b[^hint2-1].")
        assert seen == {"Same.": 1, "Other.": 2}
        assert "[^" not in again                                   # no new footnote
        assert '<a href="#fn1" class="footnote-ref"' in again       # the site: footnote 1, with its popup
        assert "\\footnotemark[1]" in again                          # the PDF: the same mark


class TestBigMath:
    def test_a_big_math_box_becomes_a_fenced_div(self):
        sys.path.insert(0, str(TOOLS))
        from stage_site import big_math_to_divs

        box = '<div class="big-math" style="font-size: 300%; text-align: center">\n\n$M_{2\\cdot}$\n\n</div>'
        out = big_math_to_divs("Look.\n\n" + box + "\n\nSee?")
        assert "::: {.big-math}\n$M_{2\\cdot}$\n:::" in out and "<div" not in out
        assert big_math_to_divs("plain") == "plain"


class TestRememberToCallouts:
    BOX = ('<div class="remember" style="background-color: #FF69B4; color: #3B3B00">\n\n'
           "**Remember...** In math $m_{1,1}$, in Python `M[0, 0]`.\n\n</div>")

    def test_a_box_becomes_a_callout_titled_remember(self):
        sys.path.insert(0, str(TOOLS))
        from stage_site import remember_to_callouts

        out = remember_to_callouts("Before.\n\n" + self.BOX + "\n\nAfter.")
        assert '::: {.callout-important .remember title="Remember..."}\nIn math $m_{1,1}$, in Python `M[0, 0]`.\n:::' in out
        assert "<div" not in out and "</div>" not in out and "**Remember...**" not in out
        assert out.startswith("Before.\n\n::: ") and out.endswith(":::\n\nAfter.\n")
        assert remember_to_callouts("no box here") == "no box here"
        other = '<div style="color: red">\n\n**Remember...** not a box\n\n</div>'
        assert remember_to_callouts(other) == other           # only class="remember" is a box

    def test_the_staged_copy_gets_the_callout(self, course, tmp_path):
        nb = TestStageOne.lesson(1)
        nb["cells"][2]["source"] = self.BOX
        write(course, "01_y.ipynb", nb)
        source = course / "notebooks" / "01_y.ipynb"
        result = run(course, "stage_site.py", "--notebook", str(source), "--into", str(tmp_path / "out"))
        assert result.returncode == 0, result.stderr
        staged = json.loads((tmp_path / "out" / "01_y.ipynb").read_text())
        assert "".join(staged["cells"][2]["source"]).startswith('::: {.callout-important .remember title="Remember..."}')
        assert "".join(json.loads(source.read_text())["cells"][2]["source"]) == self.BOX   # source untouched


class TestStageOne:
    """stage_site.py --notebook: one executed site copy, for the live preview."""

    @staticmethod
    def lesson(n):
        nb = notebook(
            ("markdown", f"# Module {n}: Title"),
            ("markdown", "old strip"),
            ("markdown", 'A <span title="The note." style="x">hint</span>.'),
            ("code", "print(6 * 7)"),
            ("markdown", "old strip"),
            ("markdown", "<small>Copyright</small>"),
        )
        nb["cells"][1]["id"], nb["cells"][4]["id"] = "nav-top", "nav-bottom"
        return nb

    def test_executes_and_rewrites_one_notebook(self, course, tmp_path):
        write(course, "00_x.ipynb", self.lesson(0))
        lesson = self.lesson(1)
        lesson["cells"][1]["source"] = 'old strip\n<p class="run-all"><small>Before you read ...</small></p>'
        write(course, "01_y.ipynb", lesson)
        source = course / "notebooks" / "01_y.ipynb"
        before = source.read_bytes()
        result = run(course, "stage_site.py", "--notebook", str(source), "--into", str(tmp_path / "out"))
        assert result.returncode == 0, result.stderr
        assert source.read_bytes() == before
        assert not (tmp_path / "out" / "00_x.ipynb").exists()      # only the one asked for
        nb = json.loads((tmp_path / "out" / "01_y.ipynb").read_text())
        cells = ["".join(c["source"]) for c in nb["cells"]]
        assert 'href="00_x.html"' in cells[1] and cells[1] == cells[4]
        assert "run-all" not in cells[1]                           # the site has nothing to run
        assert cells[2].startswith("A hint[^hint2-1].")
        assert "".join(nb["cells"][3]["outputs"][0]["text"]) == "42\n"

    def test_refuses_to_write_into_the_sources(self, course):
        write(course, "00_x.ipynb", self.lesson(0))
        source = str(course / "notebooks" / "00_x.ipynb")
        result = run(course, "stage_site.py", "--notebook", source, "--into", str(course / "notebooks"))
        assert result.returncode != 0 and "refusing" in result.stderr
        assert run(course, "stage_site.py", "--notebook", source).returncode != 0


class TestLatex:
    def test_fails_on_bad_math_and_stray_dollar(self, course):
        write(course, "01_x.ipynb", notebook(("markdown", "good $\\langle a, b \\rangle$ and bad $\\frac{1}{$ and $5")))
        result = subprocess.run(
            ["node", str(ROOT / "tools" / "check_latex.mjs"), str(course / "notebooks" / "01_x.ipynb")],
            cwd=ROOT, capture_output=True, text=True,
        )
        assert result.returncode == 1
        assert "KATEX ERROR" in result.stdout or "STRAY $" in result.stdout


    def test_fails_on_dot_or_cross_for_multiplication(self, course):
        write(course, "01_x.ipynb", notebook(("markdown", "$2 \\times 3$ is fine in `code · ×` only")))
        result = subprocess.run(
            ["node", str(ROOT / "tools" / "check_latex.mjs"), str(course / "notebooks" / "01_x.ipynb")],
            cwd=ROOT, capture_output=True, text=True,
        )
        assert result.returncode == 1 and result.stdout.count("PRODUCT SIGN") == 1
        write(course, "01_x.ipynb", notebook(("markdown", "$(3)(4) + 2\\mathbf{a}$ and `a · b`")))
        result = subprocess.run(
            ["node", str(ROOT / "tools" / "check_latex.mjs"), str(course / "notebooks" / "01_x.ipynb")],
            cwd=ROOT, capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout


    def test_row_and_column_subscripts_may_use_cdot_and_nothing_else(self, course):
        # docs/conventions.md, Symbols: M_{i\cdot} is row i, M_{\cdot j} column j; i and j a letter or a number.
        write(course, "05_x.ipynb", notebook((
            "markdown",
            "Row $M_{i\\cdot}$, column $M_{\\cdot j}$, row $A_{2\\cdot}$, column $B_{\\cdot 3}$, "
            "column $B_{\\cdot 12}$ and $\\langle A_{i\\cdot}, B_{\\cdot j} \\rangle$.\n\n"
            "$$AB = \\begin{bmatrix} \\langle A_{1\\cdot}, B_{\\cdot 1} \\rangle \\end{bmatrix}$$",
        )))
        result = subprocess.run(
            ["node", str(ROOT / "tools" / "check_latex.mjs"), str(course / "notebooks" / "05_x.ipynb")],
            cwd=ROOT, capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout
        still_wrong = [
            "$a \\cdot b$",                     # multiplication
            "$M_{ij\\cdot}$",                   # two letters
            "$M_{i \\cdot j}$",                 # a dot between, not a placeholder
            "$M_{\\cdot}$",                     # no row or column number
            "$M_{i\\cdot} \\cdot 2$",           # a good subscript next to a bad dot
            "M_{i\\cdot} outside math",         # only inside math
        ]
        write(course, "05_x.ipynb", notebook(*[("markdown", bad) for bad in still_wrong]))
        result = subprocess.run(
            ["node", str(ROOT / "tools" / "check_latex.mjs"), str(course / "notebooks" / "05_x.ipynb")],
            cwd=ROOT, capture_output=True, text=True,
        )
        assert result.returncode == 1
        assert result.stdout.count("PRODUCT SIGN") == len(still_wrong), result.stdout

    def test_a_marked_cell_may_show_product_signs_and_only_that_cell(self, course):
        marker = "<!-- check-latex: product signs shown on purpose -->"
        write(course, "01_x.ipynb", notebook(
            ("markdown", marker + "\nOther books write $\\mathbf{u} \\cdot \\mathbf{v}$ and $\\mathbf{u} \\times \\mathbf{v}$."),
            ("markdown", "But here $3 \\times 4$ is still wrong."),
            ("markdown", "Not first line:\n" + marker + "\n$\\mathbf{u} \\cdot \\mathbf{v}$"),
        ))
        result = subprocess.run(
            ["node", str(ROOT / "tools" / "check_latex.mjs"), str(course / "notebooks" / "01_x.ipynb")],
            cwd=ROOT, capture_output=True, text=True,
        )
        assert result.returncode == 1
        assert result.stdout.count("PRODUCT SIGN") == 2
        assert "1 cell showing product signs on purpose" in result.stdout


class TestLatexHat:
    def test_a_hat_on_a_vector_fails_except_in_a_marked_cell(self, course):
        marker = "<!-- check-latex: hat shown on purpose -->"
        write(course, "01_x.ipynb", notebook(
            ("markdown", marker + "\nOther books write $\\hat{\\mathbf{v}}$ for it."),
            ("markdown", "But here $\\hat{\\mathbf{a}}$ is wrong."),
            ("markdown", "Not first line:\n" + marker + "\n$\\hat{\\mathbf{b}}$"),
            ("markdown", "An estimate $\\hat y$ is fine, and so is $\\mathbf{1}_{\\mathbf{a}}$."),
        ))
        result = subprocess.run(
            ["node", str(ROOT / "tools" / "check_latex.mjs"), str(course / "notebooks" / "01_x.ipynb")],
            cwd=ROOT, capture_output=True, text=True,
        )
        assert result.returncode == 1
        assert result.stdout.count("HAT on a vector") == 2
        assert "1 cell showing a hat on purpose" in result.stdout


class TestQuartoYamlLookalike:
    def test_rule_followed_by_text_is_reported_and_fixed(self, course):
        write(course, "01_x.ipynb", notebook(("markdown", "---\n## Part 1\ntext"), ("markdown", "---\n\n## Part 2")))
        result = run(course, "check_clean.py")
        assert result.returncode == 1 and "cell 0 starts with '---'" in result.stderr
        assert run(course, "check_clean.py", "--fix").returncode == 0
        nb = json.loads((course / "notebooks" / "01_x.ipynb").read_text())
        assert "".join(nb["cells"][0]["source"]) == "---\n\n## Part 1\ntext"
        assert "".join(nb["cells"][1]["source"]) == "---\n\n## Part 2"


class TestCopyright:
    """tools/copyright.py on a throwaway git repository."""

    @pytest.fixture
    def repo(self, course):
        subprocess.run(["git", "init", "-q"], cwd=course, check=True)
        (course / ".gitignore").write_text(
            "# Copyright © 2026-present CAehi.us\n# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0\n__pycache__/\n"
        )
        shutil.copytree(ROOT / "LICENSES", course / "LICENSES")
        (course / "python").mkdir()
        shutil.copy(ROOT / "python" / "LICENSE.md", course / "python" / "LICENSE.md")
        return course

    def test_reports_and_fixes_each_kind_of_file(self, repo):
        files = {
            "a.py": "#!/usr/bin/env python\nprint(1)\n",
            "b.ts": "export const x = 1;\n",
            "c.css": "p { color: red; }\n",
            "d.html": "<!DOCTYPE html>\n<p>hi</p>\n",
            "e.md": "# Title\n",
            "f.qmd": "---\ntitle: x\n---\nBody\n",
            "Makefile": "all:\n\techo hi\n",
            "package.json": '{\n  "name": "x",\n  "description": "y"\n}\n',
        }
        for name, body in files.items():
            (repo / name).write_text(body)
        write(repo, "01_x.ipynb", notebook(("markdown", "# Lesson")))
        result = run(repo, "copyright.py")
        assert result.returncode == 1
        for name in [*files, "notebooks/01_x.ipynb"]:
            assert name in result.stderr, name
        assert run(repo, "copyright.py", "--fix").returncode == 0
        assert run(repo, "copyright.py").returncode == 0

        notice = "Copyright © 2026-present CAehi.us"
        code = "LicenseRef-Prosperity-3.0.0"
        assert (repo / "a.py").read_text().splitlines()[:3] == ["#!/usr/bin/env python", f"# {notice}", f"# SPDX-License-Identifier: {code}"]
        assert (repo / "d.html").read_text().splitlines()[:3] == ["<!DOCTYPE html>", f"<!-- {notice} -->", f"<!-- SPDX-License-Identifier: {code} -->"]
        assert (repo / "f.qmd").read_text().splitlines()[:3] == ["---", f"# {notice}", "# SPDX-License-Identifier: CC-BY-NC-SA-4.0"]
        package = json.loads((repo / "package.json").read_text())
        assert (package["author"], package["license"]) == ("CAehi.us", code)
        nb = json.loads((repo / "notebooks" / "01_x.ipynb").read_text())
        assert nb["metadata"]["copyright"] == notice
        assert notice in "".join(nb["cells"][-1]["source"])
        title = "".join(nb["cells"][0]["source"])
        assert title.startswith("# Lesson\n\n<small>" + notice) and "This whole notebook" in title
        # running --fix again changes nothing
        before = {p: p.read_bytes() for p in repo.rglob("*") if p.is_file() and ".git" not in p.parts}
        run(repo, "copyright.py", "--fix")
        assert before == {p: p.read_bytes() for p in repo.rglob("*") if p.is_file() and ".git" not in p.parts}

    def test_tex_gets_percent_comments_at_the_very_top(self, repo):
        (repo / "a.tex").write_text("\\documentclass{article}\n\\begin{document}x\\end{document}\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1 and "a.tex: no copyright notice comment" in result.stderr
        assert run(repo, "copyright.py", "--fix").returncode == 0
        assert (repo / "a.tex").read_text().splitlines() == [
            "% Copyright © 2026-present CAehi.us",
            "% SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0",
            "\\documentclass{article}",
            "\\begin{document}x\\end{document}",
        ]
        assert run(repo, "copyright.py").returncode == 0

    def test_tables_and_pdfs_in_inputs_are_covered_by_a_folder_notice(self, repo):
        day = repo / "inputs" / "2026" / "11" / "28"
        (day / "research").mkdir(parents=True)
        table = "label\ttitle\n1.1\tA problem\n"
        (day / "research" / "SOURCES.tsv").write_text(table)
        (day / "book.pdf").write_bytes(b"%PDF-1.5\n\xff\xfe binary\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1
        assert result.stderr.count("cannot hold a comment, and no COPYRIGHT.md") == 2
        assert run(repo, "copyright.py", "--fix").returncode == 0
        assert run(repo, "copyright.py").returncode == 0
        # the table and the PDF are untouched; one notice for the day's folder covers both
        assert (day / "research" / "SOURCES.tsv").read_text() == table
        assert (day / "book.pdf").read_bytes() == b"%PDF-1.5\n\xff\xfe binary\n"
        notice = (day / "COPYRIGHT.md").read_text().splitlines()
        assert notice[:2] == [
            "<!-- Copyright © 2026-present CAehi.us -->",
            "<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->",
        ]
        assert not (day / "research" / "COPYRIGHT.md").exists()

    def test_a_vendored_file_keeps_its_own_license_and_is_never_rewritten(self, repo):
        static = repo / "python" / "src" / "plot_tool" / "static"
        static.mkdir(parents=True)
        three = static / "three.min.js"
        three.write_text("/**\n * @license\n * Copyright 2010-2021 Three.js Authors\n * SPDX-License-Identifier: MIT\n */\n!function(){}();\n")
        before = three.read_text()
        assert run(repo, "copyright.py", "--fix").returncode == 0      # fixes the repo's other files
        assert run(repo, "copyright.py").returncode == 0
        assert three.read_text() == before                      # no notice of ours was added
        three.write_text("!function(){}();\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1 and "lost its own license line" in result.stderr

    def test_the_nearest_folder_notice_counts_and_must_be_right(self, repo):
        day = repo / "inputs" / "2026" / "11" / "28"
        (day / "research").mkdir(parents=True)
        (day / "research" / "a.tsv").write_text("x\ty\n")
        run(repo, "copyright.py", "--fix")
        # a wrong notice nearer the table hides the good one above it
        (day / "research" / "COPYRIGHT.md").write_text(
            "<!-- Copyright © 2026-present CAehi.us -->\n<!-- SPDX-License-Identifier: MIT -->\n"
        )
        result = run(repo, "copyright.py")
        assert result.returncode == 1 and "its folder notice inputs/2026/11/28/research/COPYRIGHT.md" in result.stderr
        assert run(repo, "copyright.py", "--fix").returncode == 0
        assert run(repo, "copyright.py").returncode == 0
        assert "SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0" in (day / "research" / "COPYRIGHT.md").read_text()

    def test_a_folder_notice_outside_the_day_folder_does_not_count(self, repo):
        (repo / "inputs" / "2026" / "11" / "28").mkdir(parents=True)
        (repo / "inputs" / "2026" / "11" / "28" / "a.tsv").write_text("x\ty\n")
        (repo / "inputs" / "COPYRIGHT.md").write_text(
            "<!-- Copyright © 2026-present CAehi.us -->\n<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->\n"
        )
        result = run(repo, "copyright.py")
        assert result.returncode == 1 and "inputs/2026/11/28/a.tsv: cannot hold a comment" in result.stderr

    def test_tables_and_pdfs_outside_inputs_have_no_rule(self, repo):
        (repo / "docs").mkdir()
        (repo / "docs" / "a.tsv").write_text("x\ty\n")
        (repo / "docs" / "COPYRIGHT.md").write_text(
            "<!-- Copyright © 2026-present CAehi.us -->\n<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->\n"
        )
        (repo / "b.pdf").write_bytes(b"%PDF-1.5\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1
        assert "docs/a.tsv: no copyright rule" in result.stderr and "b.pdf: no copyright rule" in result.stderr

    def test_the_assumed_knowledge_folder_gets_the_property_license(self, repo):
        folder = repo / "docs" / "assumed-knowledge"
        folder.mkdir(parents=True)
        (folder / "skills.md").write_text("# Skills\n")
        (repo / "docs" / "other.md").write_text("# Other\n")
        run(repo, "copyright.py", "--fix")
        assert (folder / "skills.md").read_text().splitlines()[1] == "<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->"
        assert (repo / "docs" / "other.md").read_text().splitlines()[1] == "<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->"

    def test_inputs_get_the_property_license(self, repo):
        day = repo / "inputs" / "2026" / "11" / "27"
        day.mkdir(parents=True)
        (day / "notes.md").write_text("# Notes\n")
        (day / "chat.txt").write_text("User: hi\n")
        run(repo, "copyright.py", "--fix")
        assert (day / "notes.md").read_text().splitlines()[1] == "<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->"
        assert (day / "chat.txt").read_text().splitlines() == [
            "# Copyright © 2026-present CAehi.us",
            "# SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0",
            "User: hi",
        ]
        assert run(repo, "copyright.py").returncode == 0

    def test_an_input_notebook_names_the_property_license_and_a_picture_is_covered(self, repo):
        day = repo / "inputs" / "2026" / "12" / "11"
        day.mkdir(parents=True)
        write(repo, "x.ipynb", notebook(("markdown", "# Demo"), ("code", "show()")))
        shutil.move(repo / "notebooks" / "x.ipynb", day / "demo.ipynb")
        (day / "picture.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1
        assert "demo.ipynb" in result.stderr and "picture.png: cannot hold a comment" in result.stderr
        assert run(repo, "copyright.py", "--fix").returncode == 0
        assert run(repo, "copyright.py").returncode == 0
        nb = json.loads((day / "demo.ipynb").read_text())
        assert nb["metadata"]["license"] == "LicenseRef-CAehi-Property-1.0"
        title = "".join(nb["cells"][0]["source"])
        footer = "".join(nb["cells"][-1]["source"])
        for line in (title, footer):
            assert "CAehi.us Property License 1.0" in line and "CC BY-NC-SA" not in line
        assert "SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0" in (day / "COPYRIGHT.md").read_text()
        assert "pictures (.png" in (day / "COPYRIGHT.md").read_text()

    def test_an_input_with_the_prosperity_line_fails(self, repo):
        day = repo / "inputs" / "2026" / "11" / "28"
        day.mkdir(parents=True)
        (day / "book.tex").write_text(
            "% Copyright © 2026-present CAehi.us\n% SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0\n\\relax\n"
        )
        (day / "COPYRIGHT.md").write_text(
            "<!-- Copyright © 2026-present CAehi.us -->\n<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->\n"
        )
        (day / "a.tsv").write_text("x\ty\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1
        assert "book.tex: license is LicenseRef-Prosperity-3.0.0, should be LicenseRef-CAehi-Property-1.0" in result.stderr
        assert "a.tsv: its folder notice inputs/2026/11/28/COPYRIGHT.md: license is LicenseRef-Prosperity-3.0.0" in result.stderr
        assert run(repo, "copyright.py", "--fix").returncode == 0
        assert run(repo, "copyright.py").returncode == 0
        assert (day / "book.tex").read_text().splitlines()[1] == "% SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0"

    def test_names_with_spaces_and_accents_are_checked(self, repo):
        (repo / "An Inner Product Chat.txt").write_text("hi\n")
        (repo / "café notes.md").write_text("# Notes\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1
        assert "An Inner Product Chat.txt: no copyright notice" in result.stderr
        assert "café notes.md: no copyright notice" in result.stderr
        assert run(repo, "copyright.py", "--fix").returncode == 0
        assert (repo / "An Inner Product Chat.txt").read_text().startswith("# Copyright ©")

    def test_unknown_file_kinds_are_not_silently_skipped(self, repo):
        (repo / "data.csv").write_text("a,b\n")
        result = run(repo, "copyright.py")
        assert result.returncode == 1 and "no copyright rule" in result.stderr

    def test_notice_inside_code_does_not_count(self, repo):
        (repo / "c.ts").write_text('export const C = "Copyright © 2026-present CAehi.us";\n')
        assert run(repo, "copyright.py").returncode == 1
        assert run(repo, "copyright.py", "--fix").returncode == 0
        lines = (repo / "c.ts").read_text().splitlines()
        assert lines[:2] == ["// Copyright © 2026-present CAehi.us", "// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0"]
        assert lines[2].startswith("export const C")

    def test_content_and_code_get_different_licenses(self, repo):
        (repo / "page.qmd").write_text("---\ntitle: x\n---\n")
        (repo / "tool.py").write_text("x = 1\n")
        write(repo, "01_x.ipynb", notebook(("markdown", "# L")))
        run(repo, "copyright.py", "--fix")
        assert "SPDX-License-Identifier: CC-BY-NC-SA-4.0" in (repo / "page.qmd").read_text()
        assert "SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0" in (repo / "tool.py").read_text()
        nb = json.loads((repo / "notebooks" / "01_x.ipynb").read_text())
        assert nb["metadata"]["license"] == "CC-BY-NC-SA-4.0"

    def test_wrong_license_is_reported_and_corrected(self, repo):
        (repo / "tool.py").write_text("# Copyright © 2026-present CAehi.us\n# SPDX-License-Identifier: MIT\nx = 1\n")
        result = run(repo, "copyright.py")
        assert "license is MIT" in result.stderr
        run(repo, "copyright.py", "--fix")
        assert (repo / "tool.py").read_text().splitlines()[1] == "# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0"


BOOK = notebook(
    ("markdown", "# Module 2: A book\n\n### About this notebook"),
    ("markdown", "## Part 2.0: First\n\nText.\n\n### A sub-section\n\n### Mastery Coins 2.0\n\n#### M 2.0.0\n\ncoin"),
    ("markdown", "### Beyond the coins: more\n\n## Part 2.1: Second"),
    ("markdown", "## Cheat sheet\n\n### Not a part"),
)
FILL = "# Fill in every ___ before you run this cell.\n"


def bank(*cells, module=2):
    """A problem bank notebook for BOOK: a title, then the given cells."""
    return notebook(("markdown", f"# Problem bank for Module {module}"), *cells)


GOOD_CURRENT = [
    ("markdown", "## Part 2.0: First"),
    ("markdown", "### 2.0.0: First\n\nBook: Part 2.0."),
    ("markdown", "#### P 2.0.0.0\n\n**(on paper)** Add."), ("code", FILL + 'print("P 2.0.0.0, the sum:", ___)'),
    ("markdown", "#### P 2.0.0.1\n\n**(on paper)** Add more."), ("code", FILL + 'print("P 2.0.0.1, the sum:", ___)'),
    ("markdown", "### 2.0.1: A sub-section"),
    ("markdown", "#### P 2.0.1.0 \\*\n\n**(code)** Code it."), ("code", FILL + "x = ___"),
    ("markdown", "### 2.0.2: Beyond the coins: more"),
    ("markdown", "#### P 2.0.2.0 \\*\\*\n\n**Explore.** Look."), ("code", ""),
    ("markdown", "## Part 2.1: Second"),
    ("markdown", "### 2.1.0: Second"),
    ("markdown", "#### P 2.1.0.0\n\n**(on paper)** One."), ("code", FILL + 'print("a", ___, "b", ___)'),
]
GOOD_IDS = ["P 2.0.0.0", "P 2.0.0.1", "P 2.0.1.0", "P 2.0.2.0", "P 2.1.0.0"]
GOOD_SECTIONS = (
    "## Part 2.0: First\n\n### 2.0.0: First\n\n### 2.0.1: A sub-section\n\n### 2.0.2: Beyond the coins: more\n\n"
    "## Part 2.1: Second\n\n### 2.1.0: Second\n\n"
)


def bank_key(ids, sections=None, notes=None):
    """A key: the bank's sections, one table with a row per id, and Check the key."""
    if sections is None:
        sections = GOOD_SECTIONS
    notes = notes or {}
    stars = {"P 2.0.1.0": " \\*", "P 2.0.2.0": " \\*\\*"}       # a key row may show the problem's stars
    rows = [f"| {i}{stars.get(i, '')} | x | {notes.get(i, '')} |" for i in ids]
    table = "| Problem | Answer | Notes |\n| --- | --- | --- |\n" + "\n".join(rows)
    return notebook(("markdown", "# Key\n\n" + sections + table), ("markdown", "## Check the key"), ("code", "print('All 0 checks passed.')"))


class TestProblemBank:
    def setup(self, course, cells, ids=GOOD_IDS, key_sections=None, notes=None):
        write(course, "02_book.ipynb", BOOK)
        write(course, "part_2_problem_bank.ipynb", bank(*cells))
        write(course, "part_2_problem_bank_teacher_key.ipynb", bank_key(ids, key_sections, notes))
        return run(course, "check_problem_bank.py")

    def test_passes_when_everything_matches(self, course):
        result = self.setup(course, GOOD_CURRENT, notes={"P 2.0.2.0": "Also uses: 2.0.0, 2.0.1. A note.", "P 2.1.0.0": "Also uses: 2.0.2."})
        assert result.returncode == 0, result.stderr
        assert "5 problems" in result.stdout

    def test_sections_mirror_the_book_with_their_ids(self, course):
        cells = [c for c in GOOD_CURRENT if c[1] != "### 2.0.1: A sub-section"]
        result = self.setup(course, cells)
        assert result.returncode == 1
        assert "section 2 is ### 2.0.2: Beyond the coins: more, but 02_book.ipynb asks for ### 2.0.1: A sub-section there" in result.stderr
        cells = [(k, s.replace("### 2.0.1: A sub-section", "### 2.0.3: A sub-section")) for k, s in GOOD_CURRENT]
        result = self.setup(course, cells)
        assert "but 02_book.ipynb asks for ### 2.0.1: A sub-section there" in result.stderr
        cells = [c for c in GOOD_CURRENT if c[1] != "### 2.1.0: Second"]
        result = self.setup(course, cells)
        assert "sections missing at the end: ### 2.1.0: Second" in result.stderr

    def test_key_sections_must_match_the_bank(self, course):
        result = self.setup(course, GOOD_CURRENT, key_sections="## Part 2.0: First\n\n### 2.0.0: First\n\n## Part 2.1: Second\n\n")
        assert "part_2_problem_bank_teacher_key.ipynb: section 2 is ## Part 2.1: Second" in result.stderr

    @pytest.mark.parametrize(
        "heading, message",
        [
            ("#### P 2.0.1.5", "P 2.0.1.5 should be P 2.0.1.0"),
            ("#### P 2.0.2.0", "P 2.0.2.0 sits in section 2.0.1; its id must start P 2.0.1."),
            ("#### P 2.0.1", "P 2.0.1 needs four numbers"),
            ("#### P 2.0.1.0 *", "escape the stars"),
            ("#### Problem 1", "is not a problem id"),
            ("#### W 2.0.1", "is not a problem id"),
        ],
    )
    def test_ids_are_well_formed_and_in_order(self, course, heading, message):
        cells = [(k, s.replace("#### P 2.0.1.0 \\*", heading)) for k, s in GOOD_CURRENT]
        result = self.setup(course, cells)
        assert result.returncode == 1
        assert message in result.stderr

    @pytest.mark.parametrize(
        "text",
        ["Do they come out in the order theorem 0 says?", "Square roots that cancel, as in the book.",
         "The book's function adds.", "Check yourself $[0, 3, 2]$ again.", "Use the table above.",
         "The rover of the book adds.", "The tool from the book adds.", "Use the table at the start of Part 0.5."],
    )
    def test_a_problem_never_leans_on_a_label_only_the_book_gives(self, course, text):
        cells = [(k, s.replace("**(on paper)** Add more.", "**(on paper)** " + text)) for k, s in GOOD_CURRENT]
        result = self.setup(course, cells)
        assert result.returncode == 1
        assert "P 2.0.0.1 leans on" in result.stderr and "a label only the book gives" in result.stderr

    def test_ids_count_from_0_in_each_section(self, course):
        cells = [(k, s.replace("#### P 2.0.0.1", "#### P 2.0.0.0")) for k, s in GOOD_CURRENT]
        result = self.setup(course, cells)
        assert "P 2.0.0.0 should be P 2.0.0.1" in result.stderr

    def test_a_problem_needs_a_section(self, course):
        cells = [c for c in GOOD_CURRENT if c[1] != "### 2.1.0: Second"]
        result = self.setup(course, cells)
        assert "P 2.1.0.0 is not inside a '### m.p.s: ...' section" in result.stderr

    def test_every_problem_has_one_key_row(self, course):
        ids = ["P 2.0.0.0", "P 2.0.0.0", "P 2.0.0.1", "P 2.0.2.0", "P 2.1.0.0", "P 2.1.0.7"]
        result = self.setup(course, GOOD_CURRENT, ids=ids)
        assert "no row for P 2.0.1.0" in result.stderr
        assert "P 2.0.0.0 has 2 rows" in result.stderr
        assert "a row for P 2.1.0.7, which the problem bank does not have" in result.stderr

    @pytest.mark.parametrize(
        "note, message",
        [
            ("Also uses: 2.0.2.", "P 2.0.1.0 also uses 2.0.2, which does not come before its own section 2.0.1"),
            ("Also uses: 2.0.1.", "P 2.0.1.0 also uses 2.0.1, which does not come before"),
            ("Also uses: 2.0.7.", "P 2.0.1.0 also uses 2.0.7, which is not a section of the bank"),
            ("Also uses: Part 2.0.", "write 'Also uses: 0.2.0, 0.3.0.'"),
        ],
    )
    def test_also_uses_names_earlier_sections(self, course, note, message):
        result = self.setup(course, GOOD_CURRENT, notes={"P 2.0.1.0": note})
        assert result.returncode == 1
        assert message in result.stderr

    @pytest.mark.parametrize(
        "note, message",
        [
            ("Assumes: K ≤ 11800.", None),
            ("Also uses: 2.0.0. Assumes: K ≤ 04200. A note.", None),
            ("Assumes: K ≤ 1000000.", None),
            ("Assumes: K ≤ 11805.", "P 2.0.1.0 assumes K ≤ 11805, which is not a code of docs/assumed-knowledge/skills.md"),
            ("Assumes: K 4.1.2.", "write 'Assumes: K ≤ 11800.'"),
            ("Assumes: K <= 11800.", "write 'Assumes: K ≤ 11800.'"),
        ],
    )
    def test_assumes_cites_one_code_of_the_assumed_knowledge(self, course, note, message):
        (course / "docs" / "assumed-knowledge").mkdir(parents=True)
        (course / "docs" / "assumed-knowledge" / "skills.md").write_text(
            "# Assumed knowledge\n\n- **K 04200** Fractions (5.NF)\n- **K 11800** Simplifying radicals (HSN-RN)\n- **K 1000000** Complete a mathematics major.\n", encoding="utf-8")
        result = self.setup(course, GOOD_CURRENT, notes={"P 2.0.1.0": note})
        if message is None:
            assert result.returncode == 0, result.stderr
        else:
            assert result.returncode == 1
            assert message in result.stderr

    def test_also_uses_may_name_a_section_of_an_earlier_modules_bank(self, course):
        """Module 3's problems may also use Module 2's sections (the sections of every bank count)."""
        book3 = notebook(("markdown", "# Module 3: Third\n\n### About this notebook"), ("markdown", "## Part 3.0: Opening"))
        bank3 = notebook(("markdown", "# Problem bank for Module 3"), ("markdown", "## Part 3.0: Opening"),
                         ("markdown", "### 3.0.0: Opening"),
                         ("markdown", "#### P 3.0.0.0\n\n**(on paper)** Add."), ("code", FILL + 'print("P 3.0.0.0, the sum:", ___)'))

        def key3(note):
            table = "| Problem | Answer | Notes |\n| --- | --- | --- |\n" + f"| P 3.0.0.0 | x | {note} |"
            return notebook(("markdown", "# Key\n\n## Part 3.0: Opening\n\n### 3.0.0: Opening\n\n" + table),
                            ("markdown", "## Check the key"), ("code", "print('All 0 checks passed.')"))

        write(course, "02_book.ipynb", BOOK)
        write(course, "part_2_problem_bank.ipynb", bank(*GOOD_CURRENT))
        write(course, "part_2_problem_bank_teacher_key.ipynb", bank_key(GOOD_IDS))
        write(course, "03_book.ipynb", book3)
        write(course, "part_3_problem_bank.ipynb", bank3)
        write(course, "part_3_problem_bank_teacher_key.ipynb", key3("Also uses: 2.0.0, 2.1.0."))
        result = run(course, "check_problem_bank.py")
        assert result.returncode == 0, result.stderr
        assert "2 notebooks follow their books; 6 problems" in result.stdout
        write(course, "part_3_problem_bank_teacher_key.ipynb", key3("Also uses: 2.0.0, 2.7.0."))
        result = run(course, "check_problem_bank.py")
        assert "P 3.0.0.0 also uses 2.7.0, which is not a section of the bank" in result.stderr

    def test_fails_without_a_key(self, course):
        write(course, "02_book.ipynb", BOOK)
        write(course, "part_2_problem_bank.ipynb", bank(*GOOD_CURRENT))
        assert "no answer key" in run(course, "check_problem_bank.py").stderr

    @pytest.mark.parametrize(
        "old, new, message",
        [
            ('print("P 2.0.0.0, the sum:", ___)', 'print("P 2.0.0.0, the sum:", ___, "Python says", 2 + 3)', "gives the answer away"),
            (FILL + 'print("P 2.0.0.0, the sum:", ___)', 'print("P 2.0.0.0, the sum:", ___)', "must start with '# Fill in every ___"),
            ("**(on paper)** Add.", "Add.", "P 2.0.0.0 must start with its kind"),
            (FILL + "x = ___", "x = ___", "P 2.0.1.0's cell has a blank"),
        ],
    )
    def test_problems_are_laid_out(self, course, old, new, message):
        cells = [(k, s.replace(old, new)) for k, s in GOOD_CURRENT]
        result = self.setup(course, cells)
        assert result.returncode == 1
        assert message in result.stderr

    def test_a_problem_needs_its_own_cell_and_code_cell(self, course):
        cells = list(GOOD_CURRENT)
        cells[2] = ("markdown", "#### P 2.0.0.0\n\n**(on paper)** Add.\n\n#### P 2.0.0.1\n\n**Explore.** Two.")
        result = self.setup(course, cells[:3] + cells[4:])
        assert "shares its cell" in result.stderr
        cells = [c for c in GOOD_CURRENT if c[1] != ""]
        result = self.setup(course, cells)
        assert "P 2.0.2.0 needs its own code cell" in result.stderr
