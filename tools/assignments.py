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
import copy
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
    """{problem id: how many of the assignments use it}: every problem of the sections (0 if none does), then the others they use."""
    counts = {p.pid: 0 for section in sections for p in section.problems}
    for a in assignments:
        for p in a.old + a.new:
            counts[p.pid] = counts.get(p.pid, 0) + 1
    return counts


# ---- The notebooks ---------------------------------------------------------

BANK_CELLS = ("nav-top", "setup-md", "setup", "imports")

HOW_TO = (
    "**How to use these assignments.** There is one assignment for each section of the book, "
    "Module {module}: {book_title}, in the book's order: do each one after you read its section. "
    "**Old** brings back problems from earlier sections, so that what you learned stays fresh, and "
    "**New** practices the section you just read. "
    "A star, \\*, marks a problem that takes more thinking or more work, and two stars, \\*\\*, the "
    "hardest ones. A problem from a \"Beyond the coins\" section, extra material past the Mastery Coins, "
    "gets one more star than it would have, so it can have three. A starred problem in Old ends with a hint "
    "that says which part of the book to look back at. "
    "Work on paper first, then type your answers into the cell below the problem and run it; your "
    "teacher or a parent checks them."
)


def sid_text(sid):
    """(0, 4, 2) -> "0.4.2"."""
    return ".".join(str(x) for x in sid)


def assignment_id(a, n):
    """The id of problem n of an assignment, indexed from 0 through Old and then New: "A 0.4.2.3"."""
    return f"A {sid_text(a.section.sid)}.{n}"


def relabel(source, pid, aid):
    """Every occurrence of the bank id pid becomes aid; a longer id (P 0.2.0.13 for P 0.2.0.1) stays."""
    return re.sub(re.escape(pid) + r"(?!\d)", aid, source)


def stars_text(stars):
    """3 -> " \\*\\*\\*", 0 -> ""."""
    return " " + "\\*" * stars if stars else ""


def markdown_cell(cid, source):
    return {"cell_type": "markdown", "id": cid, "metadata": {}, "source": source.splitlines(keepends=True)}


def code_cell(cid, source):
    return {"cell_type": "code", "execution_count": None, "id": cid, "metadata": {}, "outputs": [],
            "source": source.splitlines(keepends=True)}


def hint_for(section):
    """The last line of a starred review problem: the book's Part and the section's title."""
    part = section.part_title.split(":")[0]
    return f'*Hint: this uses {part}, "{section.title}".*'


def render_problem(p, aid, extra_star, hint):
    """A problem's two cells in an assignment, its text and its code, with aid for its bank id."""
    _, _, rest = p.markdown.partition("\n")
    markdown = f"#### {aid}" + stars_text(p.stars + (1 if extra_star else 0))
    if rest:
        markdown += "\n" + relabel(rest, p.pid, aid)
    if hint:
        markdown = markdown.rstrip("\n") + "\n\n" + hint
    cid = "a-" + aid[2:].replace(".", "-")
    return [markdown_cell(cid, markdown), code_cell(cid + "-code", relabel(p.code, p.pid, aid))]


def numbered(a):
    """[(assignment id, problem, "old" or "new")], in display order: Old first, then New."""
    out = []
    for p in a.old:
        out.append((assignment_id(a, len(out)), p, "old"))
    for p in a.new:
        out.append((assignment_id(a, len(out)), p, "new"))
    return out


def notebook(cells, name, metadata):
    meta = copy.deepcopy(metadata)
    meta.setdefault("colab", {})["name"] = name
    return {"cells": cells, "metadata": meta, "nbformat": 4, "nbformat_minor": 5}


def render_assignments(module, book_title, assignments, bank, sections, strip=None):
    """Module `module`'s assignments notebook.

    bank: the bank notebook (its title's notice line, setup cells and footer are
    copied); sections: every Section, so a review problem finds its own; strip: the
    link back to the book, top and bottom, as sync_setup.py writes it (the bank's if None).
    """
    bank_cells = bank["cells"]
    find = {c.get("id"): c for c in bank_cells}
    home = {s.sid: s for s in sections}
    notice = text(bank_cells[0]).splitlines()[-1]
    cells = [markdown_cell("title", f"# Admath worksheet assignments for Module {module}: {book_title}\n\n{notice}")]
    for cid in BANK_CELLS:
        cells.append(copy.deepcopy(find[cid]))
    if strip is not None:
        cells[1] = markdown_cell("nav-top", strip)
    cells.append(markdown_cell("how-to", HOW_TO.format(module=module, book_title=book_title)))
    for a in assignments:
        tag = sid_text(a.section.sid).replace(".", "-")
        cells.append(markdown_cell(f"assignment-{tag}", f"## Assignment {sid_text(a.section.sid)}: {a.section.title}"))
        heading = None
        for aid, p, part in numbered(a):
            if part != heading:
                heading = part
                cells.append(markdown_cell(f"assignment-{tag}-{part}", "### Old" if part == "old" else "### New"))
            source = home[p.section]
            starred = p.stars + (1 if source.optional else 0) > 0
            hint = hint_for(source) if part == "old" and starred else None
            cells += render_problem(p, aid, source.optional, hint)
    cells.append(copy.deepcopy(find["nav-bottom"]) if strip is None else markdown_cell("nav-bottom", strip))
    cells.append(copy.deepcopy(bank_cells[-1]))
    return notebook(cells, f"part_{module}_worksheet_assignments.ipynb", bank["metadata"])


def summary(assignments):
    """Counts for a key's top and for make_assignments.py: problems drawn, reuses, bank problems never used, most uses."""
    sections = [a.section for a in assignments]
    counts = use_counts(sections, assignments)
    return {
        "assignments": len(assignments),
        "drawn": sum(len(a.old) + len(a.new) for a in assignments),
        "old": sum(len(a.old) for a in assignments),
        "new": sum(len(a.new) for a in assignments),
        "bank": sum(len(s.problems) for s in sections),
        "reuses": sum(c - 1 for c in counts.values() if c > 1),
        "never": sum(1 for s in sections for p in s.problems if counts[p.pid] == 0),
        "most": max(counts.values(), default=0),
    }


def summary_text(numbers):
    """summary()'s counts in a sentence or two, for the top of a key."""
    return (
        f"{numbers['assignments']} assignments hold {numbers['drawn']} problems, {numbers['old']} in Old and "
        f"{numbers['new']} in New. {numbers['reuses']} times an assignment reuses a problem that an earlier one "
        f"already has, and no problem is in more than {numbers['most']} assignments; {numbers['never']} of the "
        f"{numbers['bank']} problems in this module's sections of the bank are in none yet."
    )


def key_row(aid, p, stars):
    return f"| {aid}{stars_text(stars)} | {p.pid} | {p.answer} | {p.notes} |"


def render_key(module, book_title, assignments, summary, key, sections):
    """The teacher's key to Module `module`'s assignments. key: the bank key notebook (notice, footer, metadata)."""
    home = {s.sid: s for s in sections}
    key_cells = key["cells"]
    notice = text(key_cells[0]).splitlines()[-1]
    intro = (
        f"# Answer key: Admath worksheet assignments for Module {module}: {book_title}\n\n"
        f"**For the teacher. Do not share with the kids.** This is the key to the Admath worksheet assignments "
        f"for Module {module}, `part_{module}_worksheet_assignments.ipynb`, one table for each assignment. "
        f"Every problem is copied word for word from the Admath worksheet problem bank, "
        f"`part_{module}_problem_bank.ipynb`, except that its id changes from the bank's P id to the "
        f"assignment's A id; the Bank id column names it, and its Answer and Notes are the bank key's. "
        f"A problem from a \"Beyond the coins\" section has one star more than in the bank, since it is off the coin track. "
        f"The assignments are generated (`make assignments`): do not edit them by hand.\n\n"
        f"{summary}\n\n{notice}"
    )
    cells = [markdown_cell("title", intro)]
    rows = []
    for a in assignments:
        tag = sid_text(a.section.sid).replace(".", "-")
        lines = [f"## Assignment {sid_text(a.section.sid)}: {a.section.title}", "",
                 "| Problem | Bank id | Answer | Notes |", "| --- | --- | --- | --- |"]
        for aid, p, part in numbered(a):
            source = home[p.section]
            lines.append(key_row(aid, p, p.stars + (1 if source.optional else 0)))
            rows.append(f'    ("{aid}", "{p.pid}"),')
        cells.append(markdown_cell(f"key-assignment-{tag}", "\n".join(lines)))
    cells.append(markdown_cell("check-the-key", CHECK_MARKDOWN))
    cells.append(code_cell("check-the-key-cell", CHECK_CODE.replace("ROWS_HERE", "\n".join(rows))))
    cells.append(copy.deepcopy(key_cells[-1]))
    return notebook(cells, f"part_{module}_worksheet_assignments_teacher_key.ipynb", key["metadata"])


CHECK_MARKDOWN = (
    "## Check the key\n\n"
    "Run this cell. It checks every row of the tables above: each assignment's ids are indexed from 0, "
    "its Old problems come from earlier sections, oldest first, and its New problems from its own section."
)

CHECK_CODE = '''\
# (assignment id, bank id) for every row of the tables above, in order
ROWS = [
ROWS_HERE
]


def place(pid):
    """'P 0.4.2.3' -> ((0, 4, 2), 3): its section and its place there."""
    numbers = [int(x) for x in pid.split()[1].split(".")]
    return tuple(numbers[:3]), numbers[3]


checked = 0
last = {}          # an assignment's section -> (its last row's n, that row's bank problem's place)
for aid, pid in ROWS:
    here, n = place(aid)
    before_n, before = last.get(here, (-1, None))
    assert n == before_n + 1, f"{aid}: an assignment's ids are indexed from 0, in order"
    assert place(pid)[0] <= here, f"{aid} is {pid}, from a later section"
    assert before is None or before < place(pid), f"{aid}: Old first, oldest section first, then New, each in the bank's order"
    last[here] = (n, place(pid))
    checked += 1
for here, (n, end) in last.items():
    assert end[0] == here, f"the assignment for section {here} has no New problems"
    checked += 1
print(f"All {checked} checks passed.")'''
