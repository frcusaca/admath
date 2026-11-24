# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""
TurnablePicture - one picture, two ways to show it.

A notebook cell can show a value in several forms at once (a "mimebundle"),
and whoever displays it picks the form it can use:

- text/html: a plotly picture you can turn with the mouse. Jupyter, Colab and
  the course website (Quarto) show this one.
- image/png: a still picture drawn by matplotlib. The PDF shows this one.
- text/plain: one sentence that says what the picture shows.

vecdraw.explore.explore_angles works the same way.

Where plotly's JavaScript comes from:
- In Colab, from plotly's website (each Colab output is its own little page,
  and Colab is always online). This keeps notebooks saved to Drive small.
- Everywhere else, the whole program (about 5 MB) goes into the notebook once,
  as its own output just before the first picture, and later pictures reuse it.
  So the course website and a saved notebook work without the internet. (Not
  inside the picture's own output: Quarto moves an output holding plotly's
  program to the top of the page, see _send_program_alone.)
"""
import base64
import hashlib
import io
import json
import re
import sys
import uuid

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

# Set to True once this Python session has put plotly's program into an output.
_plotly_program_sent = False

# What a picture says if plotly's program cannot be loaded.
NOT_LOADED = "This picture could not load plotly. Run the cell again to see it."


class TurnablePicture:
    """The value a plot_tool picture function gives back.

    data holds what the picture shows.
    build_plotly(data) returns a plotly figure (made only when a notebook asks for HTML).
    draw_still(fig, data) draws the same picture on a matplotlib Figure, for the PDF.
    still_size is the still's (width, height) in inches; height is the plotly picture's, in pixels.
    """

    def __init__(self, description, data, build_plotly, draw_still, still_size, height):
        self.description = description
        self.data = data
        self.build_plotly = build_plotly
        self.draw_still = draw_still
        self.still_size = still_size
        self.height = height

    def __repr__(self):
        return self.description

    def _repr_mimebundle_(self, include=None, exclude=None):
        bundle = {"text/plain": self.description}
        if _wanted("image/png", include, exclude):
            bundle["image/png"] = base64.b64encode(self.figure_png()).decode("ascii")
        if _wanted("text/html", include, exclude):
            include_program = None
            if self.plotly_figure() is not None and _send_program_alone():
                include_program = False      # the program went out just before, on its own
            html = self.html(include_program=include_program)
            if html is not None:
                bundle["text/html"] = html
        return bundle

    def plotly_figure(self):
        """The plotly figure itself, or None if plotly is not installed."""
        try:
            import plotly  # noqa: F401  (only checks that plotly is there)
        except ImportError:
            return None
        return self.build_plotly(self.data)

    def html(self, include_program=None):
        """A <div> and the <script>s that draw the plotly picture into it.

        include_program: True puts plotly's program into this output, False loads it
        from plotly's website. None (the default) decides as the module docstring says.
        """
        global _plotly_program_sent
        figure = self.plotly_figure()
        if figure is None:
            return None
        import plotly.io
        import plotly.offline

        if include_program is None:
            include_program = not _in_colab() and not _plotly_program_sent
        element_id = "plot-tool-" + uuid.uuid4().hex[:12]
        figure_json = _safe_for_script(plotly.io.to_json(figure, validate=False))
        cdn = "https://cdn.plot.ly/plotly-" + plotly.offline.get_plotlyjs_version() + ".min.js"
        config = {"displaylogo": False, "responsive": True, "scrollZoom": False}

        parts = []
        parts.append(
            '<div id="' + element_id + '" class="plot-tool-figure" role="img" aria-label="'
            + _escape_attribute(self.description) + '" style="width: 100%; height: '
            + str(self.height) + 'px;"></div>'
        )
        if include_program:
            parts.append("<script>\n" + _plotly_program() + "\n</script>")
            _plotly_program_sent = True
        # Draw at once if plotly is already on the page; otherwise fetch it first.
        parts.append(
            "<script>\n(function () {\n"
            "  var element = document.getElementById(" + json.dumps(element_id) + ");\n"
            "  var figure = " + figure_json + ";\n"
            "  var config = " + json.dumps(config) + ";\n"
            "  function draw() { window.Plotly.newPlot(element, figure.data, figure.layout, config); }\n"
            "  if (window.Plotly) { draw(); return; }\n"
            "  var script = document.createElement(\"script\");\n"
            "  script.src = " + json.dumps(cdn) + ";\n"
            "  script.integrity = " + json.dumps(_plotly_program_hash()) + ";\n"
            "  script.crossOrigin = \"anonymous\";\n"
            "  script.onload = draw;\n"
            "  script.onerror = function () { element.textContent = " + json.dumps(NOT_LOADED) + "; };\n"
            "  document.head.appendChild(script);\n"
            "})();\n</script>"
        )
        return "\n".join(parts)

    def figure_png(self):
        """The still picture, as the bytes of a PNG file."""
        fig = Figure(figsize=self.still_size, dpi=80)
        FigureCanvasAgg(fig)
        self.draw_still(fig, self.data)
        buffer = io.BytesIO()
        fig.savefig(buffer, format="png")
        return buffer.getvalue()


def _wanted(mime, include, exclude):
    if include is not None and mime not in include:
        return False
    if exclude is not None and mime in exclude:
        return False
    return True


def _send_program_alone():
    """Show plotly's program as its own output, just before the first picture.

    Quarto (the course website) moves any output that holds plotly's program to
    the top of the page, as a library. If the picture were in that same output, it
    would move too, above the title (seen 2026-11-24). Alone, only the program moves.
    Gives back True if it sent the program now.
    """
    global _plotly_program_sent
    if _in_colab() or _plotly_program_sent:
        return False
    try:
        from IPython import get_ipython
        from IPython.display import display
    except ImportError:
        return False
    if get_ipython() is None:            # not in a notebook: nothing to show it in
        return False
    display({"text/html": "<script>\n" + _plotly_program() + "\n</script>"}, raw=True)
    _plotly_program_sent = True
    return True


def _in_colab():
    return "google.colab" in sys.modules


def _plotly_program():
    """plotly's JavaScript program, ready to sit inside a <script> tag.

    It is wrapped in a function whose define, module and exports are empty, so the
    program always becomes window.Plotly, even on a page that loads require.js.
    """
    import plotly.offline

    program = plotly.offline.get_plotlyjs()
    # A literal "</script" would end the <script> tag early; "<\/" means the same to JavaScript.
    program = re.sub(r"</(script)", r"<\\/\1", program, flags=re.IGNORECASE)
    return "(function (define, module, exports) {\n" + program + "\n}).call(window);"


_program_hash = None


def _plotly_program_hash():
    """The fingerprint of plotly's program, so the browser refuses a changed copy from the CDN.

    The CDN file for a version is the same file the plotly package carries (checked
    2026-11-22 for plotly.js 2.35.2 and 4.1.1), so its fingerprint can be worked out here.
    """
    global _program_hash
    if _program_hash is None:
        import plotly.offline

        digest = hashlib.sha256(plotly.offline.get_plotlyjs().encode("utf-8")).digest()
        _program_hash = "sha256-" + base64.b64encode(digest).decode("ascii")
    return _program_hash


def _safe_for_script(json_text):
    """JSON that is safe to put inside a <script> tag (<, > and & only occur inside strings)."""
    return json_text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def _escape_attribute(text):
    return text.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
