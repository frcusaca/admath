# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""
vecdraw - a tiny helper for drawing vectors on graph paper.

READ ME! Nothing in here is magic. Every function is a few lines of
NumPy and matplotlib that you could have written yourself.
Change something, run the cell again, and see what happens.
"""
import numpy as np
import matplotlib.pyplot as plt

# The blank, ___, that exercises leave for your answer. It lives in _blank.py.
from vecdraw import _blank

# Colors that are easy to tell apart (also for color-blind readers).
COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9"]

_size = 6     # how far the graph paper reaches in each direction
_count = 0    # how many arrows we have drawn so far (picks the next color)


def _got_blank(name, things):
    """Check the things a function was given for a blank, ___.

    If one of them is (or holds) a blank, say so kindly and give back True,
    so the function can stop instead of crashing.
    """
    for thing in things:
        if _blank.holds_blank(thing):
            print(name + " got a blank: " + _blank.BLANK_MESSAGE)
            return True
    return False


def new_grid(size=6):
    """Start a fresh sheet of graph paper that runs from -size to +size."""
    global _size, _count
    if _got_blank("new_grid", [size]):
        return None
    _size = size
    _count = 0
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(-size, size)
    ax.set_ylim(-size, size)
    ax.set_aspect("equal")                  # one step right = one step up
    if size <= 12:                          # small paper: a line at every whole number
        ax.set_xticks(range(-size, size + 1))
        ax.set_yticks(range(-size, size + 1))
    ax.grid(True, alpha=0.3)
    ax.axhline(0, color="black", linewidth=1)   # the x-axis
    ax.axvline(0, color="black", linewidth=1)   # the y-axis
    return ax


def _paper():
    """Give back the sheet we are drawing on. Make one if there is none."""
    if plt.get_fignums():
        return plt.gca()
    return new_grid(_size)


def _next_color():
    """Pick the next color from the list, starting over when we run out."""
    global _count
    color = COLORS[_count % len(COLORS)]
    _count = _count + 1
    return color


def draw_vector(v, start=(0, 0), color=None, label=None, label_at="tip", label_prefix=None):
    """Draw the vector v as an arrow that begins at start.

    The label goes just past the tip, or beside the middle of the arrow
    if you say label_at="middle".
    A label_prefix, such as "p +", is written first in a dash-dot box,
    with the label after it, so "p +" can stand before "q - p".
    Gives back the tip of the arrow (start + v), so the next arrow
    can begin where this one ended.
    """
    if _got_blank("draw_vector", [v, start]):
        return _blank.BLANK              # no tip yet: the next arrow gets a blank too
    ax = _paper()
    v = np.array(v, dtype=float)
    start = np.array(start, dtype=float)
    if color is None:
        color = _next_color()
    ax.quiver(start[0], start[1], v[0], v[1],
              angles="xy", scale_units="xy", scale=1,   # draw at true size
              color=color, width=0.008, zorder=3)
    tip = start + v
    if label is not None:
        length = np.linalg.norm(v)
        if length == 0:
            base = tip
            spot = tip + np.array([0.0, _size * 0.07])
        elif label_at == "middle":
            base = start + v / 2
            sideways = np.array([-v[1], v[0]]) / length   # v turned a quarter turn
            spot = base + sideways * _size * 0.07
        else:
            base = tip
            spot = tip + v / length * _size * 0.07        # just past the tip
        if label_prefix is None:
            ax.text(spot[0], spot[1], label, color=color,
                    fontsize=13, fontweight="bold", ha="center", va="center")
        else:
            # the prefix goes in a box with a dash-dot edge
            box = dict(boxstyle="round,pad=0.2", facecolor="white",
                       edgecolor=color, linestyle="-.")
            if spot[0] < base[0]:
                # the spot is left of the arrow, so the words run to the left from it:
                # the label ends at the spot and the prefix sits before the label
                words = ax.text(spot[0], spot[1], label, color=color,
                                fontsize=13, fontweight="bold", ha="right", va="center")
                ax.annotate(label_prefix, xy=(0, 0.5), xycoords=words,
                            xytext=(-8, 0), textcoords="offset points", color=color,
                            fontsize=13, fontweight="bold", ha="right", va="center",
                            bbox=box)
            else:
                # the words run to the right from the spot: the prefix first, then the label
                first = ax.text(spot[0], spot[1], label_prefix, color=color,
                                fontsize=13, fontweight="bold", ha="left", va="center",
                                bbox=box)
                ax.annotate(label, xy=(1, 0.5), xycoords=first,
                            xytext=(8, 0), textcoords="offset points", color=color,
                            fontsize=13, fontweight="bold", ha="left", va="center")
    return tip


def draw_arrow(start, end, color=None, label=None, label_at="tip", label_prefix=None):
    """Draw an arrow from the point start to the point end.

    The arrow is the move end - start, drawn from start.
    A label_prefix goes before the label, as in draw_vector.
    Gives back the tip of the arrow, which is end.
    """
    if _got_blank("draw_arrow", [start, end]):
        return _blank.BLANK
    start = np.array(start, dtype=float)
    end = np.array(end, dtype=float)
    move = end - start                       # the move that takes you from start to end
    return draw_vector(move, start=start, color=color, label=label, label_at=label_at,
                       label_prefix=label_prefix)


def draw_point(p, label=None, color="black"):
    """Draw a dot at the point p, with an optional name next to it."""
    if _got_blank("draw_point", [p]):
        return None
    ax = _paper()
    ax.plot(p[0], p[1], "o", color=color, markersize=8, zorder=4)
    if label is not None:
        ax.text(p[0] + _size * 0.04, p[1] + _size * 0.04, label,
                color=color, fontsize=12)


def draw_path(steps, start=(0, 0), labels=None):
    """Draw a list of vectors tip-to-tail, like a trip with several legs.

    Gives back the place where the trip ends.
    """
    if _got_blank("draw_path", [steps, start]):
        return _blank.BLANK
    place = np.array(start, dtype=float)
    for i, step in enumerate(steps):
        name = labels[i] if labels is not None else None
        if not np.any(step):
            # A leg of length 0 (like 0 minutes of a known move) has no arrow,
            # so it gets no name either: two names on one spot are confusing.
            name = None
        place = draw_vector(step, start=place, label=name, label_at="middle")
    return place


def draw_dots(points, color="gray", size=18):
    """Draw many points at once. points is a list of [x, y] pairs."""
    if _got_blank("draw_dots", [points]):
        return None
    ax = _paper()
    points = np.array(points, dtype=float)
    ax.scatter(points[:, 0], points[:, 1], s=size, color=color, zorder=2)


def draw_skewed_grid(b1, b2, color="#E69F00"):
    """Draw the slanted graph paper you get from the two moves b1 and b2."""
    if _got_blank("draw_skewed_grid", [b1, b2]):
        return None
    ax = _paper()
    n = 3 * _size                           # enough lines to cover the sheet
    b1 = np.array(b1, dtype=float)
    b2 = np.array(b2, dtype=float)
    for k in range(-n, n + 1):
        # a line in the b1 direction, shifted over by k copies of b2
        begin = k * b2 - n * b1
        end = k * b2 + n * b1
        ax.plot([begin[0], end[0]], [begin[1], end[1]], color=color, linewidth=1, alpha=0.7)
        # a line in the b2 direction, shifted over by k copies of b1
        begin = k * b1 - n * b2
        end = k * b1 + n * b2
        ax.plot([begin[0], end[0]], [begin[1], end[1]], color=color, linewidth=1, alpha=0.7)


def angle_between(a, b):
    """The angle between vectors a and b, in degrees."""
    if _got_blank("angle_between", [a, b]):
        return _blank.BLANK
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)
    cosine = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    cosine = np.clip(cosine, -1, 1)     # guard against tiny rounding errors
    degrees = np.degrees(np.arccos(cosine))
    return round(float(degrees), 2)     # two decimal places is plenty


def draw_digit(segments, color="#D55E00", numbers=False):
    """Draw a calculator digit from 7 numbers: 1 lights a bar, 0 leaves it dark.

    The bars, in order: top, upper right, lower right, bottom,
    lower left, upper left, middle.
    With numbers=True, each bar also shows its index, 0 to 6.
    """
    if _got_blank("draw_digit", [segments]):
        return None
    # where each bar sits: (left, bottom, width, height)
    bars = [(1, 9.2, 4, 0.8),       # top
            (5, 5.2, 0.8, 4),       # upper right
            (5, 1, 0.8, 4),         # lower right
            (1, 0.2, 4, 0.8),       # bottom
            (0.2, 1, 0.8, 4),       # lower left
            (0.2, 5.2, 0.8, 4),     # upper left
            (1, 4.7, 4, 0.8)]       # middle
    fig, ax = plt.subplots(figsize=(1.5, 2.5))
    for i in range(7):
        left, bottom, width, height = bars[i]
        shade = color if segments[i] == 1 else "#DDDDDD"    # lit or dark
        ax.add_patch(plt.Rectangle((left, bottom), width, height, color=shade))
        if numbers:
            # write the bar's index in its middle: indices start at 0, as in Python
            ax.text(left + width / 2, bottom + height / 2, str(i),
                    color="black", fontsize=8, fontweight="bold",
                    ha="center", va="center")
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 10.2)
    ax.set_aspect("equal")
    ax.axis("off")


def draw_histogram(numbers, label=None, low=-1, high=1, bars=41, color="#009E73"):
    """Draw a histogram: how many of the numbers land in each little range.

    The ranges are bars equal steps from low to high, always the same ones.
    So two histograms drawn with the same low, high and bars can be
    compared bar by bar, and the one whose bars stay close to the middle
    is the narrow one. A black line marks 0.
    """
    if _got_blank("draw_histogram", [numbers]):
        return None
    edges = np.linspace(low, high, bars + 1)    # where each bar starts and ends
    fig, ax = plt.subplots(figsize=(6, 1.8))
    ax.hist(np.array(numbers, dtype=float), bins=edges, color=color)
    ax.set_xlim(low, high)
    ax.axvline(0, color="black", linewidth=1)   # the line at 0
    ax.set_ylabel("how many")
    if label is not None:
        ax.set_title(label, loc="left", fontsize=12, fontweight="bold")
    return ax


def _number_text(x):
    """Write a number for a matrix picture: 3 as "3", 0.5 as "0.5", 1/3 as "0.33"."""
    x = float(x)
    if x == round(x):
        return str(int(round(x)))           # a whole number: no ".0"
    return str(round(x, 2))                 # two decimal places is plenty


def _as_grid(M):
    """Make M a grid of numbers with rows and columns. A plain list [3, 4] is a vector, a column; it is drawn lying down, as one row."""
    M = np.array(M, dtype=float)
    if M.ndim == 1:
        M = M.reshape(1, len(M))            # a vector is a column; lying down, it is a matrix with one row
    return M


def _draw_brackets(ax, left, top, rows, columns):
    """Draw square brackets around a grid of boxes, one box per entry."""
    right = left + columns
    bottom = top - rows
    lip = 0.18                              # how far the ends of a bracket reach in
    # the left bracket: [
    ax.plot([left + lip, left, left, left + lip], [top, top, bottom, bottom],
            color="black", linewidth=2)
    # the right bracket: ]
    ax.plot([right - lip, right, right, right - lip], [top, top, bottom, bottom],
            color="black", linewidth=2)


_ROW_ROOM = 1.4        # room to the left of a matrix for "row 1", "row 2", ...
_COLUMN_ROOM = 1.2     # room above a matrix for the slanted "column 1", "column 2", ...
_YELLOW = "#F0E442"    # the color that lights up a row, a column, or a box being filled


def _draw_row_names(ax, M, left, top, which=None):
    """Write "row 1", "row 2", ... to the left of a matrix, with a thin box around each row.

    which=i names only row i (indexed from 1) and draws no box.
    """
    for i in range(M.shape[0]):
        # row i + 1, because rows are indexed from 1 in math (Python's row 0 is row 1)
        if which is None or which == i + 1:
            ax.text(left - 0.25, top - i - 0.5, "row " + str(i + 1),
                    fontsize=13, color="#444444", ha="right", va="center")
        if which is None:
            ax.add_patch(plt.Rectangle((left + 0.08, top - i - 0.92), M.shape[1] - 0.16, 0.84,
                                       fill=False, edgecolor="#777777", linewidth=1, zorder=2))


def _draw_column_names(ax, M, left, top, which=None):
    """Write "column 1", "column 2", ... slanted above a matrix, with a thin box around each column.

    which=j names only column j (indexed from 1) and draws no box.
    """
    for j in range(M.shape[1]):
        if which is None or which == j + 1:
            ax.text(left + j + 0.35, top + 0.15, "column " + str(j + 1),
                    fontsize=13, color="#444444", rotation=45,
                    ha="left", va="bottom", rotation_mode="anchor")
        if which is None:
            ax.add_patch(plt.Rectangle((left + j + 0.08, top - M.shape[0] + 0.08), 0.84, M.shape[0] - 0.16,
                                       fill=False, edgecolor="#777777", linewidth=1, zorder=2))


def _light_up_row(ax, M, left, top, i):
    """Color row i of a matrix yellow (indexed from 1)."""
    ax.add_patch(plt.Rectangle((left, top - i), M.shape[1], 1, color=_YELLOW, alpha=0.6, zorder=0))


def _light_up_column(ax, M, left, top, j):
    """Color column j of a matrix yellow (indexed from 1)."""
    ax.add_patch(plt.Rectangle((left + j - 1, top - M.shape[0]), 1, M.shape[0],
                               color=_YELLOW, alpha=0.6, zorder=0))


def _draw_entries(ax, M, left, top):
    """Write each entry of M in the middle of its box."""
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            ax.text(left + j + 0.5, top - i - 0.5, _number_text(M[i, j]),
                    fontsize=18, ha="center", va="center", zorder=3)


def _math_name(name):
    """Get a matrix's name ready for a math label.

    A one-letter name, such as M, stays as it is: math writes it slanted.
    A longer name from the code, such as row or party, is written upright, as one word.
    """
    if len(name) == 1:
        return name
    name = name.replace("_", r"\_")        # in math, _ would mean "write the rest below"
    return r"\mathrm{" + name + "}"


def _column_math(math_name, j, is_vector):
    """The math name of column j of a matrix: B with "dot j" below it.

    A vector is its own one column, so its name is just the vector's name.
    """
    if is_vector:
        return math_name
    return math_name + r"_{\cdot " + str(j) + "}"


def _new_matrix_paper(width, height):
    """Start a blank sheet (no graph paper) that is width boxes wide and height boxes high."""
    fig, ax = plt.subplots(figsize=(0.8 * width, 0.8 * height))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")
    return ax


def draw_matrix(M, rows=False, columns=False, row=None, column=None, name="M"):
    """Draw the matrix M as a grid of numbers in square brackets.

    With rows=True, each row gets a thin box and its name on the left: row 1, row 2, ...
    With columns=True, each column gets a thin box and its name above: column 1, column 2, ...
    row=i lights up row i in yellow, and writes its math name next to it: M with "i dot" below.
    column=j lights up column j, and writes its math name under it: M with "dot j" below.
    name is the matrix's name in those math names; give it the name the lesson uses.
    Rows and columns are indexed from 1, as in math.
    """
    if _got_blank("draw_matrix", [M, row, column, name]):
        return None
    M = _as_grid(M)
    if row is not None and (row < 1 or row > M.shape[0]):
        print("draw_matrix: the matrix has", M.shape[0], "rows, indexed from 1, so there is no row", row)
        return None
    if column is not None and (column < 1 or column > M.shape[1]):
        print("draw_matrix: the matrix has", M.shape[1], "columns, indexed from 1, so there is no column", column)
        return None

    # Room around the grid: on the left for row names, above for column names.
    room_left = 0
    if rows or row is not None:
        room_left = _ROW_ROOM
    room_above = 0
    room_right = 0
    if columns or column is not None:
        room_above = _COLUMN_ROOM
        room_right = 1                      # the last slanted name reaches past the grid
    if row is not None:
        room_right = 1.2 + 0.3 * (len(name) - 1)    # room for the row's math name
    room_below = 0
    if column is not None:
        room_below = 0.6                    # room for the column's math name
    height = M.shape[0] + 1 + room_above + room_below
    width = M.shape[1] + 1 + room_left + room_right
    ax = _new_matrix_paper(width, height)
    left = 0.5 + room_left
    top = height - 0.5 - room_above

    # The names of the rows and the columns.
    if rows:
        _draw_row_names(ax, M, left, top)
    elif row is not None:
        _draw_row_names(ax, M, left, top, which=row)
    if columns:
        _draw_column_names(ax, M, left, top)
    elif column is not None:
        _draw_column_names(ax, M, left, top, which=column)

    # The row and the column we picked out, with their math names.
    math_name = _math_name(name)
    if row is not None:
        _light_up_row(ax, M, left, top, row)
        ax.text(left + M.shape[1] + 0.3, top - row + 0.5, "$" + math_name + "_{" + str(row) + r"\cdot}$",
                fontsize=16, ha="left", va="center")
    if column is not None:
        _light_up_column(ax, M, left, top, column)
        ax.text(left + column - 0.5, top - M.shape[0] - 0.35, "$" + math_name + r"_{\cdot " + str(column) + "}$",
                fontsize=16, ha="center", va="top")

    _draw_entries(ax, M, left, top)
    _draw_brackets(ax, left, top, M.shape[0], M.shape[1])
    return ax


def draw_product(A, B, entry=None, numbers=False, names=("A", "B")):
    """Draw the product of the matrices A and B: A, then B, then = and the answer.

    A's rows are named row 1, row 2, ... on the left, and B's columns column 1,
    column 2, ... above. Each box of the answer says which row meets which
    column, in math: row i of A is A with "i dot" below it, and column j of B
    is B with "dot j" below it; their inner product fills row i, column j.

    entry=(i, j) picks out row i of A, column j of B and the box they fill,
    indexed from 1 as in math. Boxes up to that one show their numbers.
    numbers=True shows every number of the answer.
    names=("M", "v") gives the two matrices the names the lesson uses;
    without it, they are called A and B.

    B may be a vector, a plain list such as [1, 2, 3]: a vector is a column,
    so on the right it stands up, as a matrix with one column, and each box
    of the answer names the vector itself, in bold: M with "i dot" below it,
    and v. draw_product(M, v, entry=(1, 1), names=("M", "v")) draws M times v.
    """
    if _got_blank("draw_product", [A, B, entry, names]):
        return None
    # A plain list on the right is a vector, a column: stand it up.
    right_is_vector = np.ndim(B) == 1
    A = _as_grid(A)
    if right_is_vector:
        B = np.array(B, dtype=float)
        B = B.reshape(len(B), 1)            # one number per row: a matrix with one column
    else:
        B = _as_grid(B)
    left_name = names[0]                    # the name of the left matrix: A, unless we say
    right_name = names[1]                   # the name of the right matrix: B, unless we say
    left_math = _math_name(left_name)       # the same names, ready for math labels
    right_math = _math_name(right_name)
    if right_is_vector:
        right_math = r"\mathbf{" + right_math + "}"     # vectors are bold
    # Row i of A meets column j of B in an inner product, so they need the same length.
    if A.shape[1] != B.shape[0]:
        print("draw_product: the rows of", left_name, "have length", A.shape[1],
              "but the columns of", right_name, "have length", B.shape[0],
              "so they do not fit, and there is no product.")
        return None
    answer = A @ B
    rows = A.shape[0]
    columns = B.shape[1]
    box = 2.2                               # the answer's boxes are wider, to hold their names
    # longer names need wider boxes: a little more room for every letter past the first
    box = box + 0.25 * (len(left_name) - 1) + 0.25 * (len(right_name) - 1)

    # Where everything goes, from left to right: row names, A, a gap, B, an = sign, the answer.
    height = max(A.shape[0], B.shape[0]) + 1 + _COLUMN_ROOM
    if entry is not None:
        height = height + 0.5               # room under the picture for the work
    a_left = 0.5 + _ROW_ROOM
    b_left = a_left + A.shape[1] + 0.8
    equals_at = b_left + B.shape[1] + 0.6
    answer_left = equals_at + 0.6
    width = answer_left + columns * box + 0.5
    ax = _new_matrix_paper(width, height)
    top = height - 0.5 - _COLUMN_ROOM

    # Which box comes in which order: row by row, like reading a page.
    if entry is not None:
        i, j = entry
        if i < 1 or i > rows or j < 1 or j > columns:
            print("draw_product: the answer has", rows, "rows and", columns,
                  "columns, indexed from 1, so there is no entry", entry)
            plt.close(ax.figure)
            return None
        done = (i - 1) * columns + j        # how many boxes are filled in so far
        # light up row i of A, column j of B
        _light_up_row(ax, A, a_left, top, i)
        _light_up_column(ax, B, b_left, top, j)
    elif numbers:
        done = rows * columns               # every box shows its number
    else:
        done = 0                            # every box shows which row meets which column

    # The two matrices, A named by rows and B by columns.
    _draw_row_names(ax, A, a_left, top)
    _draw_entries(ax, A, a_left, top)
    _draw_brackets(ax, a_left, top, A.shape[0], A.shape[1])
    _draw_column_names(ax, B, b_left, top)
    _draw_entries(ax, B, b_left, top)
    _draw_brackets(ax, b_left, top, B.shape[0], B.shape[1])
    ax.text(equals_at, top - rows / 2, "=", fontsize=20, ha="center", va="center")

    # The answer: box by box, a number or the names of the row and column it needs.
    count = 0
    for r in range(rows):
        for c in range(columns):
            count = count + 1
            middle_x = answer_left + c * box + box / 2
            middle_y = top - r - 0.5
            if entry is not None and (r + 1, c + 1) == (i, j):
                # the box we are filling right now
                ax.add_patch(plt.Rectangle((answer_left + c * box, top - r - 1), box, 1,
                                           color=_YELLOW, alpha=0.6, zorder=0))
            if count <= done:
                ax.text(middle_x, middle_y, _number_text(answer[r, c]),
                        fontsize=18, ha="center", va="center", zorder=3)
            else:
                # rows and columns are indexed from 1: Python's row 0 is row 1
                name = (r"$\langle " + left_math + "_{" + str(r + 1) + r"\cdot}, "
                        + _column_math(right_math, c + 1, right_is_vector) + r" \rangle$")
                ax.text(middle_x, middle_y, name, fontsize=14, color="dimgray",
                        ha="center", va="center", zorder=3)
    _draw_brackets(ax, answer_left, top, rows, columns * box)

    # Under the picture, the work for the box we are filling: <A_i., B_.j> = (..)(..) + ...
    if entry is not None:
        work = (r"$\langle " + left_math + "_{" + str(i) + r"\cdot}, "
                + _column_math(right_math, j, right_is_vector) + r" \rangle$ = ")
        for k in range(A.shape[1]):
            if k > 0:
                work = work + " + "
            work = work + "(" + _number_text(A[i - 1, k]) + ")(" + _number_text(B[k, j - 1]) + ")"
        work = work + " = " + _number_text(answer[i - 1, j - 1])
        ax.text(0.5, 0.35, "row " + str(i) + ", column " + str(j) + ":   " + work,
                fontsize=12, ha="left", va="center")
    return ax


def draw_word_counts(vectors, words, groups, names=None, more=False):
    """Draw word-count vectors side by side, as tall columns of numbers.

    vectors is a list of vectors, one per writer, each with one number per word.
    words names the slots, from the top: ["fin", "gill", ...].
    groups says which words go together, from the top: [["fish words", 2], ...]
    means the first 2 words are fish words. Each group gets a light band and its name.
    names are the writers' names, written above their columns.
    Each box also has a gray bar: the bigger the number, the longer the bar,
    with the same scale for every column. With more=True, dots above and
    below each column say that the real vectors have more slots.
    """
    if _got_blank("draw_word_counts", [vectors, words, groups, names]):
        return None
    # Check that the pieces fit together.
    for vector in vectors:
        if len(vector) != len(words):
            print("draw_word_counts: each vector needs", len(words), "numbers, one per word, but one has", len(vector))
            return None
    in_groups = 0
    for group in groups:
        in_groups = in_groups + group[1]
    if in_groups != len(words):
        print("draw_word_counts: the groups hold", in_groups, "words, but there are", len(words), "words")
        return None

    # The biggest size of any number sets the scale of the bars.
    biggest = 0
    has_negative = False
    for vector in vectors:
        for number in vector:
            if abs(number) > biggest:
                biggest = abs(number)
            if number < 0:
                has_negative = True
    if biggest == 0:
        biggest = 1                         # all zeros: no bars, and no dividing by 0

    # Room: group names and words on the left, then one column per vector.
    box = 2.2                               # how wide one box is
    left = 4.4                              # where the first column starts
    room_above = 1.4
    height = len(words) + room_above + 1
    width = left + len(vectors) * (box + 0.6) + 0.2
    fig, ax = plt.subplots(figsize=(0.75 * width, 0.75 * height))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")
    top = height - room_above               # the top edge of the first row

    # A light band behind each group, with the group's name on the left.
    band_colors = [COLORS[2], COLORS[3], _YELLOW, "#999999"]    # never blue or orange
    row = 0
    for k in range(len(groups)):
        group_name = groups[k][0]
        size = groups[k][1]
        color = band_colors[k % len(band_colors)]
        ax.add_patch(plt.Rectangle((0, top - row - size), width, size, color=color, alpha=0.3, linewidth=0))
        ax.text(0.1, top - row - size / 2, group_name, fontsize=11, fontweight="bold",
                ha="left", va="center")
        row = row + size

    # The words, one per row, next to the columns.
    for i in range(len(words)):
        ax.text(left - 0.2, top - i - 0.5, words[i], fontsize=12, ha="right", va="center", style="italic")

    # Each vector: a column of boxes, each with a bar and its number.
    for c in range(len(vectors)):
        x = left + c * (box + 0.6)
        if names is not None:
            name_at = top + 0.3
            if more:
                name_at = top + 0.8             # leave room for the dots
            ax.text(x + box / 2, name_at, names[c], fontsize=12, fontweight="bold", ha="center", va="bottom")
        for i in range(len(words)):
            number = vectors[c][i]
            ax.add_patch(plt.Rectangle((x, top - i - 1), box, 1, fill=False, edgecolor="black", linewidth=1))
            bar = (box - 0.2) * abs(number) / biggest
            start = x + 0.1                 # bars grow to the right from the left edge
            if has_negative:
                bar = bar / 2               # with negative numbers, bars grow from the middle
                start = x + box / 2
                if number < 0:
                    start = start - bar     # a negative number's bar grows to the left
            ax.add_patch(plt.Rectangle((start, top - i - 0.85), bar, 0.7, color="#BBBBBB", linewidth=0))
            ax.text(x + box / 2, top - i - 0.5, _number_text(number), fontsize=12, fontweight="bold",
                    ha="center", va="center")
        if more:
            # dots above and below: the real vector goes on, with more words
            ax.text(x + box / 2, top + 0.05, "\u22ee", fontsize=14, ha="center", va="bottom")
            ax.text(x + box / 2, top - len(words) - 0.05, "\u22ee", fontsize=14, ha="center", va="top")
    return ax


def show():
    """Show the picture."""
    plt.show()


# explore_angles opens the Angle Explorer in your notebook. It lives in
# its own file, explore.py, because it is not about drawing on graph paper.
from vecdraw.explore import explore_angles
