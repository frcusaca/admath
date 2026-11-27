# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""
robot_picture - what the searching robot of Module 1, Part 1.5 has checked so far.

The robot tries every pair of minutes: c minutes of known move a and d minutes of known move b.
Its loop goes through c_values, and for each c through every d in d_values.
For each pair it works out where the trip c a + d b ends and compares that
with the charger. The picture stops just as the robot reaches one pair:

- Top: the map. A gray dot for every trip checked so far, and the goal.
- Bottom left: the east number of each checked trip, as a post standing on
  the floor of pairs (c, d). A clear sheet floats at the goal's east number.
- Bottom right: the same for the north number.

Each post says how its number compares with the goal's, by colour AND by shape:
    v purple: too low     ^ yellow: too high     o green: hit
The pair being checked right now gets an empty square and a "?".

    robot_picture(a, b, charger, range(-2, 4), range(-2, 4), stop_c=1, stop_d=2)

Leave out stop_c and stop_d to see every pair checked.
"""
import math

import numpy as np

from plot_tool._figure import TurnablePicture

TOO_LOW = "#CC79A7"     # purple (Okabe-Ito)
TOO_HIGH = "#E6C200"    # yellow
HIT = "#009E73"         # green (Okabe-Ito)
CHECKED = "#777777"     # gray dots on the map
INK = "#17242b"         # black-ish: the goal, the start, the square
SHEET = "#888888"       # the clear sheet at the goal's height

LEGEND = "▼ purple: too low     ▲ yellow: too high     ● green: hit"
LEGEND_NOW = "     □ ?: the pair being checked now"
SLOT_NAMES = ["east", "north"]


def robot_picture(a, b, charger, c_values, d_values, stop_c=None, stop_d=None):
    """The robot's map and memory, just as it reaches the pair c = stop_c, d = stop_d.

    a, b         the two known moves, each a vector with 2 numbers, like [1, 2]
    charger      the goal, a vector with 2 numbers, like [7, 4]
    c_values     the minutes of known move a the robot tries, like range(-2, 4)
    d_values     the minutes of known move b the robot tries, like range(-2, 4)
    stop_c, stop_d   the pair being checked now; leave both out to see every pair checked
    """
    a = _two_numbers(a, "a")
    b = _two_numbers(b, "b")
    charger = _two_numbers(charger, "charger")
    c_values = _list_of_numbers(c_values, "c_values")
    d_values = _list_of_numbers(d_values, "d_values")

    # The robot's order: for each c, every d. Checks are numbered from 0.
    checks = []
    for c in c_values:
        for d in d_values:
            spot = c * a + d * b
            checks.append({"number": len(checks), "c": c, "d": d, "spot": spot})

    # Which check is happening now? None means: the robot has checked everything.
    if stop_c is None and stop_d is None:
        now = None
    elif stop_c is None or stop_d is None:
        raise ValueError("Give both stop_c and stop_d, or leave both out to see every pair checked.")
    else:
        now = None
        for check in checks:
            if check["c"] == stop_c and check["d"] == stop_d:
                now = check["number"]
                break
        if now is None:
            raise ValueError(
                "The robot never checks c = " + _number(stop_c) + ", d = " + _number(stop_d)
                + ": that pair is not in c_values and d_values."
            )

    memory = {"a": a, "b": b, "charger": charger, "c_values": c_values, "d_values": d_values,
              "checks": checks, "now": now}
    if now is None:
        description = ("The robot's map and memory after all " + str(len(checks))
                       + " checks, for the charger " + _vector(charger) + ".")
    else:
        description = ("The robot's map and memory for the charger " + _vector(charger)
                       + ", just as it checks c = " + _number(stop_c) + ", d = " + _number(stop_d)
                       + " (check number " + str(now) + ", counting from 0).")
    return TurnablePicture(description, memory, _plotly_picture, _still_picture,
                           still_size=(12, 12.5), height=1050)


# ---- what both pictures need ----------------------------------------------------

def _checked(memory):
    """The checks the robot has finished: all of them before the one happening now."""
    if memory["now"] is None:
        return memory["checks"]
    return memory["checks"][:memory["now"]]


def _legend(memory):
    """What the shapes and colours mean (the square only when a pair is being checked)."""
    if memory["now"] is None:
        return LEGEND
    return LEGEND + LEGEND_NOW


def _compare(height, goal):
    """'low', 'high' or 'hit': how one number of a trip compares with the goal's."""
    if abs(height - goal) < 1e-9:
        return "hit"
    if height < goal:
        return "low"
    return "high"


def _map_limit(memory):
    """Half the width of the map: big enough for every trip the robot will ever check."""
    biggest = max(abs(memory["charger"][0]), abs(memory["charger"][1]), 1)
    for check in memory["checks"]:
        biggest = max(biggest, abs(check["spot"][0]), abs(check["spot"][1]))
    return math.ceil(biggest) + 1


def _floor_edges(memory):
    """The edges of the floor of pairs and of the sheet: half a step beyond the outer pairs."""
    c_low = min(memory["c_values"]) - 0.5
    c_high = max(memory["c_values"]) + 0.5
    d_low = min(memory["d_values"]) - 0.5
    d_high = max(memory["d_values"]) + 0.5
    return c_low, c_high, d_low, d_high


def _height_range(memory):
    """The lowest and highest height of the bottom pictures (the same for both)."""
    low = min(0, memory["charger"][0], memory["charger"][1])
    high = max(0, memory["charger"][0], memory["charger"][1])
    for check in memory["checks"]:
        low = min(low, check["spot"][0], check["spot"][1])
        high = max(high, check["spot"][0], check["spot"][1])
    room = 0.1 * (high - low) + 1
    return low - room, high + room


# ---- the turnable picture (plotly) ----------------------------------------------

def _plotly_picture(memory):
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots

    charger = memory["charger"]
    fig = make_subplots(
        rows=2, cols=2,
        specs=[[{"type": "xy", "colspan": 2}, None], [{"type": "scene"}, {"type": "scene"}]],
        row_heights=[0.42, 0.58], vertical_spacing=0.07, horizontal_spacing=0.06,
        subplot_titles=[
            "<b>Top:</b> where each checked trip c<b>a</b> + d<b>b</b> landed (gray), and the goal",
            "<b>Bottom left:</b> the east number of each checked trip",
            "<b>Bottom right:</b> the north number of each checked trip",
        ],
    )

    # Top: the map, with a gray dot for every checked trip.
    xs = []
    ys = []
    hover = []
    for check in _checked(memory):
        xs.append(check["spot"][0])
        ys.append(check["spot"][1])
        hover.append("check " + str(check["number"]) + ": c = " + _number(check["c"])
                     + ", d = " + _number(check["d"]) + ", lands at " + _vector(check["spot"]))
    fig.add_trace(go.Scatter(x=xs, y=ys, mode="markers", marker={"color": CHECKED, "size": 8},
                             hovertext=hover, hoverinfo="text"), row=1, col=1)
    fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers+text", text=["start"],
                             textposition="bottom right", marker={"color": INK, "size": 8},
                             hoverinfo="skip"), row=1, col=1)
    fig.add_trace(go.Scatter(x=[charger[0]], y=[charger[1]], mode="markers+text",
                             text=["goal " + _vector(charger)], textposition="top right",
                             marker={"color": INK, "size": 14}, hoverinfo="skip"), row=1, col=1)
    limit = _map_limit(memory)
    # The same scale both ways: the map gets narrower instead of showing more.
    fig.update_xaxes(range=[-limit, limit], constrain="domain", gridcolor="#e5e5e5",
                     zeroline=True, zerolinecolor=INK, row=1, col=1)
    fig.update_yaxes(range=[-limit, limit], constrain="domain", gridcolor="#e5e5e5",
                     zeroline=True, zerolinecolor=INK, scaleanchor="x", scaleratio=1, row=1, col=1)

    # Bottom: one 3D picture for each number of the trip.
    low, high = _height_range(memory)
    for slot in range(2):
        for trace in _memory_traces(memory, slot, low, high):
            fig.add_trace(trace, row=2, col=slot + 1)

    scene = {
        "xaxis": {"title": {"text": "c (minutes of a)"}, "tickvals": memory["c_values"]},
        "yaxis": {"title": {"text": "d (minutes of b)"}, "tickvals": memory["d_values"]},
        "aspectmode": "cube",
        # Look from the front right and a little above, like the still picture.
        "camera": {"eye": {"x": 1.55, "y": -2.15, "z": 0.85}, "center": {"x": -0.12, "y": -0.08, "z": 0}},
    }
    east_scene = dict(scene)
    east_scene["zaxis"] = {"title": {"text": "east"}, "range": [low, high]}
    east_scene["annotations"] = [_goal_label(memory, 0)]
    north_scene = dict(scene)
    north_scene["zaxis"] = {"title": {"text": "north"}, "range": [low, high]}
    north_scene["annotations"] = [_goal_label(memory, 1)]

    fig.update_layout(
        height=1050, showlegend=False, paper_bgcolor="white", plot_bgcolor="white",
        margin={"l": 50, "r": 30, "t": 70, "b": 50},
        scene=east_scene, scene2=north_scene,
    )
    fig.add_annotation(text=_legend(memory), x=0, y=-0.035, xref="paper", yref="paper",
                       xanchor="left", showarrow=False, font={"size": 14})
    fig.add_annotation(text="Drag a 3D picture to turn it. Point at a dot or post to read it.",
                       x=1, y=1.065, xref="paper", yref="paper", xanchor="right",
                       showarrow=False, font={"size": 12, "color": "#555555"})
    return fig


def _goal_label(memory, slot):
    """The sheet's name, written at its far corner. (Labels drawn this way always show.)"""
    c_low, c_high, d_low, d_high = _floor_edges(memory)
    goal = memory["charger"][slot]
    return {"x": c_low, "y": d_high, "z": goal, "text": "goal: " + SLOT_NAMES[slot] + " = " + _number(goal),
            "showarrow": False, "xanchor": "left", "yanchor": "bottom", "font": {"size": 13, "color": INK}}


def _memory_traces(memory, slot, low, high):
    """The plotly pieces of one bottom picture: posts, their tops, the sheet, the ?."""
    import plotly.graph_objects as go

    goal = memory["charger"][slot]
    name = SLOT_NAMES[slot]
    colors = {"low": TOO_LOW, "high": TOO_HIGH, "hit": HIT}
    words = {"low": "too low", "high": "too high", "hit": "hit"}

    # Sort the checked trips into three groups: too low, too high, hit.
    groups = {"low": [], "high": [], "hit": []}
    for check in _checked(memory):
        groups[_compare(check["spot"][slot], goal)].append(check)

    traces = []
    for kind in ["low", "high", "hit"]:
        # The posts: a line from the floor up (or down) to the number. None breaks the line.
        xs, ys, zs = [], [], []
        tops_x, tops_y, tops_z, hover = [], [], [], []
        for check in groups[kind]:
            height = check["spot"][slot]
            xs += [check["c"], check["c"], None]
            ys += [check["d"], check["d"], None]
            zs += [0, height, None]
            tops_x.append(check["c"])
            tops_y.append(check["d"])
            tops_z.append(height)
            hover.append("check " + str(check["number"]) + ": c = " + _number(check["c"])
                         + ", d = " + _number(check["d"]) + "<br>" + name + " = " + _number(height)
                         + ", " + words[kind] + " (goal " + _number(goal) + ")")
        if not tops_x:
            continue
        traces.append(go.Scatter3d(x=xs, y=ys, z=zs, mode="lines",
                                   line={"color": colors[kind], "width": 4}, hoverinfo="skip"))
        # The tops: a shape as well as a colour. 3D markers have no triangles, so ▼ and ▲ are letters.
        if kind == "hit":
            traces.append(go.Scatter3d(x=tops_x, y=tops_y, z=tops_z, mode="markers",
                                       marker={"symbol": "circle", "size": 7, "color": HIT,
                                               "line": {"color": INK, "width": 1}},
                                       hovertext=hover, hoverinfo="text"))
        else:
            glyph = "▼" if kind == "low" else "▲"
            traces.append(go.Scatter3d(x=tops_x, y=tops_y, z=tops_z, mode="text",
                                       text=[glyph] * len(tops_x), textposition="middle center",
                                       textfont={"color": colors[kind], "size": 18},
                                       hovertext=hover, hoverinfo="text"))

    # The clear sheet at the goal's height (its name is a scene annotation, see _goal_label).
    c_low, c_high, d_low, d_high = _floor_edges(memory)
    traces.append(go.Surface(x=[c_low, c_high], y=[d_low, d_high], z=[[goal, goal], [goal, goal]],
                             colorscale=[[0, SHEET], [1, SHEET]], showscale=False, opacity=0.25,
                             hoverinfo="skip"))

    # The pair being checked now: an empty square on the floor with a ? above it.
    if memory["now"] is not None:
        check = memory["checks"][memory["now"]]
        traces.append(go.Scatter3d(x=[check["c"]], y=[check["d"]], z=[0], mode="markers",
                                   marker={"symbol": "square-open", "size": 9, "color": INK},
                                   hovertext=["check " + str(check["number"]) + ": c = "
                                              + _number(check["c"]) + ", d = " + _number(check["d"])
                                              + ", being checked now"],
                                   hoverinfo="text"))
        traces.append(go.Scatter3d(x=[check["c"]], y=[check["d"]], z=[0.12 * (high - low)],
                                   mode="text", text=["<b>?</b>"], textfont={"size": 20, "color": INK},
                                   hoverinfo="skip"))
    return traces


# ---- the still picture (matplotlib), for the PDF ---------------------------------

def _still_picture(fig, memory):
    charger = memory["charger"]
    limit = _map_limit(memory)

    # Top: the map.
    top = fig.add_axes([0.27, 0.53, 0.46, 0.42])
    top.set_xlim(-limit, limit)
    top.set_ylim(-limit, limit)
    top.set_aspect("equal")
    top.grid(True, color="#e5e5e5")
    top.axhline(0, color=INK, linewidth=0.8)
    top.axvline(0, color=INK, linewidth=0.8)
    for check in _checked(memory):
        top.plot(check["spot"][0], check["spot"][1], "o", color=CHECKED, markersize=5)
    top.plot(charger[0], charger[1], "o", color=INK, markersize=10)
    top.text(charger[0] + 0.04 * limit, charger[1] + 0.04 * limit, "goal " + _vector(charger), fontsize=11)
    top.plot(0, 0, "o", color=INK, markersize=5)
    top.text(0.03 * limit, -0.09 * limit, "start", fontsize=9)
    top.set_title(r"Top: where each checked trip $c\mathbf{a} + d\mathbf{b}$ landed (gray), and the goal",
                  fontsize=11, fontweight="bold", loc="left")

    # Bottom: one 3D picture for each number of the trip.
    low, high = _height_range(memory)
    markers = {"low": "v", "high": "^", "hit": "o"}
    colors = {"low": TOO_LOW, "high": TOO_HIGH, "hit": HIT}
    c_low, c_high, d_low, d_high = _floor_edges(memory)
    for slot in range(2):
        goal = charger[slot]
        name = SLOT_NAMES[slot]
        ax = fig.add_axes([0.02 + 0.49 * slot, 0.04, 0.47, 0.46], projection="3d")
        # the clear sheet at the goal's height, named at its far corner
        sheet_c, sheet_d = np.meshgrid([c_low, c_high], [d_low, d_high])
        ax.plot_surface(sheet_c, sheet_d, np.full_like(sheet_c, goal, dtype=float), alpha=0.13, color="gray")
        ax.text(c_low, d_high, goal, "goal: " + name + " = " + _number(goal), fontsize=10)
        # a post for every checked trip
        for check in _checked(memory):
            height = check["spot"][slot]
            kind = _compare(height, goal)
            ax.plot([check["c"], check["c"]], [check["d"], check["d"]], [0, height],
                    color=colors[kind], linewidth=1.4)
            ax.scatter([check["c"]], [check["d"]], [height], color=colors[kind], marker=markers[kind],
                       s=45, edgecolors="black", linewidths=0.4, depthshade=False)
        # the pair being checked now
        if memory["now"] is not None:
            check = memory["checks"][memory["now"]]
            ax.scatter([check["c"]], [check["d"]], [0], marker="s", color="white", edgecolors="black",
                       s=80, depthshade=False)
            ax.text(check["c"], check["d"], 0.08 * (high - low), "?", fontsize=15, fontweight="bold")
        ax.set_xlabel("c (minutes of a)")
        ax.set_ylabel("d (minutes of b)")
        ax.set_zlabel(name)
        ax.set_xticks(memory["c_values"])
        ax.set_yticks(memory["d_values"])
        ax.set_zlim(low, high)
        ax.view_init(elev=18, azim=-55)
        ax.set_box_aspect(None, zoom=0.85)      # a little smaller, so the axis names fit
        side = "left" if slot == 0 else "right"
        ax.set_title("Bottom " + side + ": the " + name + " number of each checked trip",
                     fontsize=11, fontweight="bold", loc="left")
    fig.text(0.03, 0.01, _legend(memory), fontsize=11)


# ---- small helpers ----------------------------------------------------------

def _two_numbers(vector, name):
    array = np.asarray(vector, dtype=float)
    if array.shape != (2,):
        raise ValueError(name + " must be a vector with 2 numbers, like [1, 2]. It has shape "
                         + str(array.shape) + ".")
    return array


def _list_of_numbers(values, name):
    numbers = []
    for value in values:
        numbers.append(_tidy(value))
    if len(numbers) == 0:
        raise ValueError(name + " is empty: give the robot at least one number to try, like range(-2, 4).")
    return numbers


def _tidy(number):
    """Whole numbers stay whole (2, not 2.0)."""
    number = float(number)
    if number.is_integer():
        return int(number)
    return number


def _number(value):
    value = _tidy(value)
    if isinstance(value, int):
        return str(value)
    return str(round(value, 2))


def _vector(vector):
    return "[" + _number(vector[0]) + ", " + _number(vector[1]) + "]"
