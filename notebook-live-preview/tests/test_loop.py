# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The watch loop end to end, with a stand-in for `quarto preview` (R-PREV-*, R-WATCH-3)."""
import json
import os
import queue
import signal
import subprocess
import sys
import threading
import time

import pytest

from conftest import SRC, notebook, write_notebook

FAKE_QUARTO = """#!/bin/sh
# stands in for `quarto preview`: says it watches, then waits
echo "$$" > ../quarto.pid
echo "Watching files for changes"
exec sleep 120
"""


def wait_for(lines, text, seconds=30):
    """Read output lines until one contains text; return everything read."""
    seen = []
    end = time.time() + seconds
    while time.time() < end:
        try:
            line = lines.get(timeout=0.2)
        except queue.Empty:
            continue
        seen.append(line)
        if text in line:
            return seen
    raise AssertionError(f"no {text!r} within {seconds} s; got:\n{''.join(seen)}")


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX shell and signals")
def test_watch_execute_and_stop(project):
    fake = project / "fake_quarto.sh"
    fake.write_text(FAKE_QUARTO)
    fake.chmod(0o755)
    with open(project / "live.toml", "a") as f:
        f.write('quarto = "./fake_quarto.sh"\n')
    env = {**os.environ, "PYTHONPATH": str(SRC)}
    process = subprocess.Popen(
        [sys.executable, "-m", "notebook_live_preview", "--config", str(project / "live.toml")],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env,
    )
    lines = queue.Queue()
    threading.Thread(target=lambda: [lines.put(line) for line in process.stdout], daemon=True).start()
    try:
        wait_for(lines, "touched 2 file(s)")            # both executions, staged while "starting"
        stage = project / ".build" / "preview"
        assert "still being executed" not in (stage / "notebooks" / "a.ipynb").read_text()
        write_notebook(project / "notebooks" / "a.ipynb", notebook("# A, edited"))
        seen = wait_for(lines, "executed notebooks/a.ipynb")
        assert not any("notebooks/b.ipynb" in line for line in seen)
        staged = json.loads((stage / "notebooks" / "a.ipynb").read_text())
        assert staged["cells"][0]["source"] == ["# A, edited"]
        assert staged["cells"][1]["outputs"]
        quarto_pid = int((project / ".build" / "quarto.pid").read_text())
        process.send_signal(signal.SIGTERM)
        assert process.wait(timeout=20) == 130
        time.sleep(0.5)
        with pytest.raises(ProcessLookupError):
            os.kill(quarto_pid, 0)                       # the preview was stopped too
    finally:
        if process.poll() is None:
            process.kill()


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX shell and signals")
def test_a_new_notebook_while_watching_refreshes_the_listing_page(project):
    """The bug of 2026-11-25: a new notebook appeared, but the index page kept the old list."""
    fake = project / "fake_quarto.sh"
    fake.write_text(FAKE_QUARTO)
    fake.chmod(0o755)
    with open(project / "live.toml", "a") as f:
        f.write('quarto = "./fake_quarto.sh"\nlisting_pages = ["page.qmd"]\nrestage_neighbours = true\n')
    env = {**os.environ, "PYTHONPATH": str(SRC)}
    process = subprocess.Popen(
        [sys.executable, "-m", "notebook_live_preview", "--config", str(project / "live.toml")],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env,
    )
    lines = queue.Queue()
    threading.Thread(target=lambda: [lines.put(line) for line in process.stdout], daemon=True).start()
    try:
        wait_for(lines, "touched")
        page = project / ".build" / "preview" / "page.qmd"
        os.utime(page, ns=(1, 1))
        write_notebook(project / "notebooks" / "c.ipynb", notebook("# C"))
        seen = "".join(wait_for(lines, "refreshed page.qmd"))
        assert "execute  notebooks/b.ipynb  (next to notebooks/c.ipynb)" in seen
        assert seen.index("executed notebooks/c.ipynb") < seen.index("refreshed page.qmd")
        assert "notebooks/a.ipynb" not in seen
        assert page.stat().st_mtime_ns > 1
        process.send_signal(signal.SIGTERM)
        assert process.wait(timeout=20) == 130
    finally:
        if process.poll() is None:
            process.kill()
