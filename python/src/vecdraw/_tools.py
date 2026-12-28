# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Unit tests for the tools you build in one part and use in a later one.

The setup cell puts two helpers in your notebook:

    check_tool("supply", supply(1, 1), [6, 3])
        At the end of the cell where you build a tool. If the tool gives the
        right answer, it says so and remembers that the tool works. If not,
        it stops with a red error that says what went wrong.

    needs_tool("supply", "Part 3.3")
        At the top of a later cell that uses the tool. If the tool has not
        passed its check, the cell stops right there with a red error that
        tells you which part to finish first.

They remember which tools work until the notebook restarts. After a
restart, run the cell that builds the tool again.

"Run all" must get to the end of the notebook, even before you have built the
tool. So the first time a cell's code runs, a check that fails only shows its
red message, and the cell goes on. Run the same cell again, and it stops.
"""
import numpy as np

from vecdraw import _blank
from vecdraw import _predict

_working = {}      # tool name -> True once its checks pass, False after one fails
_cell = {"code": None, "run": 0}   # the cell that is running now, and a number for this run
_warned = {}       # fingerprint of a cell's code -> the run in which it showed its red message


class NotFinishedYet(Exception):
    """A tool that a later part needs does not work yet."""


def _same(got, want):
    """True if got and want are the same number, vector or answer."""
    try:
        return bool(np.allclose(got, want))      # numbers and vectors, allowing tiny rounding
    except (TypeError, ValueError):
        return got == want                       # words, True and False, ...


def note_cell(info):
    """Called before every cell runs (the setup registers it): remember which cell it is."""
    _cell["code"] = _predict.fingerprint(info.raw_cell)
    _cell["run"] += 1


def _stop(message):
    """Stop the cell with a red error, except in a build, where nobody fills the cell in.

    The first run of a cell's code only shows the red message, so that "Run all"
    goes on to the end; from the second run on, the cell stops.
    """
    import sys
    if _predict.always_run():
        print(message + "  (A build only shows this; in your notebook the cell stops here.)")
        return
    code = _cell["code"]
    if code is not None and code not in _warned:
        _warned[code] = _cell["run"]                 # its first run: show the message, go on
        print(message, file=sys.stderr)              # red, like a stop
        return
    if code is not None and _warned[code] == _cell["run"]:
        return                                       # the same first run: one message is enough
    raise NotFinishedYet(message)


def check_tool(name, got, want):
    """One unit test: the tool called name gave got, and it should give want."""
    if _blank.holds_blank(got) or not _same(got, want):
        _working[name] = False
        _stop(f"Not finished yet: {name} should give {want}, but it gives {got}. "
              "Finish this cell, then run it again.")
        return
    if _working.get(name) is not False:          # a failed check earlier in this run stays failed
        _working[name] = True
    print(f"✓ {name} works: it gives {want}.")


def needs_tool(name, where):
    """Stop this cell unless the tool called name has passed its checks."""
    if not _working.get(name):
        _stop(f"This cell needs {name}, which does not work yet. "
              f"Go back to {where}, finish {name} and run its cell (it ends with a check), then come back.")


def show_red(shell, etype, value, tb, tb_offset=None):
    """How the notebook shows a NotFinishedYet: just the message, in red, no code dump."""
    import sys
    print("Stopped: " + str(value), file=sys.stderr)      # Jupyter and Colab show this in red
    return None
