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
    # Module 1 starts with 0 minutes of each known move: no arrows, so no names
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
                 "draw_skewed_grid", "draw_digit", "draw_arrow", "draw_histogram", "draw_matrix", "draw_product",
                 "draw_word_counts", "angle_between", "show", "COLORS"]:
        assert hasattr(vecdraw, name), name


def test_draw_digit_numbers_each_bar_from_0_to_6():
    # The lesson's labeled digit: every bar shows its index, lit or not.
    vecdraw.draw_digit([0, 1, 1, 0, 0, 0, 0], numbers=True)
    ax = plt.gca()
    shown = []
    for t in ax.texts:
        shown.append(t.get_text())
    assert shown == ["0", "1", "2", "3", "4", "5", "6"]
    # index 0 (the top bar) is written on the top bar, index 6 on the middle one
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
        ("draw_matrix", lambda: vecdraw.draw_matrix([[1, blank], [3, 4]])),
        ("draw_matrix", lambda: vecdraw.draw_matrix([[1, 2], [3, 4]], row=blank)),
        ("draw_product", lambda: vecdraw.draw_product([[1, 2]], [[blank], [4]])),
        ("draw_product", lambda: vecdraw.draw_product([[1, 2]], [[3], [4]], entry=(1, blank))),
        ("draw_product", lambda: vecdraw.draw_product([[1, 2]], [[3], [4]], names=(blank, "M"))),
        ("draw_matrix", lambda: vecdraw.draw_matrix([[1, 2], [3, 4]], row=1, name=blank)),
        ("draw_word_counts", lambda: vecdraw.draw_word_counts([[1, blank]], ["fin", "fur"], [["fish words", 1], ["mammal words", 1]])),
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


def texts_of(ax):
    shown = []
    for t in ax.texts:
        shown.append(t.get_text())
    return shown


def test_draw_matrix_writes_every_entry_and_names_rows_or_columns():
    # Module 5: "row 1", "row 2" to the left, each row in a thin box;
    # or "column 1", "column 2", "column 3" slanted above, each column in a thin box.
    ax = vecdraw.draw_matrix([[1, 3, 5], [2, 0.5, -1]], rows=True)
    shown = texts_of(ax)
    assert shown[:2] == ["row 1", "row 2"]
    assert shown[2:] == ["1", "3", "5", "2", "0.5", "-1"]     # whole numbers without ".0"
    assert len(ax.patches) == 2                                # a thin box around each row
    plt.close("all")
    ax = vecdraw.draw_matrix([[1, 3, 5], [2, 0.5, -1]], columns=True)
    assert texts_of(ax)[:3] == ["column 1", "column 2", "column 3"]
    assert ax.texts[0].get_rotation() == 45                    # slanted, so the long names fit
    assert len(ax.patches) == 3


def test_draw_matrix_reads_a_vector_as_one_row():
    ax = vecdraw.draw_matrix([3, 4], rows=True)
    assert texts_of(ax) == ["row 1", "3", "4"]


def test_draw_matrix_picks_out_one_row_and_one_column_with_their_math_names():
    # row=2, column=3 count from 1: Python's M[1, :] and M[:, 2]
    ax = vecdraw.draw_matrix([[9, 3, 8], [4, 9, 3], [2, 5, 1]], row=2, column=3)
    shown = texts_of(ax)
    assert "row 2" in shown and "row 1" not in shown
    assert "column 3" in shown and "column 1" not in shown
    assert r"$M_{2\cdot}$" in shown and r"$M_{\cdot 3}$" in shown
    assert len(ax.patches) == 2                                # the yellow row and the yellow column
    plt.close("all")
    ax = vecdraw.draw_matrix([[1, 2], [3, 4]], column=1, name="A")
    assert r"$A_{\cdot 1}$" in texts_of(ax)


def test_draw_matrix_writes_a_longer_name_upright():
    # A7: the picture says the name the lesson uses; a word such as party is upright, like a word
    ax = vecdraw.draw_matrix([[1, 2], [3, 4]], row=1, column=2, name="party")
    shown = texts_of(ax)
    assert r"$\mathrm{party}_{1\cdot}$" in shown and r"$\mathrm{party}_{\cdot 2}$" in shown
    plt.close("all")
    ax = vecdraw.draw_matrix([[1, 2], [3, 4]], row=1, name="my_M")
    assert r"$\mathrm{my\_M}_{1\cdot}$" in texts_of(ax)       # the _ is a letter, not "write below"


def test_draw_matrix_says_kindly_when_there_is_no_such_row_or_column(capsys):
    assert vecdraw.draw_matrix([[1, 2], [3, 4]], row=3) is None
    assert "no row 3" in capsys.readouterr().out
    assert vecdraw.draw_matrix([[1, 2], [3, 4]], column=0) is None
    assert "no column 0" in capsys.readouterr().out


def test_draw_product_names_each_box_by_its_row_and_column():
    ax = vecdraw.draw_product([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    shown = texts_of(ax)
    assert "row 1" in shown and "row 2" in shown and "column 1" in shown and "column 2" in shown
    names = []
    for text in shown:
        if "langle" in text:
            names.append(text)
    # in math, row i of A is A_{i.} and column j of B is B_{.j} (docs/conventions.md, Symbols)
    assert names == [r"$\langle A_{1\cdot}, B_{\cdot 1} \rangle$", r"$\langle A_{1\cdot}, B_{\cdot 2} \rangle$",
                     r"$\langle A_{2\cdot}, B_{\cdot 1} \rangle$", r"$\langle A_{2\cdot}, B_{\cdot 2} \rangle$"]
    assert "19" not in shown


def test_draw_product_fills_the_answer_up_to_an_entry_and_shows_the_work():
    # entry=(1, 2) counts from 1: row 1 of A, column 2 of B, the box in row 1, column 2
    ax = vecdraw.draw_product([[1, 2], [3, 4]], [[5, 6], [7, 8]], entry=(1, 2))
    shown = texts_of(ax)
    assert "19" in shown and "22" in shown and "43" not in shown and "50" not in shown
    assert shown[-1].startswith("row 1, column 2:")
    assert r"$\langle A_{1\cdot}, B_{\cdot 2} \rangle$" in shown[-1]
    assert shown[-1].endswith("= (1)(6) + (2)(8) = 22")
    assert len(ax.patches) == 2 + 2 + 3                        # thin boxes on A's rows and B's columns,
                                                               # and yellow on row 1, column 2 and their box


def test_draw_product_numbers_shows_the_whole_answer():
    ax = vecdraw.draw_product([[2, 1, 0], [1, 3, -1]], [[1, 2], [0, 1], [4, 5]], numbers=True)
    shown = texts_of(ax)
    for number in ["2", "5", "-3", "0"]:                       # the answer [[2, 5], [-3, 0]]
        assert number in shown
    assert len(ax.patches) == 2 + 2                            # only the thin boxes: nothing is yellow


def test_draw_product_uses_the_names_it_is_given():
    # A7, "Names should match when talking about the same thing": the lesson's names, not A and B
    ax = vecdraw.draw_product([[1, 2, 3]], [[1, 0], [2, 1], [-1, 3]], entry=(1, 2), names=("row", "M"))
    shown = texts_of(ax)
    assert r"$\langle \mathrm{row}_{1\cdot}, M_{\cdot 2} \rangle$" in shown[-1]
    assert shown[-1].endswith("= (1)(0) + (2)(1) + (3)(3) = 11")
    for text in shown:
        assert "A_" not in text and "B_" not in text
    plt.close("all")
    ax = vecdraw.draw_product([[1, 2], [3, 4]], [[5, 6], [7, 8]], names=("P", "Q"))
    assert r"$\langle P_{2\cdot}, Q_{\cdot 1} \rangle$" in texts_of(ax)


def test_draw_product_stands_a_vector_on_the_right_up_as_a_column():
    # a plain list is a vector, a column: M v, with the boxes naming v itself, in bold
    ax = vecdraw.draw_product([[1, 2, -1], [0, 1, 3]], [1, 2, 3], names=("M", "v"))
    names = []
    for text in texts_of(ax):
        if "langle" in text:
            names.append(text)
    assert names == [r"$\langle M_{1\cdot}, \mathbf{v} \rangle$", r"$\langle M_{2\cdot}, \mathbf{v} \rangle$"]
    plt.close("all")
    ax = vecdraw.draw_product([[1, 2, -1], [0, 1, 3]], [1, 2, 3], entry=(2, 1), names=("M", "v"))
    shown = texts_of(ax)
    assert shown[-1].startswith("row 2, column 1:")
    assert r"$\langle M_{2\cdot}, \mathbf{v} \rangle$" in shown[-1]
    assert shown[-1].endswith("= (0)(1) + (1)(2) + (3)(3) = 11")
    plt.close("all")
    # a plain list on the left still lies down, as a row
    ax = vecdraw.draw_product([1, 2, 3], [[1, 0], [2, 1], [-1, 3]], numbers=True)
    shown = texts_of(ax)
    assert "2" in shown and "11" in shown


def test_draw_product_makes_room_for_longer_names():
    short = vecdraw.draw_product([[1, 2]], [[3], [4]])
    long = vecdraw.draw_product([[1, 2]], [[3], [4]], names=("row", "party"))
    assert long.get_xlim()[1] > short.get_xlim()[1]


def test_draw_product_says_kindly_when_the_matrices_do_not_fit(capsys):
    assert vecdraw.draw_product([[1, 2, 3]], [[1, 2], [3, 4]]) is None
    out = capsys.readouterr().out
    assert "length 3" in out and "length 2" in out and "do not fit" in out
    assert "rows of A" in out and "columns of B" in out
    assert vecdraw.draw_product([[1, 2, 3]], [[1, 2], [3, 4]], names=("row", "M")) is None
    out = capsys.readouterr().out
    assert "rows of row" in out and "columns of M" in out
    assert vecdraw.draw_product([[1, 2]], [[1], [2]], entry=(2, 1)) is None
    assert "no entry" in capsys.readouterr().out


def test_matrix_pictures_save_as_png_for_the_pdf():
    import io

    vecdraw.draw_product([[1, 2], [3, 4]], [[5, 6], [7, 8]], entry=(2, 2))
    picture = io.BytesIO()
    plt.savefig(picture, format="png")
    assert picture.getvalue()[:8] == b"\x89PNG\r\n\x1a\n"


def test_label_prefix_is_a_dash_dot_box_before_the_label():
    new_grid(6)
    tip = vecdraw.draw_arrow([-2, 1], [1, 5], label="(q - p)", label_at="middle",
                             label_prefix="p +")
    assert np.allclose(tip, [1, 5])
    ax = plt.gca()
    prefix = None
    label = None
    for t in ax.texts:
        if t.get_text() == "p +":
            prefix = t
        if t.get_text() == "(q - p)":
            label = t
    assert prefix is not None and label is not None
    # the prefix has the dash-dot box, the label has none
    assert prefix.get_bbox_patch().get_linestyle() == "-."
    assert label.get_bbox_patch() is None
    # the prefix comes first: it is to the left of the label
    fig = plt.gcf()
    fig.canvas.draw()
    assert prefix.get_window_extent().x1 <= label.get_window_extent().x0


def test_label_prefix_runs_the_other_way_for_an_arrow_pointing_down_and_right():
    new_grid(6)
    vecdraw.draw_vector([4, -3], label="move", label_at="middle", label_prefix="a +")
    ax = plt.gca()
    plt.gcf().canvas.draw()
    texts = {}
    for t in ax.texts:
        texts[t.get_text()] = t
    assert texts["a +"].get_window_extent().x1 <= texts["move"].get_window_extent().x0


def test_a_label_without_a_prefix_is_a_plain_label():
    new_grid(6)
    vecdraw.draw_vector([3, 4], label="a")
    assert len(plt.gca().texts) == 1
    assert plt.gca().texts[0].get_bbox_patch() is None


WORDS = ["fin", "gill", "soil", "slime", "fur", "milk"]
GROUPS = [["fish words", 2], ["worm words", 2], ["mammal words", 2]]


def test_draw_word_counts_writes_every_number_word_group_and_name():
    # Part 0.2's three writers: the same six words, numbers of very different sizes.
    ax = vecdraw.draw_word_counts([[4, 2, 5, 3, 4, 2], [800, 600, 1000, 600, 600, 400]], WORDS, GROUPS,
                                  names=["middle school", "PhD"])
    shown = texts_of(ax)
    for thing in WORDS + ["fish words", "worm words", "mammal words", "middle school", "PhD", "4", "1000", "400"]:
        assert thing in shown, thing
    assert "\u22ee" not in shown                    # no dots unless more=True


def test_draw_word_counts_bars_share_one_scale():
    ax = vecdraw.draw_word_counts([[5, 0, 0, 0, 0, 0], [10, 0, 0, 0, 0, 0]], WORDS, GROUPS)
    bars = []
    for patch in ax.patches:
        if patch.get_facecolor()[:3] == (0.7333333333333333, 0.7333333333333333, 0.7333333333333333):
            bars.append(patch.get_width())
    assert max(bars) == 2 * sorted(bars)[-2]        # 10 gets a bar twice as long as 5
    assert min(bars) == 0                           # 0 gets no bar


def test_draw_word_counts_shades_groups_without_blue_or_orange():
    from matplotlib.colors import to_rgb

    ax = vecdraw.draw_word_counts([[1, 2, 3, 4, 5, 6]], WORDS, GROUPS, more=True)
    bands = []
    for patch in ax.patches:
        if patch.get_alpha() == 0.3:
            bands.append(patch.get_facecolor()[:3])
    assert len(bands) == 3
    for color in bands:
        assert color not in (to_rgb(vecdraw.COLORS[0]), to_rgb(vecdraw.COLORS[1]))
    assert texts_of(ax).count("\u22ee") == 2         # more=True: dots above and below the column


def test_draw_word_counts_bars_of_negative_numbers_grow_left_from_the_middle():
    ax = vecdraw.draw_word_counts([[-1, 1, 0, 0, 0, 0]], WORDS, GROUPS)
    bars = []
    for patch in ax.patches:
        if patch.get_facecolor()[:3] == (0.7333333333333333, 0.7333333333333333, 0.7333333333333333):
            bars.append(patch)
    assert bars[0].get_x() + bars[0].get_width() == bars[1].get_x()     # they meet in the middle


def test_draw_word_counts_says_kindly_when_the_pieces_do_not_fit(capsys):
    assert vecdraw.draw_word_counts([[1, 2, 3]], WORDS, GROUPS) is None
    assert "needs 6 numbers" in capsys.readouterr().out
    assert vecdraw.draw_word_counts([[1, 2, 3, 4, 5, 6]], WORDS, [["fish words", 2]]) is None
    assert "the groups hold 2 words" in capsys.readouterr().out


def test_word_count_pictures_save_as_png_for_the_pdf():
    import io

    vecdraw.draw_word_counts([[0.2, 0.1, 0.25, 0.15, 0.2, 0.1]], WORDS, GROUPS, names=["share"], more=True)
    picture = io.BytesIO()
    plt.savefig(picture, format="png")
    assert picture.getvalue()[:8] == b"\x89PNG\r\n\x1a\n"
