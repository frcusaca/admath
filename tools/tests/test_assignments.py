# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The worksheet assignments: the draw, the notebooks and make_assignments.py."""
import sys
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
    assert sum(len(s.problems) for s in sections) == 485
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
