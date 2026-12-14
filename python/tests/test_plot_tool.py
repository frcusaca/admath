# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import base64
import json
import re
import sys
import tomllib
from pathlib import Path

import numpy as np
import pytest

from plot_tool import _figure
from plot_tool.module0 import hand_model
from plot_tool.module0.part1 import (MIRROR, OURS, ROBLOX, _tip, handedness, right_hand_model, right_hand_rule,
                                     which_way_is_up)
from plot_tool.module1.part5 import _checked, _compare, robot_picture
from plot_tool.module3.part6 import supply_range

A = [1, 2]
B = [3, 1]
CHARGER = [7, 4]


def robot(**stop):
    return robot_picture(A, B, CHARGER, range(-2, 4), range(-2, 4), **stop)


def figure_json(html):
    """The figure handed to Plotly.newPlot, read back from the HTML."""
    match = re.search(r"var figure = (\{.*\});\n", html)
    assert match
    return json.loads(match.group(1))


@pytest.fixture(autouse=True)
def fresh_session(monkeypatch):
    """Each test starts as a new Python session that has not sent plotly's program yet."""
    monkeypatch.setattr(_figure, "_plotly_program_sent", False)


# ---- Module 1, Part 1.5: the robot -----------------------------------------------

def test_the_robot_checks_c_first_then_every_d_and_counts_from_0():
    picture = robot(stop_c=1, stop_d=2)
    memory = picture.data
    assert len(memory["checks"]) == 36
    assert [(k["c"], k["d"]) for k in memory["checks"][:7]] == [
        (-2, -2), (-2, -1), (-2, 0), (-2, 1), (-2, 2), (-2, 3), (-1, -2)]
    assert memory["now"] == 22            # the lesson says: check number 22, the 23rd check
    assert len(_checked(memory)) == 22
    assert "check number 22, indexed from 0" in repr(picture)


def test_a_half_hit_is_green_in_one_number_only():
    memory = robot(stop_c=1, stop_d=2).data
    half = [k for k in memory["checks"] if (k["c"], k["d"]) == (-2, 3)][0]
    assert half["spot"].tolist() == [7, -1]
    assert _compare(half["spot"][0], CHARGER[0]) == "hit"
    assert _compare(half["spot"][1], CHARGER[1]) == "low"
    hits = [k for k in _checked(memory) if _compare(k["spot"][0], 7) == "hit" and _compare(k["spot"][1], 4) == "hit"]
    assert hits == []                     # the real hit, c = 1 and d = 2, is the one being checked


def test_without_a_stop_every_pair_is_checked():
    picture = robot()
    assert picture.data["now"] is None
    assert len(_checked(picture.data)) == 36
    assert "after all 36 checks" in repr(picture)


@pytest.mark.parametrize(
    "args, kwargs, message",
    [
        ((A, B, CHARGER, range(-2, 4), range(-2, 4)), {"stop_c": 1}, "both stop_c and stop_d"),
        ((A, B, CHARGER, range(-2, 4), range(-2, 4)), {"stop_c": 9, "stop_d": 2}, "never checks c = 9"),
        (([1, 2, 3], B, CHARGER, range(3), range(3)), {}, "a must be a vector with 2 numbers"),
        ((A, B, [7], range(3), range(3)), {}, "charger must be"),
        ((A, B, CHARGER, [], range(3)), {}, "c_values is empty"),
    ],
)
def test_robot_friendly_errors(args, kwargs, message):
    with pytest.raises(ValueError, match=message):
        robot_picture(*args, **kwargs)


def test_robot_bundle_has_html_png_and_text():
    bundle = robot(stop_c=1, stop_d=2)._repr_mimebundle_()
    assert set(bundle) == {"text/plain", "text/html", "image/png"}
    assert base64.b64decode(bundle["image/png"]).startswith(b"\x89PNG")


def test_robot_plotly_figure_has_a_map_and_two_3d_memories():
    figure = figure_json(robot(stop_c=1, stop_d=2).html())
    layout = figure["layout"]
    assert "scene" in layout and "scene2" in layout
    assert layout["scene"]["annotations"][0]["text"] == "goal: east = 7"
    assert layout["scene2"]["annotations"][0]["text"] == "goal: north = 4"
    assert layout["scene"]["zaxis"]["title"]["text"] == "east"
    # the map's gray dots: one per finished check
    dots = [t for t in figure["data"] if t["type"] == "scatter" and t.get("hoverinfo") == "text"][0]
    assert len(dots["hovertext"]) == 22
    assert dots["hovertext"][5] == "check 5: c = -2, d = 3, lands at [7, -1]"
    # shapes as well as colors: the tops are ▼, ▲ and circles, and the ? is there
    texts = [str(t.get("text")) for t in figure["data"] if t["type"] == "scatter3d"]
    assert any("▼" in t for t in texts) and any("▲" in t for t in texts) and any("?" in t for t in texts)


def test_robot_uses_no_blue_or_orange():
    html = robot(stop_c=1, stop_d=2).html(include_program=False).lower()
    figure = html.split("var config", 1)[0]
    for color in ["#0072b2", "#56b4e9", "#e69f00", "#d55e00", "#1c6bb0", "#c44d1c"]:
        assert color not in figure


# ---- Module 0, Part 0.1: which way is up -------------------------------------------

def test_the_same_list_makes_two_arrows():
    assert _tip(OURS, np.array([3, 2, 4])).tolist() == [3, 2, 4]       # [east, away, up]: 4 up
    assert _tip(ROBLOX, np.array([3, 2, 4])).tolist() == [3, -4, 2]    # y is up, z toward you: 2 up
    assert repr(which_way_is_up([3, 2, 4])) == (
        "The list [3, 2, 4] drawn twice: with z up it rises 4, with y up (Roblox) it rises 2.")


def test_which_way_is_up_bundle_and_labels():
    picture = which_way_is_up([3, 2, 4])
    bundle = picture._repr_mimebundle_()
    assert set(bundle) == {"text/plain", "text/html", "image/png"}
    figure = figure_json(bundle["text/html"])
    ours = [a["text"] for a in figure["layout"]["scene"]["annotations"]]
    roblox = [a["text"] for a in figure["layout"]["scene2"]["annotations"]]
    assert "<b>z (up)</b>" in ours and "4 up" in ours
    assert "<b>y (up)</b>" in roblox and "2 up" in roblox


def test_which_way_is_up_needs_3_numbers():
    with pytest.raises(ValueError, match="3 numbers"):
        which_way_is_up([3, 2])


def test_both_worlds_of_which_way_is_up_are_right_handed_and_the_mirror_is_left_handed():
    assert handedness(OURS) == "right"
    assert handedness(ROBLOX) == "right"      # Roblox: x right, y up, z toward you
    assert handedness(MIRROR) == "left"       # z flipped
    flipped = {"x": OURS["x"], "y": OURS["y"], "z": [0, 0, -1]}
    assert handedness(flipped) == "left"


def test_right_hand_rule_thumb_lies_along_z_only_on_right_handed_axes():
    picture = right_hand_rule()
    bundle = picture._repr_mimebundle_()
    assert set(bundle) == {"text/plain", "text/html", "image/png"}
    assert base64.b64decode(bundle["image/png"])[:4] == b"\x89PNG"
    figure = figure_json(bundle["text/html"])
    # each scene says "right thumb"; the Scatter3d thumb is the thick line from home along x cross y
    for scene, world in [("scene", OURS), ("scene2", ROBLOX), ("scene3", MIRROR)]:
        texts = [a["text"] for a in figure["layout"][scene]["annotations"]]
        assert "right thumb" in texts and "fingers" in texts
        assert [t for t in texts if t in ("<b>x</b>", "<b>y</b>", "<b>z</b>")] == ["<b>x</b>", "<b>y</b>", "<b>z</b>"]
    titles = [a["text"] for a in figure["layout"]["annotations"] if a["text"].startswith("<b>")]
    assert titles == ["<b>Right-handed: this course (z up)</b>", "<b>Right-handed: Roblox Studio (y up)</b>",
                      "<b>Left-handed: z the other way</b>"]
    lines = [t for t in figure["data"] if t["type"] == "scatter3d" and t["line"]["width"] == 12]
    ends = [[t["x"][1], t["y"][1], t["z"][1]] for t in lines]
    assert np.allclose(ends[0], [0, 0, 2.6])          # ours: the thumb is along z (up)
    assert np.allclose(ends[1], [0, -2.6, 0])         # Roblox: z toward you
    assert np.allclose(ends[2], [0, -2.6, 0])         # the mirror: thumb toward you, z points away


def test_right_hand_rule_uses_none_of_the_explorers_or_vecdraws_blue_and_orange():
    html = right_hand_rule().html(include_program=False).lower()
    figure = html.split("var config", 1)[0]
    for color in ["#0072b2", "#56b4e9", "#e69f00", "#d55e00", "#1c6bb0", "#c44d1c"]:
        assert color not in figure


def test_right_hand_rules_axes_take_the_cad_colors_like_the_hand_model():
    html = right_hand_rule().html(include_program=False).lower()
    figure = html.split("var config", 1)[0]
    for color in ["#e24b4a", "#2f9a3e", "#378add"]:              # x red, y green, z blue
        assert color in figure
    assert "#17242b" not in figure                                # no ink axes left
    assert right_hand_rule().figure_png()[:4] == b"\x89PNG"


# ---- how the pictures reach the page ----------------------------------------------

def test_the_first_picture_carries_plotly_and_later_ones_reuse_it():
    first = which_way_is_up().html()
    second = which_way_is_up().html()
    assert "(function (define, module, exports) {" in first and len(first) > 1_000_000
    assert "(function (define, module, exports) {" not in second and len(second) < 100_000
    # a page without plotly (say, reopened later) fetches it from plotly's website
    assert "https://cdn.plot.ly/plotly-" in second and "window.Plotly" in second


def test_colab_always_fetches_plotly(monkeypatch):
    monkeypatch.setitem(sys.modules, "google.colab", object())
    html = which_way_is_up().html()
    assert "(function (define, module, exports) {" not in html
    assert "https://cdn.plot.ly/plotly-" in html
    assert re.search(r'script\.integrity = "sha256-[A-Za-z0-9+/]{43}=";', html)


def test_plotly_program_cannot_end_the_script_tag_early():
    html = which_way_is_up().html(include_program=True)
    for body in html.split("<script>")[1:]:
        assert "</script" not in body.rsplit("</script>", 1)[0].lower()


def test_without_plotly_the_still_picture_remains(monkeypatch):
    monkeypatch.setitem(sys.modules, "plotly", None)     # import plotly now fails
    bundle = which_way_is_up()._repr_mimebundle_()
    assert set(bundle) == {"text/plain", "image/png"}


def test_bundle_respects_include():
    bundle = which_way_is_up()._repr_mimebundle_(include=["image/png"])
    assert set(bundle) == {"text/plain", "image/png"}
    assert _figure._plotly_program_sent is False         # no HTML was made, so nothing was sent


def test_the_wheel_ships_plot_tool_next_to_vecdraw():
    pyproject = tomllib.loads((Path(__file__).parents[1] / "pyproject.toml").read_text())
    assert pyproject["tool"]["hatch"]["build"]["targets"]["wheel"]["packages"] == ["src/vecdraw", "src/plot_tool"]
    assert "src/plot_tool" in pyproject["tool"]["hatch"]["build"]["targets"]["sdist"]["include"]
    assert any(d.startswith("plotly") for d in pyproject["project"]["dependencies"])


# ---- Module 0, Part 0.1: the hand model (three.js) ---------------------------------

STATIC = Path(__file__).parents[1] / "src" / "plot_tool" / "static"


def test_the_hand_model_bundle_has_html_png_and_text():
    bundle = right_hand_model()._repr_mimebundle_()
    assert set(bundle) == {"text/plain", "text/html", "image/png"}
    assert "right hand" in bundle["text/plain"].lower() and "right-handed" in bundle["text/plain"]
    assert base64.b64decode(bundle["image/png"])[:4] == b"\x89PNG"
    assert bundle["text/html"].startswith("<iframe ") and "srcdoc=" in bundle["text/html"]


def test_the_hand_model_carries_three_js_and_asks_the_network_for_nothing():
    model = right_hand_model(mode="curl", hand="left", view="top")
    page = model.page()
    assert (STATIC / "three.min.js").read_text(encoding="utf-8") in page      # three.js itself is inside
    assert "createRightHandModel(document.getElementById('app'), " in page
    html = model.html()
    assert '"mode": "curl", "hand": "left", "view": "top"' in html.replace("&quot;", '"')
    for outside in ("cdnjs", "cdn.", "unpkg", "jsdelivr"):
        assert outside not in html
    assert re.search(r"<script[^>]*\ssrc=", page) is None                       # no <script src=...> at all
    assert page.lower().count("</script") == 3                                  # three, the model, the start line


def test_the_hand_model_html_stays_one_attribute():
    html = right_hand_model().html()
    srcdoc = re.search(r'srcdoc="([^"]*)"', html).group(1)                      # no stray " inside the attribute
    assert "&quot;" in srcdoc and "<!DOCTYPE html>" in srcdoc


def test_the_hand_model_does_not_touch_plotly():
    right_hand_model()._repr_mimebundle_()
    assert _figure._plotly_program_sent is False


def test_the_hand_model_still_draws_for_every_rule_hand_and_view():
    for mode in ("fingers", "curl"):
        for hand in ("right", "left"):
            for view in ("iso", "top", "front"):
                assert right_hand_model(mode, hand, view).figure_png()[:4] == b"\x89PNG"


def test_the_hand_model_axes_are_cad_colored_in_the_model_and_the_still():
    program = (STATIC / "right_hand_model.js").read_text(encoding="utf-8").lower()
    colors = re.search(r"var axis_color = \{(.*?)\};", program, re.S).group(1)
    assert "x: 0xe24b4a" in colors and "y: 0x2f9a3e" in colors and "z: 0x378add" in colors   # red, green, blue
    assert hand_model.AXIS_COLORS == {"x": "#E24B4A", "y": "#2F9A3E", "z": "#378ADD"}       # the still agrees
    assert "0xcc79a7" in program                                                # right_hand_rule()'s reddish purple


def test_the_hand_models_3d_view_looks_at_the_palm_from_minus_x_plus_y_plus_z():
    def direction(elevation, azimuth):
        e, a = np.radians(elevation), np.radians(azimuth)
        return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    right = direction(*hand_model._camera("iso", "right"))
    left = direction(*hand_model._camera("iso", "left"))
    assert np.allclose(right, np.array([-1, 1, 1]) / np.sqrt(3))       # the still, right hand
    assert np.allclose(left, np.array([-1, -1, 1]) / np.sqrt(3))       # the left hand's palm faces -y
    program = (STATIC / "right_hand_model.js").read_text(encoding="utf-8")
    assert "iso: [135, ISO_ELEVATION]" in program                        # the model uses the same angles
    assert "if (v === 'iso' && state.hand === 'left') taz = -taz;" in program
    assert right_hand_model().options["view"] == "iso"                  # and opens on it


@pytest.mark.parametrize("kwargs, message", [
    ({"mode": "point"}, "mode must be one of 'fingers', 'curl'"),
    ({"hand": "both"}, "hand must be one of 'right', 'left'"),
    ({"view": "side"}, "view must be one of 'iso', 'top', 'front'"),
    ({"height": 20}, "height must be a whole number of pixels"),
    ({"height": "tall"}, "height must be a whole number of pixels"),
])
def test_the_hand_model_friendly_errors(kwargs, message):
    with pytest.raises(ValueError, match=message):
        right_hand_model(**kwargs)


# ---- Module 3, Part 3.6: the supply robot's range ----------------------------------

S1 = [1, 0, 1]
S2 = [0, 1, 1]


def sheet():
    return supply_range(S1, S2, [[1, 2, 3], [1, 1, 0]])


def test_the_edge_on_view_looks_along_the_sheet_and_is_level():
    view = sheet().data["edge_on"]
    across = np.cross(S1, S2)                       # sticks out of the sheet
    assert abs(np.dot(view, across)) < 1e-9         # the view lies in the sheet, so the sheet is a line
    assert abs(view[2]) < 1e-9                      # looking level: z stays up
    assert view[1] < 0                              # from the front, like the tilted view


def test_each_explorer_gets_a_stretch_through_the_base():
    picture = sheet()
    lines = picture.data["lines"]
    assert [line["name"] for line in lines] == ["[1, 2, 3]", "[1, 1, 0]"]
    for line in lines:
        far = line["reach"] * line["e"]
        assert np.isclose(np.max(np.abs(far)), 3.6)
    assert repr(picture).endswith("and the line of each explorer: [1, 2, 3], [1, 1, 0].")


def test_sheet_plotly_figure_has_labels_buttons_and_z_up():
    figure = figure_json(sheet().html())
    scene = figure["layout"]["scene"]
    labels = [a["text"] for a in scene["annotations"]]
    assert "<b>[1, 2, 3]</b>" in labels and "<b>[1, 1, 0]</b>" in labels
    assert "base" in labels and "the supply robot's range" in labels
    assert "<b>s<sub>1</sub></b>" in labels and "<b>s<sub>2</sub></b>" in labels
    assert scene["camera"]["up"] == {"x": 0, "y": 0, "z": 1}
    buttons = figure["layout"]["updatemenus"][0]["buttons"]
    edge = buttons[1]["args"][0]["scene.camera"]
    assert buttons[1]["label"].startswith("Edge-on")
    assert abs(edge["eye"]["z"]) < 1e-9 and edge["projection"]["type"] == "orthographic"
    # the sheet's grid lines: 5 whole minutes of s1 and 5 of s2
    grid = [t for t in figure["data"] if t["type"] == "scatter3d" and t.get("hoverinfo") == "skip"][0]
    assert grid["x"].count(None) == 10


def test_sheet_bundle_has_html_png_and_text():
    bundle = sheet()._repr_mimebundle_()
    assert set(bundle) == {"text/plain", "text/html", "image/png"}
    assert base64.b64decode(bundle["image/png"]).startswith(b"\x89PNG")


def test_sheet_uses_no_blue_or_orange():
    html = sheet().html(include_program=False).lower()
    figure = html.split("var config", 1)[0]
    for color in ["#0072b2", "#56b4e9", "#e69f00", "#d55e00"]:
        assert color not in figure


@pytest.mark.parametrize(
    "args, message",
    [
        (([1, 0, 1], [2, 0, 2], [[1, 2, 3]]), "lie along one line"),
        (([1, 0], [0, 1, 1], [[1, 2, 3]]), "s1 must be a vector with 3 numbers"),
        ((S1, S2, [[0, 0, 0]]), "never leaves the base"),
        ((S1, S2, []), "explorers is empty"),
    ],
)
def test_sheet_friendly_errors(args, message):
    with pytest.raises(ValueError, match=message):
        supply_range(*args)


# ---- where plotly's program goes -------------------------------------------------

def test_in_a_notebook_the_program_is_its_own_output_before_the_first_picture(monkeypatch):
    # Quarto moves an output that holds plotly's program to the top of the page; a
    # picture inside that output went above the title (2026-11-24). So the program
    # goes out alone, once, and the pictures only draw.
    import IPython
    import IPython.display

    shown = []
    monkeypatch.setattr(IPython, "get_ipython", lambda: object())
    monkeypatch.setattr(IPython.display, "display", lambda obj, raw=False: shown.append(obj))
    first = robot(stop_c=1, stop_d=2)._repr_mimebundle_()
    second = robot(stop_c=0, stop_d=0)._repr_mimebundle_()
    assert len(shown) == 1 and "* plotly.js v" in shown[0]["text/html"]
    assert "* plotly.js v" not in first["text/html"] and "plot-tool-figure" in first["text/html"]
    assert "* plotly.js v" not in second["text/html"]


def test_outside_a_notebook_the_first_picture_still_carries_the_program(monkeypatch):
    import IPython

    monkeypatch.setattr(IPython, "get_ipython", lambda: None)
    html = robot(stop_c=1, stop_d=2)._repr_mimebundle_()["text/html"]
    assert "* plotly.js v" in html
