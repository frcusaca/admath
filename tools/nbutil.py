# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Small helpers shared by the notebook tools. Standard library only."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS = ROOT / "notebooks"


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save(path, nb):
    """Write in Jupyter's own format (indent 1, UTF-8), so diffs stay small."""
    Path(path).write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def text(cell):
    src = cell.get("source", "")
    return "".join(src) if isinstance(src, list) else src


def set_text(cell, value):
    lines = value.splitlines(keepends=True)
    cell["source"] = lines


def is_teacher(path):
    return "teacher" in Path(path).stem


def module_number(path):
    """'00_vectors....ipynb' -> 0. None if the name does not start with digits and '_'."""
    m = re.match(r"(\d+)_", Path(path).name)
    return int(m.group(1)) if m else None


def student_notebooks():
    return sorted(p for p in NOTEBOOKS.glob("[0-9]*_*.ipynb") if not is_teacher(p))


def teacher_notebooks():
    return sorted(p for p in NOTEBOOKS.glob("[0-9]*_*.ipynb") if is_teacher(p))


def problem_bank_notebooks():
    """The Admath worksheet problem bank, one notebook per module: part_N_problem_bank.ipynb (never a key)."""
    return sorted((p for p in NOTEBOOKS.glob("part_*_problem_bank.ipynb") if not is_teacher(p)), key=problem_bank_module)


def problem_bank_keys():
    """The problem bank's answer keys: part_N_problem_bank_teacher_key.ipynb."""
    return sorted(NOTEBOOKS.glob("part_*_problem_bank_teacher_key.ipynb"), key=problem_bank_module)


def problem_bank_module(path):
    """'part_3_problem_bank.ipynb' (or its key) -> 3. None if the name is not a problem bank's."""
    m = re.match(r"part_(\d+)_problem_bank", Path(path).name)
    return int(m.group(1)) if m else None


def assignment_notebooks():
    """The Admath worksheet assignments, generated from the bank: part_N_worksheet_assignments.ipynb (never a key)."""
    return sorted(NOTEBOOKS.glob("part_*_worksheet_assignments.ipynb"), key=assignment_module)


def assignment_keys():
    """The worksheet assignments' answer keys: part_N_worksheet_assignments_teacher_key.ipynb."""
    return sorted(NOTEBOOKS.glob("part_*_worksheet_assignments_teacher_key.ipynb"), key=assignment_module)


def assignment_module(path):
    """'part_3_worksheet_assignments.ipynb' (or its key) -> 3. None if the name is not an assignments notebook's."""
    m = re.match(r"part_(\d+)_worksheet_assignments", Path(path).name)
    return int(m.group(1)) if m else None


def appendix_notebooks():
    """The book's appendices, generated (make_appendix.py): *_appendix.ipynb, markdown only."""
    return sorted(NOTEBOOKS.glob("*_appendix.ipynb"))


def is_appendix(path):
    return Path(path).stem.endswith("_appendix")


def all_notebooks():
    """Every notebook: the lessons and teacher guides, the problem bank and its keys, the assignments and theirs, then the appendices."""
    return (sorted(NOTEBOOKS.glob("[0-9]*_*.ipynb")) + problem_bank_notebooks() + problem_bank_keys()
            + assignment_notebooks() + assignment_keys() + appendix_notebooks())


def course_config():
    import tomllib

    return tomllib.loads((ROOT / "course.toml").read_text(encoding="utf-8"))


def fail(messages):
    for m in messages:
        print("FAIL:", m, file=sys.stderr)
    sys.exit(1)
