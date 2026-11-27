# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""
supply_range - the supply robot's range and the explorers' lines (Module 3, Part 3.6).

The supply robot has two supply moves in 3D, s1 and s2. Driving c minutes of s1 and
d minutes of s2 reaches c s1 + d s2, and all those spots make a flat, tilted
sheet through the base (a sheet of range: the range, or span). Each explorer drives along one direction e, so it
reaches the spots k e: a line through the base.

    supply_range([1, 0, 1], [0, 1, 1], [[1, 2, 3], [1, 1, 0]])

- The sheet is see-through, with slanted grid lines at whole minutes of s1 and s2.
- s1 and s2 are arrows from the base.
- Each explorer's line is drawn as a stretch through the base. The real line
  goes on forever both ways; the picture has to stop somewhere.
- z is up.

The turnable picture has two buttons: a tilted view, and an edge-on view that
looks along the sheet, so the sheet shrinks to a line. An explorer that lies in
the sheet then vanishes into that line; one that pierces the sheet sticks out.
The still picture for the PDF shows both views side by side.
"""
import math

import numpy as np

from plot_tool._figure import TurnablePicture

INK = "#17242b"         # black-ish: the base, the supply robot's supply moves, the axes' names
SHEET = "#9a9a9a"       # the see-through sheet
GRID = "#6f6f6f"        # the sheet's grid lines at whole minutes
# The explorers' colours only tell them apart (no blue or orange: Colour rules).
EXPLORER_COLORS = ["#009E73", "#CC79A7", "#9A7D00", "#555555", "#7a3f9d", "#2f6f4f"]

MINUTES = range(-2, 3)  # the whole minutes of s1 and of s2 that the sheet shows
STRETCH = 3.6           # how far each explorer's stretch goes from the base (biggest slot)


def supply_range(s1, s2, explorers, names=None):
    """The sheet that s1 and s2 reach, and a line for each explorer.

    s1, s2      the supply robot's two supply moves, each a vector with 3 numbers, like [1, 0, 1]
    explorers   a list of explorer directions, each with 3 numbers, like [[1, 2, 3], [1, 1, 0]]
    names       optional: a name for each explorer; each is named by its numbers if left out
    """
    s1 = _three_numbers(s1, "s1")
    s2 = _three_numbers(s2, "s2")
    across = np.cross(s1, s2)       # sticks straight out of the sheet; [0, 0, 0] if there is no sheet
    if np.allclose(across, 0):
        raise ValueError("s1 and s2 lie along one line, so together they reach a line, not a sheet of range. "
                         "Pick two supply moves that point in different directions.")
    lines = []
    for n, explorer in enumerate(explorers):
        e = _three_numbers(explorer, "explorer " + str(n))
        if np.allclose(e, 0):
            raise ValueError("explorer " + str(n) + " is [0, 0, 0]: it never leaves the base, so it has no line to draw.")
        if names is None:
            name = _vector(e)
        else:
            name = str(names[n])
        reach = STRETCH / np.max(np.abs(e))          # minutes until its biggest slot is STRETCH
        lines.append({"e": e, "name": name, "reach": reach,
                      "color": EXPLORER_COLORS[n % len(EXPLORER_COLORS)]})
    if len(lines) == 0:
        raise ValueError("explorers is empty: give at least one explorer direction, like [[1, 2, 3]].")

    data = {"s1": s1, "s2": s2, "lines": lines, "size": _room_size(s1, s2),
            "edge_on": _edge_on_direction(across)}
    description = ("A see-through sheet of range through the base, made of every c s1 + d s2 with s1 = "
                   + _vector(s1) + " and s2 = " + _vector(s2) + ", and the line of each explorer: ")
    names_said = []
    for line in lines:
        names_said.append(line["name"])
    description = description + ", ".join(names_said) + "."
    return TurnablePicture(description, data, _plotly_picture, _still_picture,
                           still_size=(12, 6.2), height=620)


# ---- what both pictures need ----------------------------------------------------

def _spot(data, c, d):
    """Where c minutes of s1 and d minutes of s2 take the supply robot."""
    return c * data["s1"] + d * data["s2"]


def _room_size(s1, s2):
    """How far the axes reach: a bit beyond the sheet and the explorers' stretches."""
    biggest = STRETCH
    for c in [MINUTES[0], MINUTES[-1]]:
        for d in [MINUTES[0], MINUTES[-1]]:
            biggest = max(biggest, float(np.max(np.abs(c * s1 + d * s2))))
    return math.ceil(biggest) + 0.5


def _edge_on_direction(across):
    """A flat (level) direction that lies in the sheet: looking along it, the sheet is a line."""
    level = np.cross(across, [0.0, 0.0, 1.0])
    if np.allclose(level, 0):           # the sheet itself is level: look from any side
        level = np.array([1.0, -1.0, 0.0])
    level = level / np.linalg.norm(level)
    # Of the two ways to look along it, take the one from the front (the same side as the tilted view).
    if level[1] > 0:
        level = -level
    return level


# ---- the turnable picture (plotly) ----------------------------------------------

TILTED_EYE = {"x": -0.62, "y": -1.08, "z": 0.6}     # from the front left, far from edge-on


def _camera(eye):
    return {"eye": eye, "up": {"x": 0, "y": 0, "z": 1}, "center": {"x": 0, "y": 0, "z": 0},
            "projection": {"type": "orthographic"}}


def _plotly_picture(data):
    import plotly.graph_objects as go

    fig = go.Figure()
    annotations = []

    # The sheet: see-through, with a grid line at every whole minute of s1 and of s2.
    low = MINUTES[0]
    high = MINUTES[-1]
    xs = [[0.0, 0.0], [0.0, 0.0]]
    ys = [[0.0, 0.0], [0.0, 0.0]]
    zs = [[0.0, 0.0], [0.0, 0.0]]
    for i, c in enumerate([low, high]):
        for j, d in enumerate([low, high]):
            corner = _spot(data, c, d)
            xs[i][j] = corner[0]
            ys[i][j] = corner[1]
            zs[i][j] = corner[2]
    fig.add_trace(go.Surface(x=xs, y=ys, z=zs, colorscale=[[0, SHEET], [1, SHEET]], showscale=False,
                             opacity=0.3, hoverinfo="skip"))
    gx, gy, gz = [], [], []
    for t in MINUTES:
        for start, end in [(_spot(data, t, low), _spot(data, t, high)), (_spot(data, low, t), _spot(data, high, t))]:
            gx += [start[0], end[0], None]          # None breaks the line between grid lines
            gy += [start[1], end[1], None]
            gz += [start[2], end[2], None]
    fig.add_trace(go.Scatter3d(x=gx, y=gy, z=gz, mode="lines", line={"color": GRID, "width": 2},
                               hoverinfo="skip"))
    corner = _spot(data, low, low)
    annotations.append(_label(corner, "the supply robot's range", INK, size=13))

    # Each explorer: a stretch of its line, through the base.
    for line in data["lines"]:
        e = line["e"]
        far = line["reach"] * e
        fig.add_trace(go.Scatter3d(x=[-far[0], far[0]], y=[-far[1], far[1]], z=[-far[2], far[2]],
                                   mode="lines", line={"color": line["color"], "width": 7},
                                   hovertext=[_number(-line["reach"]) + " minutes: " + _vector(-far),
                                              _number(line["reach"]) + " minutes: " + _vector(far)],
                                   hoverinfo="text"))
        annotations.append(_label(far, "<b>" + line["name"] + "</b>", line["color"], size=14))

    # The supply robot's two supply moves, as arrows from the base.
    for name, move in [("s<sub>1</sub>", data["s1"]), ("s<sub>2</sub>", data["s2"])]:
        fig.add_trace(go.Scatter3d(x=[0, move[0]], y=[0, move[1]], z=[0, move[2]], mode="lines",
                                   line={"color": INK, "width": 6}, hoverinfo="skip"))
        fig.add_trace(_arrowhead(move, INK))
        annotations.append(_label(move, "<b>" + name + "</b>", INK, size=15))

    # The base, home of every robot.
    fig.add_trace(go.Scatter3d(x=[0], y=[0], z=[0], mode="markers",
                               marker={"color": INK, "size": 6}, hovertext=["the base, [0, 0, 0]"],
                               hoverinfo="text"))
    annotations.append(_label(np.zeros(3), "base", INK, size=13))

    size = data["size"]
    view = data["edge_on"]
    edge_eye = {"x": 1.3 * view[0], "y": 1.3 * view[1], "z": 0.0}
    scene = {
        "xaxis": {"title": {"text": "x"}, "range": [-size, size]},
        "yaxis": {"title": {"text": "y"}, "range": [-size, size]},
        "zaxis": {"title": {"text": "z"}, "range": [-size, size]},     # "z (up)" can turn upside down
        # The same scale every way, so the sheet's tilt is true (bigger than "cube", which leaves much white).
        "aspectmode": "manual", "aspectratio": {"x": 1.25, "y": 1.25, "z": 1.25},
        "annotations": annotations,
        "camera": _camera(TILTED_EYE),
    }
    fig.update_layout(
        height=620, showlegend=False, paper_bgcolor="white",
        margin={"l": 0, "r": 0, "t": 50, "b": 0}, scene=scene,
        updatemenus=[{
            "type": "buttons", "direction": "right", "x": 0, "y": 1.07, "xanchor": "left",
            "showactive": True,
            "buttons": [
                {"label": "Tilted view", "method": "relayout",
                 "args": [{"scene.camera": _camera(TILTED_EYE)}]},
                {"label": "Edge-on view: look along the range", "method": "relayout",
                 "args": [{"scene.camera": _camera(edge_eye)}]},
            ],
        }],
    )
    fig.add_annotation(text="z is up. Drag the picture to turn it.", x=1, y=1.0, xref="paper", yref="paper",
                       xanchor="right", showarrow=False, font={"size": 12, "color": "#555555"})
    return fig


def _label(spot, text, color, size):
    """A name written in the 3D scene. (Labels drawn this way always show; see AGENTS.md, Gotchas.)"""
    return {"x": float(spot[0]), "y": float(spot[1]), "z": float(spot[2]), "text": text,
            "showarrow": False, "xanchor": "left", "yanchor": "bottom", "xshift": 6,
            "font": {"size": size, "color": color}}


def _arrowhead(tip, color):
    """A cone that ends at tip and points away from the base."""
    import plotly.graph_objects as go

    direction = tip / np.linalg.norm(tip)
    return go.Cone(x=[tip[0]], y=[tip[1]], z=[tip[2]],
                   u=[direction[0]], v=[direction[1]], w=[direction[2]],
                   anchor="tip", sizemode="absolute", sizeref=0.45,
                   colorscale=[[0, color], [1, color]], showscale=False, hoverinfo="skip")


# ---- the still picture (matplotlib), for the PDF ---------------------------------

def _still_picture(fig, data):
    view = data["edge_on"]
    edge_azimuth = math.degrees(math.atan2(view[1], view[0]))
    panels = [("Tilted view", 22, -120),
              ("Edge-on: looking along the range, it is a line", 0, edge_azimuth)]
    for n, (title, elevation, azimuth) in enumerate(panels):
        ax = fig.add_subplot(1, 2, n + 1, projection="3d")
        _draw_still_scene(ax, data, edge_on=(n == 1))
        ax.view_init(elev=elevation, azim=azimuth)
        ax.set_proj_type("ortho")       # no perspective, so the edge-on sheet is a thin line
        ax.set_title(title, fontsize=13, fontweight="bold")
    fig.subplots_adjust(left=0, right=0.96, bottom=0.02, top=0.92, wspace=0.06)


def _draw_still_scene(ax, data, edge_on):
    size = data["size"]
    low = MINUTES[0]
    high = MINUTES[-1]

    # the see-through sheet and its grid lines at whole minutes
    sheet_x = np.zeros((2, 2))
    sheet_y = np.zeros((2, 2))
    sheet_z = np.zeros((2, 2))
    for i, c in enumerate([low, high]):
        for j, d in enumerate([low, high]):
            corner = _spot(data, c, d)
            sheet_x[i, j] = corner[0]
            sheet_y[i, j] = corner[1]
            sheet_z[i, j] = corner[2]
    ax.plot_surface(sheet_x, sheet_y, sheet_z, color=SHEET, alpha=0.25, linewidth=0)
    for t in MINUTES:
        for start, end in [(_spot(data, t, low), _spot(data, t, high)), (_spot(data, low, t), _spot(data, high, t))]:
            ax.plot([start[0], end[0]], [start[1], end[1]], [start[2], end[2]], color=GRID, linewidth=0.7)
    corner = _spot(data, low, low)
    if edge_on:
        ax.text(corner[0], corner[1], corner[2], "  the range, edge-on", fontsize=10, color=INK)
    else:
        ax.text(corner[0], corner[1], corner[2], "  the supply robot's range", fontsize=10, color=INK)

    # each explorer's stretch, named at its far end
    for line in data["lines"]:
        far = line["reach"] * line["e"]
        ax.plot([-far[0], far[0]], [-far[1], far[1]], [-far[2], far[2]], color=line["color"], linewidth=2.6)
        ax.text(far[0], far[1], far[2], "  " + line["name"], fontsize=11, color=line["color"], fontweight="bold")

    # the supply robot's supply moves, and the base
    for name, move in [(r"$\mathbf{s}_1$", data["s1"]), (r"$\mathbf{s}_2$", data["s2"])]:
        ax.quiver(0, 0, 0, move[0], move[1], move[2], color=INK, linewidth=1.8, arrow_length_ratio=0.15)
        ax.text(move[0], move[1], move[2], "  " + name, fontsize=12, color=INK)
    ax.scatter([0], [0], [0], color=INK, s=30, depthshade=False)
    ax.text(0, 0, 0, "  base", fontsize=10, color=INK)

    ax.set_xlim(-size, size)
    ax.set_ylim(-size, size)
    ax.set_zlim(-size, size)
    ax.set_box_aspect((1, 1, 1))
    ax.set_zlabel("z (up)")
    if edge_on:
        # x and y run toward you and across here, so their numbers would pile up: leave them out.
        ax.set_xticks([])
        ax.set_yticks([])
    else:
        ax.set_xlabel("x")
        ax.set_ylabel("y")


# ---- small helpers ----------------------------------------------------------

def _three_numbers(vector, name):
    array = np.asarray(vector, dtype=float)
    if array.shape != (3,):
        raise ValueError(name + " must be a vector with 3 numbers, like [1, 0, 1]. It has shape "
                         + str(array.shape) + ".")
    return array


def _number(value):
    value = float(value)
    if value.is_integer():
        return str(int(value))
    return str(round(value, 2))


def _vector(numbers):
    return "[" + _number(numbers[0]) + ", " + _number(numbers[1]) + ", " + _number(numbers[2]) + "]"
