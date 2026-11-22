# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Shared fixtures: a throwaway project with a notebook, a page and a library file."""
import json
import sys
import textwrap
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))


def notebook(title="# Title", code="print(6 * 7)"):
    return {
        "cells": [
            {"cell_type": "markdown", "id": "title", "metadata": {}, "source": [title]},
            {"cell_type": "code", "id": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": [code]},
        ],
        "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}},
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write_notebook(path, nb):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(nb, indent=1))


# A stand-in for a real executor: copies the source to OUT_DIR and adds an
# output to every code cell; fails if the notebook contains the word FAIL.
FAKE_EXECUTOR = textwrap.dedent('''
    import json, sys
    from pathlib import Path
    source, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    nb = json.loads(source.read_text())
    if "FAIL" in source.read_text():
        print("Traceback: a cell failed on purpose")
        sys.exit(1)
    for cell in nb["cells"]:
        if cell["cell_type"] == "code":
            cell["outputs"] = [{"output_type": "stream", "name": "stdout", "text": ["EXECUTED\\n"]}]
    (out_dir / source.name).write_text(json.dumps(nb))
''')


@pytest.fixture
def project(tmp_path):
    """root/ with notebooks/a.ipynb, notebooks/b.ipynb, page.qmd, lib/helper.py and live.toml."""
    root = tmp_path / "root"
    write_notebook(root / "notebooks" / "a.ipynb", notebook("# A"))
    write_notebook(root / "notebooks" / "b.ipynb", notebook("# B"))
    (root / "page.qmd").write_text("---\ntitle: page\n---\nHello.\n")
    (root / "lib").mkdir()
    (root / "lib" / "helper.py").write_text("X = 1\n")
    (root / "fake_execute.py").write_text(FAKE_EXECUTOR)
    (root / "live.toml").write_text(textwrap.dedent('''
        stage = ".build/preview"
        notebooks = ["notebooks/*.ipynb"]
        copy = ["*.qmd"]
        rerun_all = ["lib/**/*.py"]
        execute = ["{python}", "fake_execute.py", "{source}", "{out_dir}"]
        poll = 0.1
    '''))
    return root
