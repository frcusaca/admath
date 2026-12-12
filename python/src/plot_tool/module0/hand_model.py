# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""
right_hand_model - a 3D hand on the axes that shows the right-hand rule (Module 0, Part 0.1).

    right_hand_model()                              # point rule, right hand, 3D view
    right_hand_model(mode="curl", hand="left", view="top")

Drag to turn it; buttons switch the rule (point or curl), the hand (right or left) and the view.
The left hand comes with a left-handed set of axes: the y axis flips, x and z stay.

Ported from the user's right_hand_rule.py (inputs/2026/12/11/), with their permission.

The value has the three parts every plot_tool picture has: text/html (the model), image/png
(a still drawn by matplotlib, for the PDF) and text/plain (one sentence).

How the model reaches the page:
- The model is a small web page of its own, shown inside an <iframe srcdoc="...">, so its styles
  and scripts stay apart from the notebook's page and several models can share a page.
- three.js (static/three.min.js, vendored, no CDN) goes inside each model's page. The page is a
  separate document, so it cannot share the notebook's copy without reaching out of the iframe.
  That costs about 0.6 MB per model, so a lesson shows few models; each has buttons for every
  rule, hand and view.
- The model's program is static/right_hand_model.js.
"""
import base64
import io
import json
from pathlib import Path

import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from plot_tool._figure import _escape_attribute, _wanted

MODES = ("fingers", "curl")
HANDS = ("right", "left")
VIEWS = ("iso", "top", "front")

INK = "#17242b"         # the axes (the same as right_hand_rule()'s)
THUMB = "#CC79A7"       # the curled fingers and the thumb (the same as right_hand_rule()'s)

STATIC = Path(__file__).resolve().parent.parent / "static"

# What the model says, in one sentence, for each rule and hand.
SENTENCES = {
    ("fingers", "right"): "A right hand on the axes: the index finger points along x, the other fingers along y, "
                          "and the thumb along z. These axes are right-handed.",
    ("curl", "right"): "A right hand on the axes: the fingers curl from x toward y and the thumb points along z. "
                       "These axes are right-handed.",
    ("fingers", "left"): "A left hand on the axes with y flipped: the index finger points along x, the other fingers "
                         "along y, and the thumb along z. These axes are left-handed.",
    ("curl", "left"): "A left hand on the axes with y flipped: the fingers curl from x toward y and the thumb "
                      "points along z. These axes are left-handed.",
}

# The camera of each view, as matplotlib's (elevation, azimuth) in degrees; the model uses the same angles.
CAMERA = {"iso": (24, 28), "top": (88, -90), "front": (6, -90)}


def right_hand_model(mode="fingers", hand="right", view="iso", height=420, controls=True, caption=True):
    """A 3D hand on the axes you can turn, with buttons for the rule, the hand and the view.

    mode:     "fingers" (the point rule: index finger along x, the other fingers along y, thumb along z)
              or "curl" (fingers curl from x toward y, thumb along z).
    hand:     "right", or "left" (a left hand with a left-handed set of axes: y is flipped).
    view:     "iso" (a 3D view), "top" (looking down the z axis) or "front".
    height:   height of the 3D part, in pixels.
    controls: show the buttons.   caption: show the sentence under the model.
    """
    _check("mode", mode, MODES)
    _check("hand", hand, HANDS)
    _check("view", view, VIEWS)
    try:
        height = int(height)
    except (TypeError, ValueError):
        height = 0
    if height < 150:
        raise ValueError("height must be a whole number of pixels, at least 150. It got " + repr(height) + ".")
    options = {"mode": mode, "hand": hand, "view": view, "height": height,
               "controls": bool(controls), "caption": bool(caption)}
    return HandModel(SENTENCES[(mode, hand)], options)


def _check(name, value, allowed):
    if value not in allowed:
        raise ValueError(name + " must be one of " + ", ".join(repr(a) for a in allowed)
                         + ". It got " + repr(value) + ".")


class HandModel:
    """The value right_hand_model() gives back; a notebook shows it as HTML, a PDF as a PNG."""

    def __init__(self, description, options):
        self.description = description
        self.options = options

    def __repr__(self):
        return self.description

    def _repr_mimebundle_(self, include=None, exclude=None):
        bundle = {"text/plain": self.description}
        if _wanted("image/png", include, exclude):
            bundle["image/png"] = base64.b64encode(self.figure_png()).decode("ascii")
        if _wanted("text/html", include, exclude):
            bundle["text/html"] = self.html()
        return bundle

    def page(self):
        """The model as a whole web page: three.js, the model's program and one line that starts it."""
        three = (STATIC / "three.min.js").read_text(encoding="utf-8")
        program = (STATIC / "right_hand_model.js").read_text(encoding="utf-8")
        options = json.dumps(self.options)
        return (
            '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>Right-hand rule model</title>\n"
            "<style>:root{color-scheme:light}body{margin:0;padding:12px;background:#fff}</style>\n"
            "</head><body>\n<div id=\"app\"></div>\n"
            "<script>" + _inside_script(three) + "</script>\n"
            "<script>" + _inside_script(program) + "</script>\n"
            "<script>createRightHandModel(document.getElementById('app'), " + options + ");</script>\n"
            "</body></html>"
        )

    def html(self):
        """An <iframe> that holds the model's page (srcdoc), tall enough for a caption of three lines and two rows of buttons (a narrow page wraps them)."""
        o = self.options
        frame_height = o["height"] + 24 + (120 if o["caption"] else 0) + (120 if o["controls"] else 0)
        # Only & and " need escaping inside a double-quoted attribute; < and > are fine there.
        srcdoc = self.page().replace("&", "&amp;").replace('"', "&quot;")
        return ('<iframe class="plot-tool-hand" srcdoc="' + srcdoc + '" style="width: 100%; height: '
                + str(frame_height) + 'px; border: 0" title="' + _escape_attribute(self.description)
                + '"></iframe>')

    def figure_png(self):
        """The still picture, as the bytes of a PNG file."""
        fig = Figure(figsize=(6.5, 4.8), dpi=80)
        FigureCanvasAgg(fig)
        _still(fig, self.options)
        buffer = io.BytesIO()
        fig.savefig(buffer, format="png")
        return buffer.getvalue()


def _inside_script(text):
    # A literal "</script" would end the <script> tag early; "<\/" means the same to JavaScript.
    return text.replace("</script", "<\\/script").replace("</SCRIPT", "<\\/SCRIPT")


# ---- the still picture (the PDF) -------------------------------------------------

def _still(fig, options):
    """The axes of the model's hand, with the rule drawn on them and said in words."""
    left = options["hand"] == "left"
    thumb_name = "left thumb" if left else "right thumb"
    x_axis = np.array([1.0, 0.0, 0.0])
    y_axis = np.array([0.0, -1.0 if left else 1.0, 0.0])      # the left hand's y is flipped
    z_axis = np.array([0.0, 0.0, 1.0])
    size = 3.0

    ax = fig.add_subplot(1, 1, 1, projection="3d")
    ax.set_axis_off()
    point_rule = options["mode"] == "fingers"
    names = {"x": "x (index finger)", "y": "y (other fingers)", "z": "z (thumb)"} if point_rule else \
            {"x": "x", "y": "y", "z": "z"}
    for name, direction in (("x", x_axis), ("y", y_axis), ("z", z_axis)):
        end = size * direction
        ax.quiver(0, 0, 0, end[0], end[1], end[2], color=INK, linewidth=1.6, arrow_length_ratio=0.08)
        spot = (size + (1.3 if point_rule else 0.5)) * direction
        ax.text(spot[0], spot[1], spot[2], names[name], fontsize=13, fontweight="bold", ha="center", color=INK)
    if not point_rule:
        # the curled fingers, a quarter circle from x toward y, with the thumb along z
        steps = 16
        arc = []
        for step in range(steps + 1):
            angle = (np.pi / 2) * step / steps
            arc.append(1.4 * (np.cos(angle) * x_axis + np.sin(angle) * y_axis))
        arc = np.array(arc)
        ax.plot(arc[:, 0], arc[:, 1], arc[:, 2], color=THUMB, linewidth=3)
        ax.quiver(arc[-2, 0], arc[-2, 1], arc[-2, 2], 0.5 * y_axis[0], 0.5 * y_axis[1], 0.5 * y_axis[2],
                  color=THUMB, linewidth=3, arrow_length_ratio=0.8)
        middle = arc[len(arc) // 2] * 1.35
        ax.text(middle[0], middle[1], middle[2], "fingers curl", fontsize=12, color=THUMB, ha="center")
    thumb_tip = 2.0 * z_axis
    ax.quiver(0, 0, 0, thumb_tip[0], thumb_tip[1], thumb_tip[2], color=THUMB, linewidth=5, arrow_length_ratio=0.18)
    ax.text(0.6, 0, 1.6, thumb_name, fontsize=12, color=THUMB, ha="left")
    ax.set_xlim(-size - 1, size + 2)
    ax.set_ylim(-size - 2, size + 2)
    ax.set_zlim(-size, size + 2)
    ax.set_box_aspect((2 * size + 3, 2 * size + 4, 2 * size + 2), zoom=2.1)
    elevation, azimuth = CAMERA[options["view"]]
    ax.view_init(elev=elevation, azim=azimuth)
    system = "left-handed axes" if left else "right-handed axes"
    rule = "point rule" if point_rule else "curl rule"
    ax.set_title(("Left" if left else "Right") + " hand, " + system + " (" + rule + ")",
                 fontsize=13, fontweight="bold")
    fig.subplots_adjust(left=0, right=1, bottom=0, top=0.92)
