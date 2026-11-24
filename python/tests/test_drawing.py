# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import matplotlib.pyplot as plt
import numpy as np
import pytest

import vecdraw
from vecdraw import angle_between, draw_path, draw_vector, new_grid


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


def test_angle_between_known_angles():
    assert angle_between([4, 0], [3, 3]) == 45.0
    assert angle_between([3, 4], [-8, 6]) == 90.0
    assert angle_between([1, 0], [-1, 0]) == 180.0


def test_draw_vector_returns_tip():
    new_grid(6)
    tip = draw_vector([3, 4], start=(1, 1), label="a")
    assert np.allclose(tip, [4, 5])


def test_draw_path_ends_at_sum():
    new_grid(8)
    end = draw_path([[1, 2], [3, -1]], labels=["a", "b"])
    assert np.allclose(end, [4, 1])


def test_draw_path_does_not_name_a_leg_of_length_zero():
    # Module 1 starts with 0 minutes of each mode: no arrows, so no names
    # (they used to pile up on one spot, and only "b part" could be read).
    new_grid(8)
    end = draw_path([[0, 0], [0, 0], [1, 2]], labels=["a part", "b part", "c part"])
    shown = [text.get_text() for text in plt.gca().texts]
    assert shown == ["c part"]
    assert np.allclose(end, [1, 2])


def test_colors_list_is_shared_with_star_import():
    # Deep 6 asks kids to run COLORS[0] = "black" after `from vecdraw import *`.
    # That only works because both names point at the same list.
    namespace = {}
    exec("from vecdraw import *", namespace)
    assert namespace["COLORS"] is vecdraw.COLORS


def test_star_import_still_provides_np_and_plt():
    # The old %%writefile library leaked np and plt through `import *`;
    # notebooks may rely on that, so the package keeps it.
    namespace = {}
    exec("from vecdraw import *", namespace)
    assert namespace["np"] is np
    assert namespace["plt"] is plt
    assert callable(namespace["explore_angles"])


def test_every_old_function_is_still_there():
    for name in ["new_grid", "draw_vector", "draw_path", "draw_point", "draw_dots",
                 "draw_skewed_grid", "draw_digit", "draw_arrow", "draw_histogram", "angle_between", "show", "COLORS"]:
        assert hasattr(vecdraw, name), name


def test_draw_digit_numbers_each_bar_from_1_to_7():
    # The lesson's labeled digit: every bar shows its entry number, lit or not.
    vecdraw.draw_digit([0, 1, 1, 0, 0, 0, 0], numbers=True)
    ax = plt.gca()
    shown = []
    for t in ax.texts:
        shown.append(t.get_text())
    assert shown == ["1", "2", "3", "4", "5", "6", "7"]
    # entry 1 (the top bar) is written on the top bar, entry 7 on the middle one
    assert np.allclose(ax.texts[0].get_position(), (3.0, 9.6))
    assert np.allclose(ax.texts[6].get_position(), (3.0, 5.1))


def test_draw_digit_without_numbers_writes_nothing():
    vecdraw.draw_digit([1, 1, 1, 0, 0, 0, 0])
    assert len(plt.gca().texts) == 0


def test_the_blank_is_kind_in_every_drawing_function(capsys):
    from vecdraw import _blank

    blank = _blank.BLANK
    calls = [
        ("new_grid", lambda: vecdraw.new_grid(blank)),
        ("draw_vector", lambda: vecdraw.draw_vector(blank)),
        ("draw_vector", lambda: vecdraw.draw_vector([3, 4], start=[blank, 1])),
        ("draw_point", lambda: vecdraw.draw_point([blank, 2])),
        ("draw_path", lambda: vecdraw.draw_path([[1, 2], [blank, 1]])),
        ("draw_dots", lambda: vecdraw.draw_dots([[1, 2], [3, blank]])),
        ("draw_skewed_grid", lambda: vecdraw.draw_skewed_grid(blank, [0, 1])),
        ("angle_between", lambda: vecdraw.angle_between(np.array([blank, 4]), [1, 0])),
        ("draw_digit", lambda: vecdraw.draw_digit([1, 1, blank, 0, 0, 0, 0])),
        ("draw_histogram", lambda: vecdraw.draw_histogram([blank, blank, blank])),
    ]
    for name, call in calls:
        call()                              # no error
        out = capsys.readouterr().out
        assert out == name + " got a blank: " + _blank.BLANK_MESSAGE + "\n"


def test_a_tip_from_a_blank_is_a_blank_too(capsys):
    from vecdraw import _blank

    new_grid(6)
    tip = draw_vector([_blank.BLANK, 4])
    assert tip is _blank.BLANK
    draw_vector([1, 1], start=tip)           # still no error
    assert capsys.readouterr().out.count("got a blank") == 2


def test_arithmetic_on_a_blank_stays_a_blank():
    from vecdraw import _blank

    blank = _blank.BLANK
    assert blank + 1 is blank and 2 * blank is blank and -blank is blank
    assert blank(3) is blank and blank(1, 2) is blank      # a blank rule, like add_five = ___
    assert str(blank) == _blank.BLANK_MESSAGE == repr(blank)
    total = np.array([blank, 4]) + np.array([1, 2])
    assert total[0] is blank and total[1] == 6
    assert np.dot(np.array([blank, 4]), np.array([1, 2])) is blank


def test_numbers_are_not_blanks():
    from vecdraw import _blank

    assert not _blank.holds_blank(np.array([1.0, 2.0]))
    assert not _blank.holds_blank([[1, 2], (3, 4)])
    assert not _blank.holds_blank("___")


def test_draw_arrow_goes_from_one_point_to_another():
    new_grid(6)
    tip = vecdraw.draw_arrow([1, 2], [4, 6], label="move")
    assert np.allclose(tip, [4, 6])
    arrow = plt.gca().collections[-1]           # the quiver: starts at [1, 2], moves [3, 4]
    assert np.allclose(arrow.get_offsets()[0], [1, 2])
    assert np.allclose([arrow.U[0], arrow.V[0]], [3, 4])


def test_draw_arrow_answers_a_blank(capsys):
    from vecdraw import _blank

    new_grid(6)
    assert vecdraw.draw_arrow([0, 0], [_blank.BLANK, 3]) is _blank.BLANK
    assert "draw_arrow got a blank" in capsys.readouterr().out


def test_draw_histogram_always_uses_the_same_bars():
    # Part 0.5's random cosines: one histogram per dimension, all with the
    # same 41 bars from -1 to 1, so their widths can be compared. 41 is odd,
    # so one bar sits on 0 and a narrow pile there is one bar, not two.
    ax = vecdraw.draw_histogram([0.001, -0.002, 0.0005, 0.99], label="1000000D")
    heights = [patch.get_height() for patch in ax.patches]
    assert len(heights) == 41
    assert heights[20] == 3 and heights[40] == 1 and sum(heights) == 4
    assert ax.get_xlim() == (-1, 1)
    assert ax.get_title(loc="left") == "1000000D"
