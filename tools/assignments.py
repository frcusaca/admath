# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The Admath worksheet assignments: read the worksheet problem bank, draw, render.

One assignment for each deepest section a.b.c of the book (the bank's sections):
**Old**, review problems drawn from every section before a.b.c, and **New**,
problems from a.b.c itself, spread through its staircase. A problem p is drawn
with a weight e^(-k_p), k_p the times it has been used so far, so problems not
used yet come first and reuse comes smoothly when a section runs low
(docs/superpowers/specs/2026-12-07-worksheet-assignments-design.md).

make_assignments.py writes the notebooks; this module only computes them.
"""
import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from check_problem_bank import KEY_ROW, PROBLEM, SECTION, headings
from nbutil import load, text

TOOLS = Path(__file__).resolve().parent
OPTIONAL = "Beyond the coins:"


@dataclass(frozen=True)
class Problem:
    pid: str                         # "P 0.3.1.2"
    section: tuple                   # (0, 3, 1)
    stars: int                       # stars in the bank
    markdown: str                    # the problem's markdown cell, heading included
    code: str                        # its code cell
    answer: str                      # the key's Answer cell
    notes: str                       # the key's Notes cell


@dataclass
class Section:
    sid: tuple                       # (0, 4, 2)
    title: str                       # "The sign rule"
    part_title: str                  # "Part 0.4: The inner product: sign and size"
    optional: bool                   # a "Beyond the coins: ..." section
    problems: list = field(default_factory=list)


@dataclass
class Assignment:
    section: Section
    old: list                        # review problems, in display order
    new: list                        # problems of the section itself, in bank order


def load_settings(path=TOOLS / "assignments.toml"):
    """{"seed": ..., "new": ..., "old": ...} from tools/assignments.toml."""
    settings = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    return {"seed": int(settings["seed"]), "new": int(settings["new"]), "old": int(settings["old"])}


def split_row(rest):
    """A key row after its id, "answer | notes ", -> (answer, notes). Escaped pipes, \\|, stay in the answer."""
    cells = re.split(r"(?<!\\)\|", rest)
    if len(cells) != 2:
        raise ValueError(f"a key row needs an Answer and a Notes cell: {rest!r}")
    return cells[0].strip(), cells[1].strip()


def read_key(key_path):
    """{problem id: (answer, notes)} from a bank key's tables."""
    cells = load(key_path)["cells"]
    rows = {}
    for cell in cells:
        if cell["cell_type"] != "markdown":
            continue
        for pid, rest in KEY_ROW.findall(text(cell)):
            rows[pid] = split_row(rest)
    return rows


def read_bank(bank_path, key_path):
    """The bank's deepest sections, in order, each with its problems and their answers."""
    cells = load(bank_path)["cells"]
    answers = read_key(key_path)
    sections = []
    part_title = None
    for level, title, i in headings(cells):
        if level == 2:
            part_title = title if title.startswith("Part ") else None
        elif level == 3:
            m = SECTION.match(title)
            if m and part_title is not None:
                rest = title[m.end():]
                sid = tuple(int(x) for x in m.groups())
                sections.append(Section(sid, rest, part_title, rest.startswith(OPTIONAL)))
        elif level == 4:
            m = PROBLEM.match(title)
            if not m or not sections:
                continue
            pid = "P " + m.group(1)
            section = tuple(int(x) for x in m.group(1).split(".")[:3])
            if section != sections[-1].sid:
                raise ValueError(f"{pid} is not in its section ({bank_path})")
            if pid not in answers:
                raise ValueError(f"{pid} has no row in {key_path}")
            answer, notes = answers[pid]
            stars = m.group(2).count("*")
            sections[-1].problems.append(Problem(pid, section, stars, text(cells[i]), text(cells[i + 1]), answer, notes))
    return sections


def new_picks(section, count):
    """count problems of the section, spread evenly through it: the first, the last and between."""
    n = len(section.problems)
    if n <= count:
        return list(section.problems)
    if count == 1:
        return [section.problems[0]]
    return [section.problems[round(j * (n - 1) / (count - 1))] for j in range(count)]


def draw(sections, seed, new, old):
    """One Assignment per section, in the sections' order (lexicographic, all modules).

    Every bank problem has a use count k, 0 at the start. New picks count as uses.
    Each Old draw picks from every problem of every earlier section with weight
    e^(-k), 0 for problems already in this assignment, and adds 1 to the pick's k.
    """
    rng = np.random.RandomState(seed)
    uses = {}
    place = {}                        # problem id -> (section, index in the bank)
    for section in sections:
        for i, p in enumerate(section.problems):
            uses[p.pid] = 0
            place[p.pid] = (p.section, i)
    assignments = []
    pool = []                         # every problem of the sections done so far, in order
    for section in sections:
        picked_new = new_picks(section, new)
        for p in picked_new:
            uses[p.pid] += 1
        chosen = []
        taken = set(p.pid for p in picked_new)
        for _ in range(min(old, len(pool))):
            weights = np.array([0.0 if p.pid in taken else np.exp(-uses[p.pid]) for p in pool], dtype=float)
            index = rng.choice(len(pool), p=weights / weights.sum())
            p = pool[index]
            uses[p.pid] += 1
            taken.add(p.pid)
            chosen.append(p)
        chosen.sort(key=lambda p: place[p.pid])
        assignments.append(Assignment(section, chosen, picked_new))
        pool += section.problems
    return assignments


def use_counts(sections, assignments):
    """{problem id: how many assignments use it}, for every bank problem, in bank order."""
    counts = {p.pid: 0 for section in sections for p in section.problems}
    for a in assignments:
        for p in a.old + a.new:
            counts[p.pid] += 1
    return counts
