# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The %guess_first and %%your_turn magics, in a real IPython shell."""
import pytest

IPython = pytest.importorskip("IPython")
from IPython.core.interactiveshell import InteractiveShell

from vecdraw import _predict


@pytest.fixture
def shell(monkeypatch):
    monkeypatch.delenv(_predict.ALWAYS_RUN, raising=False)
    _predict._guessed.clear()
    _predict._guessed_cells.clear()
    _predict._originals.clear()
    _predict._waited.clear()
    sh = InteractiveShell.instance()
    sh.run_line_magic("load_ext", "vecdraw._predict")
    sh.user_ns["x"] = 3
    return sh


def test_guess_first_asks_once_then_answers(shell, capsys):
    assert shell.run_line_magic("guess_first", "x + 1") is None
    assert "guess" in capsys.readouterr().out
    assert shell.run_line_magic("guess_first", "x + 1") == 4
    assert shell.run_line_magic("guess_first", "x + 1") == 4


def test_guess_first_asks_again_for_a_new_expression(shell, capsys):
    shell.run_line_magic("guess_first", "x + 1")
    assert shell.run_line_magic("guess_first", "x + 2") is None


# %%guess_first: the same for a whole cell.

def test_guess_first_cell_runs_hidden_then_shows(shell, capsys):
    cell = "g = x * 5\nprint('g is', g)\ng + 1\n"
    result = shell.run_cell("%%guess_first\n" + cell)
    assert result.success
    out = capsys.readouterr().out
    assert _predict.GUESS_MESSAGE in out
    assert "g is" not in out and "16" not in out         # nothing of the cell shows
    assert shell.user_ns["g"] == 15                      # but it ran: g is there for later cells
    shell.run_cell("%%guess_first\n" + cell)
    out = capsys.readouterr().out
    assert "g is 15" in out and "16" in out
    assert _predict.GUESS_MESSAGE not in out


def test_guess_first_cell_hides_pictures_and_closes_them(shell):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from IPython.core.displaypub import CapturingDisplayPublisher
    shell.run_cell("%%guess_first\nfrom IPython.display import display\ndisplay('a picture')\n"
                   "import matplotlib.pyplot as plt\nplt.plot([1, 2])\n")
    assert plt.get_fignums() == []                       # no picture left open to leak into a later cell
    seen = CapturingDisplayPublisher()
    old, shell.display_pub = shell.display_pub, seen
    try:
        shell.run_cell("%%guess_first\nfrom IPython.display import display\ndisplay('a picture')\n"
                       "import matplotlib.pyplot as plt\nplt.plot([1, 2])\n")
    finally:
        shell.display_pub = old
        plt.close("all")
    assert any("a picture" in str(o) for o in seen.outputs)   # the second run shows it


def test_guess_first_cell_asks_again_when_the_code_changes(shell, capsys):
    shell.run_cell("%%guess_first\nprint('one')")
    shell.run_cell("%%guess_first\nprint('one')   # a note is not a change")
    assert "one" in capsys.readouterr().out
    shell.run_cell("%%guess_first\nprint('two')")
    out = capsys.readouterr().out
    assert "two" not in out and _predict.GUESS_MESSAGE in out


def test_guess_first_cell_shows_its_errors_and_stops(shell, capsys):
    result = shell.run_cell("%%guess_first\nprint('before')\n1 / 0\n")
    assert not result.success                            # "Run all" stops here, as without the magic
    out = capsys.readouterr()
    assert "before" in out.out and "ZeroDivisionError" in out.out + out.err
    assert _predict.GUESS_MESSAGE not in out.out
    assert not shell.run_cell("%%guess_first\nprint('before')\n1 / 0\n").success


def test_guess_first_cell_keeps_plotlys_program_for_the_shown_run(shell):
    from plot_tool import _figure
    _figure._plotly_program_sent = False
    shell.run_cell("%%guess_first\nfrom plot_tool import _figure\n_figure._plotly_program_sent = True\n")
    assert _figure._plotly_program_sent is False         # nobody saw it: the next picture sends it again


def test_builds_show_guess_first_cells_at_once(shell, monkeypatch, capsys):
    monkeypatch.setenv(_predict.ALWAYS_RUN, "1")
    shell.run_cell("%%guess_first\nprint('shown', x)")
    out = capsys.readouterr().out
    assert "shown 3" in out and _predict.GUESS_MESSAGE not in out
    assert not shell.run_cell("%%guess_first\n1 / 0").success     # a broken cell stops the build


def test_your_turn_waits_for_a_change(shell, capsys):
    shell.run_cell_magic("your_turn", "0.0.1", "y = 7\n")
    assert "y" not in shell.user_ns
    assert "Your turn" in capsys.readouterr().out
    shell.run_cell_magic("your_turn", "0.0.1", "y = 7\n")          # still unchanged
    assert "y" not in shell.user_ns
    shell.run_cell_magic("your_turn", "0.0.1", "y = 4\n")          # changed: it runs
    assert shell.user_ns["y"] == 4


def test_the_second_unchanged_run_tells_how_to_run_anyway(shell, capsys):
    shell.run_cell_magic("your_turn", "0.0.9", "k = 1\n")
    assert "anyway" not in capsys.readouterr().out
    shell.run_cell_magic("your_turn", "0.0.9", "k = 1\n")
    assert "anyway" in capsys.readouterr().out
    shell.run_cell_magic("your_turn", "0.0.9", "k = 1;\n")         # the tip works: add a ;
    assert shell.user_ns["k"] == 1


def test_notes_and_spacing_are_not_a_change(shell):
    shell.run_cell_magic("your_turn", "0.0.2", "z = [1, 2]   # change me\n")
    shell.run_cell_magic("your_turn", "0.0.2", "\n\nz = [1,2]       # I changed this note\n\n")
    assert "z" not in shell.user_ns


def test_a_hash_inside_a_string_is_code(shell):
    shell.run_cell_magic("your_turn", "0.0.3", 'color = "#ff0000"\n')
    shell.run_cell_magic("your_turn", "0.0.3", 'color = "#00ff00"\n')
    assert shell.user_ns["color"] == "#00ff00"


def test_names_keep_exercises_apart_and_quotes_are_optional(shell):
    shell.run_cell_magic("your_turn", '"0.0.4"', "a4 = 1\n")
    shell.run_cell_magic("your_turn", "0.0.5", "a5 = 1\n")
    shell.run_cell_magic("your_turn", "0.0.4", "a4 = 2\n")
    assert shell.user_ns["a4"] == 2
    assert "a5" not in shell.user_ns


def test_a_name_is_required(shell):
    with pytest.raises(ValueError):
        shell.run_cell_magic("your_turn", "", "q = 1\n")


def test_half_typed_code_still_counts_as_a_change(shell):
    shell.run_cell_magic("your_turn", "0.0.6", "w = (1, 2)\n")
    assert _predict.fingerprint("w = (1, 2\n") != _predict.fingerprint("w = (1, 2)\n")


def test_builds_always_run(shell, monkeypatch):
    monkeypatch.setenv(_predict.ALWAYS_RUN, "1")
    assert shell.run_line_magic("guess_first", "x * 2") == 6
    shell.run_cell_magic("your_turn", "0.0.7", "b7 = 1\n")
    assert shell.user_ns["b7"] == 1


def test_a_broken_exercise_stops_a_build(shell, monkeypatch):
    monkeypatch.setenv(_predict.ALWAYS_RUN, "1")
    with pytest.raises(ZeroDivisionError):
        shell.run_cell_magic("your_turn", "0.0.8", "1 / 0\n")


def test_loading_adds_no_names_for_the_kids(shell):
    before = set(shell.user_ns)
    shell.run_line_magic("reload_ext", "vecdraw._predict")
    shell.run_cell("from vecdraw import *")
    added = set(shell.user_ns) - before
    assert not {"_predict", "predict", "_guessed", "_originals", "guess_first", "your_turn"} & added
    assert not {"_blank", "Blank", "BLANK", "BLANK_MESSAGE", "holds_blank", "_got_blank"} & added
    assert "___" in shell.user_ns           # the one name it adds on purpose: the blank


def test_the_blank_prints_its_reminder_and_survives_outputs(shell, capsys):
    from vecdraw import _blank

    shell.run_cell('print("3 * 5 is", ___)')
    assert _blank.BLANK_MESSAGE in capsys.readouterr().out
    for n in range(4):                      # IPython moves old outputs through _, __ and ___
        shell.run_cell(str(n))
    assert shell.user_ns["___"] is _blank.BLANK


# check_tool and needs_tool: unit tests for tools built in one part and used later.

@pytest.fixture
def tools(shell):
    from vecdraw import _tools
    _tools._working.clear()
    _tools._warned.clear()
    return _tools


def test_the_setup_provides_check_tool_and_needs_tool(shell, tools):
    assert shell.user_ns["check_tool"] is tools.check_tool
    assert shell.user_ns["needs_tool"] is tools.needs_tool


def test_a_passing_check_lets_later_cells_use_the_tool(shell, tools, capsys):
    result = shell.run_cell("trip = lambda c: [c, 2 * c]\ncheck_tool('trip', trip(1), [1, 2])")
    assert result.success
    assert "trip works" in capsys.readouterr().out
    assert shell.run_cell("needs_tool('trip', 'Part 3.1')\nprint('ok')").success


def test_a_failing_check_stops_with_a_red_error(shell, tools, capsys):
    cell = "trip = lambda c: [c, c]\ncheck_tool('trip', trip(1), [1, 2])"
    shell.run_cell(cell)                                 # the first run only shows the message
    result = shell.run_cell(cell)                        # the second run of the same code stops
    assert not result.success
    assert isinstance(result.error_in_exec, tools.NotFinishedYet)
    assert "should give [1, 2], but it gives [1, 1]" in str(result.error_in_exec)
    shell.run_cell("needs_tool('trip', 'Part 3.1')")
    later = shell.run_cell("needs_tool('trip', 'Part 3.1')")
    assert not later.success
    assert "Go back to Part 3.1" in str(later.error_in_exec)


def test_one_failing_check_in_a_run_keeps_the_tool_unfinished(shell, tools):
    shell.run_cell("f = lambda c: c\ncheck_tool('f', f(0), 0)\ncheck_tool('f', f(1), 2)")
    shell.run_cell("needs_tool('f', 'Part 1.1')")
    assert not shell.run_cell("needs_tool('f', 'Part 1.1')").success


def test_a_blank_answer_is_not_finished(shell, tools):
    shell.run_cell("check_tool('f', ___, 3)")
    assert not shell.run_cell("check_tool('f', ___, 3)").success


def test_needs_tool_stops_when_the_tool_was_never_checked(shell, tools):
    shell.run_cell("needs_tool('trip', 'Part 3.1')")
    result = shell.run_cell("needs_tool('trip', 'Part 3.1')")
    assert isinstance(result.error_in_exec, tools.NotFinishedYet)


def test_run_all_gets_past_an_unfinished_tool(shell, tools, capsys):
    # The shipped skeleton fails its checks. Its first run, as in "Run all",
    # shows the red message once and goes on, and so does a later cell.
    built = shell.run_cell("trip = lambda c: [c, c]\ncheck_tool('trip', trip(1), [1, 2])\n"
                           "check_tool('trip', trip(2), [2, 4])\nprint('the cell went on')")
    assert built.success
    out = capsys.readouterr()
    assert out.err.count("Not finished yet") == 1        # one message, in red (stderr)
    assert "the cell went on" in out.out
    later = shell.run_cell("needs_tool('trip', 'Part 3.1')\nprint('later went on')")
    assert later.success
    out = capsys.readouterr()
    assert "Go back to Part 3.1" in out.err and "later went on" in out.out
    assert not shell.run_cell("needs_tool('trip', 'Part 3.1')\nprint('later went on')").success


def test_reloading_the_setup_keeps_one_cell_hook(shell, tools):
    shell.run_line_magic("reload_ext", "vecdraw._predict")
    shell.run_line_magic("reload_ext", "vecdraw._predict")
    hooks = [f for f in shell.events.callbacks["pre_run_cell"] if f is tools.note_cell]
    assert len(hooks) == 1


def test_a_build_only_prints(shell, tools, monkeypatch, capsys):
    monkeypatch.setenv(_predict.ALWAYS_RUN, "1")
    assert shell.run_cell("check_tool('f', 1, 2)").success
    assert shell.run_cell("needs_tool('f', 'Part 1.1')").success
    assert "in your notebook the cell stops here" in capsys.readouterr().out
