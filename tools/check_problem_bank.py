# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The problem bank mirrors its book, numbers its problems right, and has a key for each one.

    python tools/check_problem_bank.py

The Admath worksheet problem bank, notebooks/part_N_problem_bank.ipynb, holds practice
problems for Module N, the book (AGENTS.md, Style, "The Admath worksheet problem bank");
its answers are in notebooks/part_N_problem_bank_teacher_key.ipynb.

A deepest section of the book is the opening of a "## Part m.p" heading (before
its first "###" heading), sub-section 0, or one of the "###" headings inside the
Part, sub-sections 1, 2, ... in order ("Mastery Coins" headings, the coins under
them and "About this notebook" are skipped and not counted). Its id is m.p.s,
indexed from 0. This fails when:

0. the bank's sections do not match the book: from the bank's first "## Part"
   heading on, every "## Part m.p: Title" of the book comes back as the same
   heading, followed by "### m.p.0: Title" for its opening (the Part's title
   without "Part m.p: ") and "### m.p.s: Title" for each of its "###"
   headings, with the book's titles, in the book's order;
1. a problem id is malformed, out of order, repeated or not indexed from 0.
   A problem is a level-4 heading alone on its line, "#### P m.p.s.n", in
   section m.p.s, where n is indexed from 0 within the section. Stars may follow,
   escaped so Markdown shows them: "#### P 0.4.2.7 \\*";
2. a problem has no row in its key, or the key has a row for no problem
   (a row's first cell is the id, with its stars if it has any:
   "| P 0.4.2.7 \\* | ... |"), or the key's sections are not the bank's;
3. a problem is not laid out as one: its heading must have a cell of its own,
   its text must start with its kind, **(on paper)**, **(code)** or
   **Explore.**, and a code cell must follow it. After an (on paper) problem
   that cell is a typed answer: it starts with
   "# Fill in every ___ before you run this cell." and may print only labels
   and blanks, never Python's own answer. Any other cell with a blank starts
   with that line too;
4. a key row's last cell says "Also uses: ..." with anything but ids of
   sections of the bank that come before the problem's own section
   ("Also uses: 0.2.0, 0.3.0."): the worksheets drawn from the bank rely on it;
5. a key row's last cell says "Assumes: ..." with anything but one code of
   docs/assumed-knowledge/skills.md, "Assumes: K ≤ 11800.": the kid knows everything
   that list numbers up to that code (scratch (216));
6. a problem leans on a label only the book gives: "theorem 0", "as in the book",
   "the book's last coin", "Check yourself [0, 3, 2]", "the table above". Every problem
   stands on its own, in a worksheet far from the book: it says the fact itself (user,
   2026-12-29: A 0.3.1.8 "mentions a "theorem 0" which caused confusion, we need to find a
   way to improve the readability of the problems").
"""
import ast
import re
from collections import Counter

from nbutil import ROOT, fail, load, module_number, problem_bank_keys, problem_bank_module, problem_bank_notebooks, student_notebooks, text

HEADING = re.compile(r"^(#{1,6}) +(.*?)\s*$")
SECTION = re.compile(r"^(\d+)\.(\d+)\.(\d+): ")
PROBLEM = re.compile(r"^P ((?:\d+\.)*\d+)((?: (?:\\\*)+)?)$")
KEY_ROW = re.compile(r"^\s*\|\s*(P [0-9.]+)(?: (?:\\\*)+)?\s*\|(.*)\|\s*$", re.MULTILINE)
KINDS = ("**(on paper)**", "**(code)**", "**Explore.**")
FILL_IN = "# Fill in every ___ before you run this cell."
SKIPPED = ("Mastery Coins", "About this notebook")
ASSUMED = ROOT / "docs" / "assumed-knowledge" / "skills.md"
CODE = re.compile(r"\*\*K (\d+)\*\*")
# Rule 6: labels that mean something only next to the book.
BOOK_LABEL = re.compile(r"(?i)\b(theorem \d+|fact \d+|as in the book|the book'?s|in the book|of the book|"
                        r"from the book|the way the book|at the start of Part \d|"
                        r"check yourself \$?\[|(?:the )?(?:table|picture|cell|example|list|vectors?) above)")


def assumed_codes():
    """The codes of docs/assumed-knowledge/skills.md, the school math the course assumes, as numbers."""
    if not ASSUMED.exists():
        return set()
    return {int(c) for c in CODE.findall(ASSUMED.read_text(encoding="utf-8"))}


def headings(cells):
    """[(level, title, cell index)] of every markdown heading, in order."""
    found = []
    for i, cell in enumerate(cells):
        if cell["cell_type"] != "markdown":
            continue
        for line in text(cell).splitlines():
            m = HEADING.match(line)
            if m:
                found.append((len(m.group(1)), m.group(2), i))
    return found


def book_sections(cells):
    """The headings the bank must have for the book, as (level, title): each Part, then its deepest sections."""
    out = []
    part = None
    sub = 0
    for level, title, _ in headings(cells):
        if level <= 2:
            m = re.match(r"Part (\d+)\.(\d+): (.*)$", title) if level == 2 else None
            part = None
            if m:
                part = f"{m.group(1)}.{m.group(2)}"
                sub = 0
                out.append((2, title))
                out.append((3, f"{part}.0: {m.group(3)}"))
        elif level == 3 and part is not None and not any(skip in title for skip in SKIPPED):
            sub += 1
            out.append((3, f"{part}.{sub}: {title}"))
    return out


def current_sections(cells, stop=None):
    """The bank's (or key's) ## and ### headings from its first "## Part" on, up to `stop`."""
    out = []
    started = False
    for level, title, _ in headings(cells):
        if level == 2 and title == stop:
            break
        if level == 2 and title.startswith("Part "):
            started = True
        if started and level in (2, 3):
            out.append((level, title))
    return out


def show(sections):
    return ", ".join(("## " if level == 2 else "### ") + title for level, title in sections) or "(none)"


def compare_sections(name, want, got, what):
    if want == got:
        return []
    for i, (w, g) in enumerate(zip(want, got)):
        if w != g:
            return [f"{name}: section {i} is {show([g])}, but {what} asks for {show([w])} there"]
    if len(got) < len(want):
        return [f"{name}: sections missing at the end: {show(want[len(got):])} ({what} asks for them)"]
    return [f"{name}: sections {what} does not ask for: {show(got[len(want):])}"]


def blanks_only(code):
    """The print calls of a typed-answer cell that print more than labels and blanks."""
    lines = [("" if line.lstrip().startswith(("%", "!")) else line) for line in code.splitlines()]
    try:
        tree = ast.parse("\n".join(lines))
    except SyntaxError:
        return ["(the cell is not valid Python)"]
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print":
            for arg in node.args:
                label = isinstance(arg, ast.Constant) and isinstance(arg.value, str)
                blank = isinstance(arg, ast.Name) and arg.id == "___"
                if not (label or blank):
                    bad.append(ast.unparse(node))
                    break
    return bad


def problems_of(path, cells, module):
    """Check rules 1 and 3. Gives back (messages, {problem id: its section id}, in order)."""
    name = path.name
    messages = []
    ids = {}
    section = None              # the deepest section's id, m.p.s
    next_n = Counter()
    for level, title, i in headings(cells):
        if level == 2:
            section = None
            m = re.match(r"Part (\d+)\.(\d+):", title)
            if m and int(m.group(1)) != module:
                messages.append(f"{name}: ## {title} is not a part of Module {module}")
            continue
        if level == 3:
            m = SECTION.match(title)
            section = ".".join(m.groups()) if m else None
            continue
        if level != 4:
            continue
        if "*" in title.replace("\\*", ""):
            messages.append(f"{name}: '#### {title}': escape the stars, '\\*', so Markdown shows them")
            continue
        m = PROBLEM.match(title)
        if not m:
            messages.append(f"{name}: '#### {title}' is not a problem id like 'P {module}.0.0.0'")
            continue
        numbers = m.group(1).split(".")
        pid = "P " + m.group(1)
        if len(numbers) != 4:
            messages.append(f"{name}: {pid} needs four numbers, P module.part.section.n")
            continue
        if section is None:
            messages.append(f"{name}: {pid} is not inside a '### m.p.s: ...' section")
            continue
        if ".".join(numbers[:3]) != section:
            messages.append(f"{name}: {pid} sits in section {section}; its id must start P {section}.")
            continue
        want = next_n[section]
        if int(numbers[3]) != want:
            messages.append(f"{name}: {pid} should be P {section}.{want} (ids are indexed from 0, in order, once each)")
        next_n[section] = int(numbers[3]) + 1
        ids[pid] = section
        messages += layout_problems(name, cells, i, pid)
    return messages, ids


def layout_problems(name, cells, i, pid):
    """Rule 3 for the problem whose heading is in cell i."""
    source = text(cells[i])
    if len(re.findall(r"^#### ", source, re.MULTILINE)) > 1:
        return [f"{name}: {pid} shares its cell with another problem; each problem needs its own"]
    body = source.split("\n", 1)[1].strip() if "\n" in source else ""
    if not source.startswith("#### "):
        return [f"{name}: {pid} must start its own cell"]
    kind = next((k for k in KINDS if body.startswith(k)), None)
    if kind is None:
        return [f"{name}: {pid} must start with its kind: {', '.join(KINDS)}"]
    label = BOOK_LABEL.search(body)
    if label:
        return [f"{name}: {pid} leans on \"{label.group(0)}\", a label only the book gives; say the fact itself, "
                "so the problem reads on its own in a worksheet"]
    after = cells[i + 1] if i + 1 < len(cells) else None
    if after is None or after["cell_type"] != "code":
        return [f"{name}: {pid} needs its own code cell right after it"]
    code = text(after)
    first = code.splitlines()[0] if code.strip() else ""
    out = []
    if kind == "**(on paper)**":
        if first != FILL_IN or "___" not in code:
            out.append(f"{name}: {pid}'s answer cell must start with '{FILL_IN}' and have a blank for each answer")
        for call in blanks_only(code):
            out.append(f"{name}: {pid}'s answer cell prints more than labels and blanks, which gives the answer away: {call}")
    elif "___" in code and first != FILL_IN:
        out.append(f"{name}: {pid}'s cell has a blank, so it must start with '{FILL_IN}'")
    return out


def order(section):
    return tuple(int(x) for x in section.split("."))


def key_problems(key_name, rows, ids, sections, codes=frozenset()):
    """Rules 2, 4 and 5 for the key's rows: [(id, the rest of the row)]."""
    out = []
    count = Counter(pid for pid, _ in rows)
    for pid in ids:
        if count[pid] == 0:
            out.append(f"{key_name}: no row for {pid}")
        elif count[pid] > 1:
            out.append(f"{key_name}: {pid} has {count[pid]} rows")
    for pid in count:
        if pid not in ids:
            out.append(f"{key_name}: a row for {pid}, which the problem bank does not have")
    for pid, rest in rows:
        if pid not in ids:
            continue
        notes = rest.split("|")[-1]
        for m in re.finditer(r"Also uses: ([^|]*)", notes):
            listed = re.match(r"((?:\d+\.\d+\.\d+)(?:, \d+\.\d+\.\d+)*)\.", m.group(1))
            if not listed:
                out.append(f"{key_name}: {pid}: write 'Also uses: 0.2.0, 0.3.0.' (section ids, a comma and a space between, a period at the end)")
                continue
            for other in listed.group(1).split(", "):
                if other not in sections:
                    out.append(f"{key_name}: {pid} also uses {other}, which is not a section of the bank")
                elif order(other) >= order(ids[pid]):
                    out.append(f"{key_name}: {pid} also uses {other}, which does not come before its own section {ids[pid]}")
        for m in re.finditer(r"Assumes: ([^|]*)", notes):
            cited = re.match(r"K ≤ (\d+)\.", m.group(1))
            if not cited:
                out.append(f"{key_name}: {pid}: write 'Assumes: K ≤ 11800.' (one code of docs/assumed-knowledge/skills.md, a period at the end)")
            elif int(cited.group(1)) not in codes:
                out.append(f"{key_name}: {pid} assumes K ≤ {cited.group(1)}, which is not a code of docs/assumed-knowledge/skills.md")
    return out


def main():
    problems = []
    books = {module_number(p): p for p in student_notebooks()}
    keys = {problem_bank_module(p): p for p in problem_bank_keys()}
    banks = problem_bank_notebooks()
    total = 0
    # every section of every bank: a problem may also use a section of an earlier module's bank
    every = set()
    for path in banks:
        every |= {SECTION.match(title).group(0)[:-2] for level, title in current_sections(load(path)["cells"])
                  if level == 3 and SECTION.match(title)}
    for path in banks:
        module = problem_bank_module(path)
        cells = load(path)["cells"]
        mine = current_sections(cells)
        if module not in books:
            problems.append(f"{path.name}: there is no Module {module} notebook for it to follow")
        else:
            problems += compare_sections(path.name, book_sections(load(books[module])["cells"]), mine, books[module].name)
        found, ids = problems_of(path, cells, module)
        problems += found
        total += len(ids)
        key = keys.get(module)
        if key is None:
            problems.append(f"{path.name}: no answer key, part_{module}_problem_bank_teacher_key.ipynb")
            continue
        key_cells = load(key)["cells"]
        problems += compare_sections(key.name, mine, current_sections(key_cells, stop="Check the key"), path.name)
        rows = KEY_ROW.findall("\n".join(text(c) for c in key_cells if c["cell_type"] == "markdown"))
        problems += key_problems(key.name, rows, ids, every, assumed_codes())
    for module, key in keys.items():
        if module not in {problem_bank_module(p) for p in banks}:
            problems.append(f"{key.name}: a key without its problem bank, part_{module}_problem_bank.ipynb")
    if problems:
        fail(problems)
    print(f"problem bank: {len(banks)} notebooks follow their books; {total} problems, each with one key row")


if __name__ == "__main__":
    main()
