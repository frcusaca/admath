# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Notebook helpers for "predict, then run".

The setup cell loads them with  %load_ext vecdraw._predict

    %guess_first 2 * a
        The first time, it asks for your guess and shows nothing.
        Run the cell again to see the answer.

    %%guess_first
    ...the cell's code...
        The same for a whole cell. The first time, the cell runs, but its
        prints and pictures stay hidden, and it asks for your guess. Run the
        cell again to see them. "Run all" is that first time for every cell.
        No other cell uses the names it makes: a cell that needs a value
        sets it itself, or a plain cell above sets it.

    %%your_turn 0.5.0
    ...your code...
        The cell runs only after you change it. 0.5.0 is the exercise's
        name: Module 0, Part 0.5, the first "Your turn" in that part
        (indexed from 0, like the parts).

Loading them also puts the blank, ___, in the notebook (see _blank.py), and
check_tool and needs_tool (see _tools.py).

They remember what they have seen until the notebook restarts. The memory
lives here, in this module, never among your own variables. The module's
name starts with "_" so that `from vecdraw import *` does not copy it.
"""
import hashlib
import io
import os
import tokenize

# The course's build tools set this to "1", so the website and the PDFs show
# every answer instead of the "guess first" messages.
ALWAYS_RUN = "VECDRAW_ALWAYS_RUN"

GUESS_MESSAGE = "Make your guess first: what will this be? Say it out loud, then run this cell again."
YOUR_TURN_MESSAGE = (
    "Your turn! Make a change and answer the question. "
    "This cell runs once you have changed something. (Changing only a # note does not count.)"
)
# Shown from the second unchanged run on, for a kid who already changed the cell
# before the notebook restarted, or who wants to see the example run as it is.
YOUR_TURN_TIP = "To run it anyway, add or delete a ; at the end of a line, and run again."

_guessed = set()      # the expressions that already asked for a guess
_guessed_cells = set()  # fingerprints of the %%guess_first cells that already asked
_originals = {}       # exercise name -> fingerprint of its code the first time it ran
_waited = set()       # the exercises that already showed their message once


def always_run():
    return os.environ.get(ALWAYS_RUN) == "1"


def fingerprint(code):
    """A short code for what the cell *does*: spaces, blank lines and # notes do not count."""
    pieces = []
    try:
        for token in tokenize.generate_tokens(io.StringIO(code).readline):
            if token.type in (tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.ENDMARKER):
                continue
            if token.type in (tokenize.INDENT, tokenize.DEDENT):
                pieces.append(tokenize.tok_name[token.type])     # the depth, not the number of spaces
            else:
                pieces.append(token.string)
    except (tokenize.TokenError, SyntaxError):
        # Half-typed code that Python cannot read yet: compare the lines instead.
        pieces = [line.strip() for line in code.splitlines() if line.strip()]
    return hashlib.sha256("\n".join(pieces).encode()).hexdigest()[:16]


def exercise_name(line):
    name = line.strip().strip("\"'")
    if not name:
        raise ValueError('Give the exercise its name, like this:  %%your_turn 0.5.0')
    return name


def guess_first(line):
    """Line magic. The first run asks for a guess; the next run shows the value."""
    from IPython import get_ipython

    expression = line.strip()
    if not always_run() and expression not in _guessed:
        _guessed.add(expression)
        print(GUESS_MESSAGE)
        return None
    return get_ipython().ev(expression)


class CellStopped(Exception):
    """A %%guess_first cell had an error. Python has already shown it above."""


def run_shown(cell):
    """Run the cell's code with its output shown. If it breaks, stop the cell too."""
    from IPython import get_ipython

    result = get_ipython().run_cell(cell)
    if not result.success:
        # Python already showed the error. Stopping this cell too makes "Run all"
        # stop here, as it would without the magic.
        raise CellStopped("this cell has an error: read the message above.")


def guess_first_cell(line, cell):
    """Cell magic. The first run runs the cell but hides its output; the next run shows it."""
    from IPython import get_ipython
    from IPython.utils.capture import capture_output

    now = fingerprint(cell)
    if always_run() or now in _guessed_cells:
        run_shown(cell)
        return
    _guessed_cells.add(now)
    plotly_sent = plotly_program_sent()
    with capture_output() as hidden:        # catches prints, pictures and the last value
        result = get_ipython().run_cell(cell)
    close_figures()                         # a picture left open would show up later
    set_plotly_program_sent(plotly_sent)    # the hidden run showed plotly's program to nobody
    if not result.success:
        hidden.show()                       # what the cell showed before it broke
        _guessed_cells.discard(now)
        raise CellStopped("this cell has an error: read the message above.")
    print(GUESS_MESSAGE)


def close_figures():
    """Close every open matplotlib picture, if matplotlib is in use."""
    import sys
    if "matplotlib.pyplot" in sys.modules:
        sys.modules["matplotlib.pyplot"].close("all")


def plotly_program_sent():
    """Has plot_tool already shown plotly's program in this notebook? (None: plot_tool not in use.)"""
    import sys
    figure = sys.modules.get("plot_tool._figure")
    if figure is None:
        return None
    return figure._plotly_program_sent


def set_plotly_program_sent(sent):
    import sys
    figure = sys.modules.get("plot_tool._figure")
    if figure is not None:
        figure._plotly_program_sent = bool(sent)


def your_turn(line, cell):
    """Cell magic. Runs the cell only after it differs from the first version it saw."""
    from IPython import get_ipython

    name = exercise_name(line)
    now = fingerprint(cell)
    if name not in _originals:
        _originals[name] = now
    if not always_run() and now == _originals[name]:
        print(YOUR_TURN_MESSAGE)
        if name in _waited:
            print(YOUR_TURN_TIP)
        _waited.add(name)
        return
    result = get_ipython().run_cell(cell)
    if always_run() and not result.success:
        # In a build, a broken exercise must stop the build, not just print an error.
        raise result.error_in_exec or result.error_before_exec


def load_ipython_extension(ipython):
    """Called by %load_ext vecdraw._predict."""
    from vecdraw import _blank

    ipython.register_magic_function(guess_first, "line", "guess_first")
    ipython.register_magic_function(guess_first_cell, "cell", "guess_first")
    ipython.register_magic_function(your_turn, "cell", "your_turn")
    # The blank for exercises. IPython keeps old outputs in _, __ and ___, but
    # never overwrites a ___ set here.
    ipython.push({"___": _blank.BLANK})
    # Unit tests for tools a kid builds in one part and uses in a later one.
    from vecdraw import _tools
    ipython.push({"check_tool": _tools.check_tool, "needs_tool": _tools.needs_tool})
    ipython.set_custom_exc((_tools.NotFinishedYet, CellStopped), _tools.show_red)   # a short red message, no traceback
    # check_tool and needs_tool need to know which cell is running (see _tools.py).
    unload_ipython_extension(ipython)
    ipython.events.register("pre_run_cell", _tools.note_cell)


def unload_ipython_extension(ipython):
    """Called by %reload_ext before it loads this again: forget the old hook."""
    from vecdraw import _tools
    try:
        ipython.events.unregister("pre_run_cell", _tools.note_cell)
    except ValueError:
        pass                                # it was not registered
