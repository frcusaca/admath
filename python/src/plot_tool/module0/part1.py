# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""
which_way_is_up - one list of 3 numbers, drawn in two 3D worlds (Module 0, Part 0.1).

    which_way_is_up([3, 2, 4])

Left: this course and most math books (and plotly), where z is up.
Right: Roblox Studio, where y is up and z points toward you.
The same numbers make two different arrows, so always check which slot is up.

Both worlds are drawn in the same room: east, away from you, and up.
Each world says where its x, y and z go in that room.
"""
import numpy as np

from plot_tool._figure import TurnablePicture

ARROW = "#009E73"       # green (Okabe-Ito): the vector
INK = "#17242b"         # black-ish: the axes
SHADOW = "#777777"      # the arrow's shadow on the floor
PAPER = "#e3e3e3"       # the floor's graph paper

# Room directions: [east, away from you, up].
OURS = {"title": "This course and most math books: z is up", "up": "z",
        "x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}
ROBLOX = {"title": "Roblox Studio: y is up", "up": "y",
          "x": [1, 0, 0], "y": [0, 0, 1], "z": [0, -1, 0]}


def which_way_is_up(vector=(3, 2, 4)):
    """Draw the list [x, y, z] twice: once with z up (ours), once with y up (Roblox)."""
    numbers = np.asarray(vector, dtype=float)
    if numbers.shape != (3,):
        raise ValueError("which_way_is_up needs a list of 3 numbers, like [3, 2, 4]. It got shape "
                         + str(numbers.shape) + ".")
    data = {"numbers": numbers, "worlds": [OURS, ROBLOX], "size": _room_size(numbers)}
    name = _vector(numbers)
    description = ("The list " + name + " drawn twice: with z up it rises " + _number(numbers[2])
                   + ", with y up (Roblox) it rises " + _number(numbers[1]) + ".")
    return TurnablePicture(description, data, _plotly_picture, _still_picture,
                           still_size=(13, 5.6), height=500)


# ---- what both pictures need ----------------------------------------------------

def _tip(world, numbers):
    """Where the arrow ends in the room: x steps along the world's x, and so on."""
    tip = np.zeros(3)
    for slot, name in enumerate(["x", "y", "z"]):
        tip = tip + numbers[slot] * np.array(world[name], dtype=float)
    return tip


def _room_size(numbers):
    """How far the axes and the floor reach: a bit beyond the biggest number, at least 4."""
    return max(4, int(np.ceil(np.max(np.abs(numbers)))) + 1)


# ---- the turnable picture (plotly) ----------------------------------------------

def _plotly_picture(data):
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots

    worlds = data["worlds"]
    fig = make_subplots(rows=1, cols=2, specs=[[{"type": "scene"}, {"type": "scene"}]],
                        horizontal_spacing=0.02,
                        subplot_titles=["<b>" + worlds[0]["title"] + "</b>", "<b>" + worlds[1]["title"] + "</b>"])
    scenes = {}
    for n, world in enumerate(worlds):
        traces, annotations = _world_pieces(world, data)
        for trace in traces:
            fig.add_trace(trace, row=1, col=n + 1)
        size = data["size"]
        hidden = {"visible": False, "showbackground": False}
        # The axes' names sit at size + 1.1, so the room reaches a bit beyond that.
        x_axis = dict(hidden, range=[-size, size + 1.5])
        y_axis = dict(hidden, range=[-size - 1.5, size + 1.5])
        z_axis = dict(hidden, range=[-0.2, size + 1.5])
        scenes["scene" if n == 0 else "scene2"] = {
            "xaxis": x_axis, "yaxis": y_axis, "zaxis": z_axis,
            "aspectmode": "manual", "aspectratio": {"x": 1, "y": 1, "z": 0.6},
            "annotations": annotations,
            # Seen from the front left and a little above, like the still picture.
            "camera": {"eye": {"x": -0.75, "y": -1.1, "z": 0.6}},
        }
    fig.update_layout(height=500, showlegend=False, paper_bgcolor="white",
                      margin={"l": 10, "r": 10, "t": 60, "b": 10}, **scenes)
    fig.add_annotation(text="Drag a picture to turn it.", x=1, y=1.11, xref="paper", yref="paper",
                       xanchor="right", showarrow=False, font={"size": 12, "color": "#555555"})
    return fig


def _world_pieces(world, data):
    """The plotly traces and labels of one world: floor, axes, arrow, shadow, drop line."""
    import plotly.graph_objects as go

    numbers = data["numbers"]
    size = data["size"]
    traces = []
    annotations = []

    # A floor of graph paper. None breaks the line between squares.
    xs, ys, zs = [], [], []
    for t in range(-size, size + 1):
        xs += [t, t, None, -size, size, None]
        ys += [-size, size, None, t, t, None]
        zs += [0, 0, None, 0, 0, None]
    traces.append(go.Scatter3d(x=xs, y=ys, z=zs, mode="lines", line={"color": PAPER, "width": 2},
                               hoverinfo="skip"))

    # The three axes, each with its name. The up axis says so.
    for name in ["x", "y", "z"]:
        end = (size + 0.5) * np.array(world[name], dtype=float)
        traces.append(go.Scatter3d(x=[0, end[0]], y=[0, end[1]], z=[0, end[2]], mode="lines",
                                   line={"color": INK, "width": 4}, hoverinfo="skip"))
        traces.append(_arrowhead(end, world[name], INK, 0.5))
        label = name + " (up)" if name == world["up"] else name
        spot = (size + 1.1) * np.array(world[name], dtype=float)
        annotations.append({"x": spot[0], "y": spot[1], "z": spot[2], "text": "<b>" + label + "</b>",
                            "showarrow": False, "font": {"size": 15, "color": INK}})

    # The vector: an arrow from home to its tip.
    tip = _tip(world, numbers)
    traces.append(go.Scatter3d(x=[0, tip[0]], y=[0, tip[1]], z=[0, tip[2]], mode="lines",
                               line={"color": ARROW, "width": 8},
                               hovertext=["home", _vector(numbers)], hoverinfo="text"))
    length = float(np.linalg.norm(tip))
    if length > 1e-9:
        traces.append(_arrowhead(tip, tip / length, ARROW, 0.7))
    annotations.append({"x": tip[0], "y": tip[1], "z": tip[2], "text": "<b>" + _vector(numbers) + "</b>",
                        "showarrow": False, "xanchor": "left", "yanchor": "bottom", "xshift": 6,
                        "font": {"size": 15, "color": ARROW}})

    # Its shadow on the floor (dashed gray), and a dashed line straight down to the floor.
    traces.append(go.Scatter3d(x=[0, tip[0]], y=[0, tip[1]], z=[0, 0], mode="lines",
                               line={"color": SHADOW, "width": 4, "dash": "dash"}, hoverinfo="skip"))
    traces.append(go.Scatter3d(x=[tip[0], tip[0]], y=[tip[1], tip[1]], z=[0, tip[2]], mode="lines",
                               line={"color": ARROW, "width": 3, "dash": "dash"}, hoverinfo="skip"))
    annotations.append({"x": tip[0], "y": tip[1], "z": tip[2] / 2, "text": _number(tip[2]) + " up",
                        "showarrow": False, "xanchor": "left", "xshift": 8,
                        "font": {"size": 14, "color": ARROW}})
    return traces, annotations


def _arrowhead(tip, direction, color, length):
    """A cone that ends at tip and points along direction."""
    import plotly.graph_objects as go

    direction = np.array(direction, dtype=float)
    direction = direction / np.linalg.norm(direction)
    return go.Cone(x=[tip[0]], y=[tip[1]], z=[tip[2]],
                   u=[direction[0]], v=[direction[1]], w=[direction[2]],
                   anchor="tip", sizemode="absolute", sizeref=length,
                   colorscale=[[0, color], [1, color]], showscale=False, hoverinfo="skip")


# ---- the still picture (matplotlib), for the PDF ---------------------------------

def _still_picture(fig, data):
    numbers = data["numbers"]
    size = data["size"]
    for n, world in enumerate(data["worlds"]):
        ax = fig.add_subplot(1, 2, n + 1, projection="3d")
        ax.set_axis_off()
        # a floor of graph paper
        for t in range(-size, size + 1):
            ax.plot([t, t], [-size, size], [0, 0], color=PAPER, linewidth=0.7)
            ax.plot([-size, size], [t, t], [0, 0], color=PAPER, linewidth=0.7)
        # the three axes, each with its name
        for name in ["x", "y", "z"]:
            direction = np.array(world[name], dtype=float)
            end = (size + 0.5) * direction
            ax.quiver(0, 0, 0, end[0], end[1], end[2], color=INK, linewidth=1.2, arrow_length_ratio=0.08)
            label = name + " (up)" if name == world["up"] else name
            spot = (size + 1.1) * direction
            if name == world["up"]:
                ax.text(spot[0], spot[1], spot[2], label, fontsize=13, ha="center", fontweight="bold")
            else:
                ax.text(spot[0], spot[1], spot[2], label, fontsize=13, ha="center", va="bottom")
        # the vector, its shadow on the floor and a dashed line straight down
        tip = _tip(world, numbers)
        ax.quiver(0, 0, 0, tip[0], tip[1], tip[2], color=ARROW, linewidth=3, arrow_length_ratio=0.1)
        ax.text(tip[0] + 0.3, tip[1], tip[2] + 0.2, _vector(numbers), fontsize=13, color=ARROW,
                fontweight="bold")
        ax.plot([0, tip[0]], [0, tip[1]], [0, 0], color=SHADOW, linestyle="--", linewidth=1.2)
        ax.plot([tip[0], tip[0]], [tip[1], tip[1]], [0, tip[2]], color=ARROW, linestyle="--", linewidth=1)
        ax.text(tip[0] + 0.2, tip[1], tip[2] / 2, _number(tip[2]) + " up", fontsize=12, color=ARROW)
        ax.set_xlim(-size, size + 1)
        ax.set_ylim(-size - 1, size + 1)
        ax.set_zlim(0, size + 1)
        ax.set_box_aspect((2 * size + 1, 2 * size + 2, size + 1), zoom=1.3)
        ax.view_init(elev=24, azim=-125)
        ax.set_title(world["title"], fontsize=13, fontweight="bold")
    fig.subplots_adjust(left=0, right=1, bottom=0, top=0.93, wspace=0)


# ---- small helpers ----------------------------------------------------------

def _number(value):
    value = float(value)
    if value.is_integer():
        return str(int(value))
    return str(round(value, 2))


def _vector(numbers):
    return "[" + _number(numbers[0]) + ", " + _number(numbers[1]) + ", " + _number(numbers[2]) + "]"
