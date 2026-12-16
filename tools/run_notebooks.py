# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Execute notebooks from top to bottom and fail on the first error.

    python tools/run_notebooks.py                     every notebook
    python tools/run_notebooks.py notebooks/00_*      just these
    python tools/run_notebooks.py --write DIR         also save the executed copies in DIR

Nothing is ever written back to notebooks/: the committed notebooks keep no
outputs. (--write is how the site build gets executed notebooks; see stage_site.py.)
For a teacher guide, the cell under the "Check the key" heading must also
print "All N checks passed.". The kernel runs with VECDRAW_ALWAYS_RUN=1, so
%guess_first and %%your_turn cells show their answers (see vecdraw/_predict.py),
and with TQDM_DISABLE=1, so tqdm draws no progress bars.

Notebooks run a few at a time (NOTEBOOK_JOBS, default 4; 1 runs them one by one):
each has its own kernel, and more at once would run into this slot's process limit
(AGENTS.md, Gotchas, OpenBLAS).
"""
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

from nbutil import NOTEBOOKS, all_notebooks, is_appendix, is_teacher, text

CHECK_HEADING = re.compile(r"^#+\s*Check the key", re.MULTILINE)
CHECK_PASSED = re.compile(r"All (\d+) checks passed\.")


def stdout_of(cell):
    return "".join(o.get("text", "") for o in cell.get("outputs", []) if o.get("output_type") == "stream")


def check_the_key(nb, name):
    """The answer key's self-check must exist and pass."""
    cells = nb.cells
    for i, cell in enumerate(cells):
        if cell.cell_type == "markdown" and CHECK_HEADING.search(text(cell)):
            for nxt in cells[i + 1 :]:
                if nxt.cell_type == "code":
                    m = CHECK_PASSED.search(stdout_of(nxt))
                    if not m:
                        return f"{name}: the 'Check the key' cell did not print 'All N checks passed.'"
                    print(f"    answer key: {m.group(0)}")
                    return None
    return f"{name}: no 'Check the key' section found"


def run(path, write_to=None):
    nb = nbformat.read(path, as_version=4)
    # The kernel talks over TCP on 127.0.0.1 only. (IPC would avoid the kernel's
    # "running over TCP" warning, but its socket file lives in the working directory
    # and deep checkouts exceed the 108-character limit on socket paths.)
    client = NotebookClient(
        nb,
        timeout=180,
        kernel_name="python3",
        resources={"metadata": {"path": str(NOTEBOOKS)}},   # run from notebooks/, like Jupyter would
    )
    # The kernel gets our environment minus MPLBACKEND. The Makefile exports
    # MPLBACKEND=Agg (no windows for tests and tools), but a kernel that inherits it
    # never switches to the inline backend that Jupyter and Colab use: plt.show()
    # then warns "FigureCanvasAgg is non-interactive" and no figure reaches the
    # executed notebook. Without it, ipykernel picks the inline backend itself.
    kernel_env = dict(os.environ)
    kernel_env.pop("MPLBACKEND", None)
    # %guess_first and %%your_turn (vecdraw._predict) hold back answers until a kid
    # has guessed or changed the code. A build has no kid: show every answer, and
    # let a broken exercise fail the run.
    kernel_env["VECDRAW_ALWAYS_RUN"] = "1"
    # tqdm's progress bars (Part 0.5's long loop) are for a kid who waits; a
    # built page would only show their last line as error-red text. TQDM_DISABLE
    # turns every bar off. Without ipywidgets, `tqdm.auto` also warns "IProgress
    # not found" with this computer's path to tqdm in it; that must not reach a page.
    kernel_env["TQDM_DISABLE"] = "1"
    kernel_env["PYTHONWARNINGS"] = "ignore:IProgress not found"
    start = time.time()
    try:
        client.execute(env=kernel_env)
    except CellExecutionError as err:
        first_lines = "\n".join(str(err).splitlines()[:40])
        return f"{path.name}: a cell raised an error\n{first_lines}"
    print(f"  ok   {path.name}  ({time.time() - start:.1f}s, {len(nb.cells)} cells)")
    if write_to is not None:
        nbformat.write(nb, str(Path(write_to) / path.name))
    if is_teacher(path) and not is_appendix(path):   # an appendix has no code, so no key to check
        return check_the_key(nb, path.name)
    return None


def main():
    args = sys.argv[1:]
    write_to = None
    if "--write" in args:
        at = args.index("--write")
        write_to = Path(args[at + 1]).resolve()
        if write_to == NOTEBOOKS.resolve():
            sys.exit("refusing to write executed notebooks over the sources in notebooks/")
        write_to.mkdir(parents=True, exist_ok=True)
        del args[at : at + 2]
    paths = [Path(p).resolve() for p in args] or all_notebooks()
    jobs = max(1, int(os.environ.get("NOTEBOOK_JOBS", "4")))
    failures = []
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        # each notebook runs in its own kernel; results come back in the order given
        for path, problem in zip(paths, pool.map(lambda p: run(p, write_to), paths)):
            if problem:
                print(f"  FAIL {problem}", file=sys.stderr)
                failures.append(path.name)
    if failures:
        print(f"{len(failures)} of {len(paths)} notebooks failed: {', '.join(failures)}", file=sys.stderr)
        sys.exit(1)
    print(f"all {len(paths)} notebooks executed without error")


if __name__ == "__main__":
    main()
