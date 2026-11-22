# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The built-in executor (R-EXEC-3). The real run needs a Jupyter kernel."""
import json
import os
import subprocess
import sys

import pytest

from conftest import SRC, notebook, write_notebook
from notebook_live_preview.execute import kernel_environment

EXECUTE = SRC / "notebook_live_preview" / "execute.py"


def test_kernel_environment():
    env = kernel_environment({"MPLBACKEND": "Agg", "HOME": "/h"}, ["MPLBACKEND", "NOT_SET"], ["SHOW=1", "EMPTY="])
    assert env == {"HOME": "/h", "SHOW": "1", "EMPTY": ""}
    with pytest.raises(SystemExit):
        kernel_environment({}, [], ["no-equals-sign"])


def test_refuses_to_write_over_the_source(tmp_path):
    write_notebook(tmp_path / "a.ipynb", notebook())
    result = subprocess.run([sys.executable, str(EXECUTE), str(tmp_path / "a.ipynb"), str(tmp_path)],
                            capture_output=True, text=True)
    assert result.returncode != 0 and "refusing" in result.stderr


def test_executes_into_another_folder_with_the_kernel_environment(tmp_path):
    pytest.importorskip("nbclient")
    pytest.importorskip("ipykernel")
    source = tmp_path / "a.ipynb"
    code = "import os\nprint(os.environ.get('SHOW'), os.environ.get('MPLBACKEND'))"
    write_notebook(source, notebook(code=code))
    before = source.read_bytes()
    (tmp_path / "out").mkdir()
    result = subprocess.run(
        [sys.executable, str(EXECUTE), "--unset", "MPLBACKEND", "--set", "SHOW=yes", str(source), str(tmp_path / "out")],
        capture_output=True, text=True, timeout=120, env={**os.environ, "MPLBACKEND": "Agg"},
    )
    assert result.returncode == 0, result.stderr
    out = json.loads((tmp_path / "out" / "a.ipynb").read_text())
    printed = "".join(out["cells"][1]["outputs"][0]["text"])
    # --set reached the kernel; MPLBACKEND=Agg did not (ipykernel may set its own inline backend)
    assert printed.startswith("yes ") and "Agg" not in printed
    assert source.read_bytes() == before


def test_a_failing_cell_fails(tmp_path):
    pytest.importorskip("nbclient")
    pytest.importorskip("ipykernel")
    write_notebook(tmp_path / "a.ipynb", notebook(code="1 / 0"))
    (tmp_path / "out").mkdir()
    result = subprocess.run([sys.executable, str(EXECUTE), str(tmp_path / "a.ipynb"), str(tmp_path / "out")],
                            capture_output=True, text=True, timeout=120)
    assert result.returncode == 1 and "ZeroDivisionError" in result.stderr
    assert not (tmp_path / "out" / "a.ipynb").exists()
