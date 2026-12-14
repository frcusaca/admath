# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Generate the Admath worksheet assignments from the Admath worksheet problem bank.

    python tools/make_assignments.py                  write every module's assignments and key
    python tools/make_assignments.py --check          fail if a committed one differs from a fresh run
    python tools/make_assignments.py --print-summary  how often each bank problem is used
    (--notebooks DIR reads and writes another notebooks folder, for the tests)

For each module N with a bank, notebooks/part_N_problem_bank.ipynb and its key,
this writes notebooks/part_N_worksheet_assignments.ipynb (one assignment per
deepest section: Old, review from every earlier section, and New, from the
section itself) and notebooks/part_N_worksheet_assignments_teacher_key.ipynb.
One draw runs through every module's sections in order, so a new module's bank
leaves the earlier modules' assignments as they are. The seed and the sizes are
in tools/assignments.toml (AGENTS.md, Style, "The Admath worksheet assignments").

--check fails when a committed notebook is missing or differs from a fresh run
(cell types, ids and sources; outputs are stripped anyway), or when a problem's
section, or a section its key row says it "Also uses", comes after its assignment.
"""
import re
import sys
from pathlib import Path

import assignments as asg
from nbutil import NOTEBOOKS, course_config, fail, load, save, text
from sync_setup import bank_nav_html, colab_link, place_skip, practice_what


def module_of(path, kind):
    m = re.match(rf"part_(\d+)_{kind}", Path(path).name)
    return int(m.group(1)) if m else None


def book_of(notebooks, module):
    """Module `module`'s notebook, the book."""
    for path in sorted(notebooks.glob(f"{module:02d}_*.ipynb")):
        if "teacher" not in path.stem:
            return path
    raise SystemExit(f"no book for Module {module} in {notebooks}")


def book_title(book):
    """'# Module 0: Vectors, ...' in the book's first cell -> 'Vectors, ...'."""
    first = text(load(book)["cells"][0]).splitlines()[0].lstrip("# ").strip()
    return first.split(": ", 1)[1] if ": " in first else first


def banks(notebooks):
    """[(module, bank path, key path)], modules in order."""
    out = []
    for path in notebooks.glob("part_*_problem_bank.ipynb"):
        module = module_of(path, "problem_bank")
        out.append((module, path, notebooks / f"part_{module}_problem_bank_teacher_key.ipynb"))
    return sorted(out)


def paths_for(notebooks, module):
    return (notebooks / f"part_{module}_worksheet_assignments.ipynb",
            notebooks / f"part_{module}_worksheet_assignments_teacher_key.ipynb")


def draw_all(notebooks):
    """[(module, its sections, its assignments)] and every section, after one draw through all modules."""
    settings = asg.load_settings()
    found = []
    every = []
    for module, bank, key in banks(notebooks):
        sections = asg.read_bank(bank, key)
        found.append((module, sections))
        every += sections
    drawn = asg.draw(every, settings["seed"], settings["new"], settings["old"])
    by_module = []
    for module, sections in found:
        mine = [a for a in drawn if a.section.sid[0] == module]
        by_module.append((module, sections, mine))
    return by_module, every


def generate(notebooks=NOTEBOOKS, drawn=None):
    """{path: notebook} for every module's assignments and key. drawn: draw_all's result, if already made."""
    notebooks = Path(notebooks)
    by_module, every = drawn or draw_all(notebooks)
    repo = course_config()["repository"]
    out = {}
    for module, sections, mine in by_module:
        book = book_of(notebooks, module)
        title = book_title(book)
        sheet, key = paths_for(notebooks, module)
        # the link back to the book, written exactly as sync_setup.py writes it
        strip = bank_nav_html(book, link=lambda q: colab_link(q, repo), what=practice_what(sheet))
        bank = load(notebooks / f"part_{module}_problem_bank.ipynb")
        bank_key = load(notebooks / f"part_{module}_problem_bank_teacher_key.ipynb")
        out[sheet] = asg.render_assignments(module, title, mine, bank, every, strip)
        place_skip(out[sheet])   # the skip-the-setup line and its anchor, as sync_setup.py writes them
        out[key] = asg.render_key(module, title, mine, asg.summary_text(asg.summary(mine)), bank_key, every)
    return out


def late(by_module):
    """Problems whose section, or a section they also use, comes after their assignment's."""
    problems = []
    for _, _, mine in by_module:
        for a in mine:
            for aid, p, _ in asg.numbered(a):
                uses = [p.section]
                for m in re.finditer(r"Also uses: ([0-9., ]+)\.", p.notes):
                    uses += [tuple(int(x) for x in sid.split(".")) for sid in m.group(1).split(", ")]
                for sid in uses:
                    if sid > a.section.sid:
                        problems.append(f"{aid} ({p.pid}) needs section {asg.sid_text(sid)}, "
                                        f"which comes after its assignment, {asg.sid_text(a.section.sid)}")
    return problems


def cells_of(nb):
    return [(c["cell_type"], c.get("id"), text(c)) for c in nb["cells"]]


def differences(path, want):
    """The first way the committed notebook at path differs from want, or None."""
    if not path.exists():
        return f"{path.name} is missing (run `make assignments`)"
    have = cells_of(load(path))
    wanted = cells_of(want)
    for i, (h, w) in enumerate(zip(have, wanted)):
        if h != w:
            return f"{path.name}: cell {w[1]} (cell {i}) differs from a fresh run (run `make assignments`; never edit it by hand)"
    if len(have) != len(wanted):
        return f"{path.name} has {len(have)} cells, a fresh run {len(wanted)} (run `make assignments`)"
    return None


def counts_line(by_module):
    every = [a for _, _, mine in by_module for a in mine]
    numbers = asg.summary(every)
    modules = f"{len(by_module)} module" + ("" if len(by_module) == 1 else "s")
    return (f"assignments: {numbers['assignments']} assignments in {modules}, "
            f"{numbers['drawn']} problems drawn, {numbers['reuses']} reuses")


def print_summary(by_module):
    for module, sections, mine in by_module:
        n = asg.summary(mine)
        print(f"Module {module}: {n['assignments']} assignments, {n['drawn']} problems drawn "
              f"({n['old']} Old, {n['new']} New) from {n['bank']} bank problems; "
              f"{n['reuses']} reuses, {n['never']} never used, at most {n['most']} uses of one problem")


def main():
    args = sys.argv[1:]
    notebooks = NOTEBOOKS
    if "--notebooks" in args:
        at = args.index("--notebooks")
        notebooks = Path(args[at + 1])
        del args[at:at + 2]
    notebooks = Path(notebooks)
    drawn = draw_all(notebooks)
    by_module = drawn[0]
    if "--print-summary" in args:
        print_summary(by_module)
        return
    fresh = generate(notebooks, drawn)
    if "--check" in args:
        problems = late(by_module)
        for path, nb in fresh.items():
            found = differences(path, nb)
            if found:
                problems.append(found)
        for path in sorted(notebooks.glob("part_*_worksheet_assignments*.ipynb")):
            if path not in fresh:
                problems.append(f"{path.name} has no problem bank to come from")
        if problems:
            fail(problems)
    else:
        for path, nb in fresh.items():
            save(path, nb)
    print(counts_line(by_module))


if __name__ == "__main__":
    main()
