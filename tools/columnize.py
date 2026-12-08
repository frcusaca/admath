# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Find written-out sideways vectors in a notebook's math, for the switch to columns.

    python tools/columnize.py notebooks/00_vectors_and_inner_product.ipynb            # --report
    python tools/columnize.py --display notebooks/00_vectors_and_inner_product.ipynb

Since 2026-12-08 a vector is a column (docs/conventions.md, "Vectors are columns"),
and the lessons still write many vectors sideways, $[3, 4]$. This tool helps the
conversion packages (scratch (194)). It reads only markdown cells, and only the
math in them ($...$ and $$...$$). A written-out vector is a list in square
brackets of two or more numbers, or a little arithmetic on numbers: 3, -2, 0.5,
\\frac{1}{2}, \\sqrt{2}, 0 + 3, (3)(4). A list with a letter in it, [x, y], is not one.

--report (the default) lists each one with its cell id, its kind and a little
of the text around it. The kinds are:
    display   in display math, $$...$$
    inline    in inline math, $...$
    heading   in a heading line (# ...)
    table     in a markdown table row (| ... |)
That list is the work list of a conversion package.

--display rewrites only the display ones, in place, into tall columns,
\\begin{bmatrix} 3 \\\\ 4 \\end{bmatrix}, and turns \\langle ... \\rangle around a
tall column into \\left\\langle ... \\right\\rangle, so the brackets grow. Inline,
heading and table vectors are never rewritten: a person decides (give the vector
a name, move it to a display line, keep a short one, or use a small column in a
table).

It never touches, and never reports:
- code cells, code spans (`...`) and fenced code;
- a hover hint's title="..." text, link text and link targets, HTML comments;
- \\text{...}, \\texttt{...}, \\mathtt{...} and \\verb|...| inside math;
- intervals and ranges: a list right after \\in in the math, t \\in [0, 1], or
  right after the word "interval" or "range" in the text; a list with \\dots in
  it, [1, 2, \\dots, 9], has an entry that is not a number. "From" and
  "between" do not make an interval: in the lessons, "from $[0, 2]$ to $[5, 3]$"
  and "the angle between $[3, 0]$ and $[0, 4]$" hold vectors;
- Roblox numbers, Vector3.new(1, 2, 3): round brackets, not square ones;
- the Part 0.4 cell marked <!-- check-latex: product signs shown on purpose -->.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nbutil  # noqa: E402

# The one cell that shows other books' symbols on purpose: left alone.
ON_PURPOSE = "<!-- check-latex: product signs shown on purpose -->"

# One entry: a number or a little arithmetic on numbers, and nothing else:
# 3, -2, 0.5, \frac{1}{2}, \sqrt{2}, 0 + 3, (3)(4), 3^2. A letter (x, \dots) makes
# the list something else, so [x, y] and [1, 2, \dots, 9] are never reported.
ENTRY = r"(?:[-+\d.\s()^{}]|\\[dt]?frac|\\sqrt|\\div)+"
VECTOR = re.compile(r"\[" + ENTRY + r"(?:," + ENTRY + r")+\]")


def is_vector(text):
    """Every entry has a digit in it (so '[ , ]' and '[(), ()]' are not vectors)."""
    for entry in text.strip()[1:-1].split(","):
        if not re.search(r"\d", entry):
            return False
    return True


# Right before a list, these make it an interval or a range, not a vector:
# \in in the math (t \in [0, 1]), or the word "interval" or "range" in the text.
INTERVAL_BEFORE = re.compile(r"(?:\\in|\binterval|\brange)\s*\$*\s*$", re.IGNORECASE)

# Parts of a markdown cell that are not lesson math: code, hover-hint titles, links, comments
NOT_MATH = [
    re.compile(r"```.*?```", re.DOTALL),                 # fenced code
    re.compile(r"`[^`\n]*`"),                            # code spans
    re.compile(r"<!--.*?-->", re.DOTALL),                # HTML comments
    re.compile(r'title="[^"]*"'),                        # hover hints' notes
    re.compile(r"\[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\]\([^)\n]*\)"),  # links: [text](target), text may hold [3, 4]
]

# Text commands inside math whose braces hold words or code, not math
TEXT_COMMANDS = re.compile(r"\\(?:text|texttt|mathtt|textrm|mathrm)\s*\{")
VERB = re.compile(r"\\verb(.).*?\1")

DISPLAY_MATH = re.compile(r"\$\$(.+?)\$\$", re.DOTALL)
INLINE_MATH = re.compile(r"(?<![\\$])\$(?!\$)([^$\n]+?)(?<!\\)\$")


def blank_out(text, start, end):
    """The same text with text[start:end] replaced by spaces (keeps every offset)."""
    return text[:start] + " " * (end - start) + text[end:]


def mask_not_math(text):
    """Blank out code, hover-hint titles, links and comments, keeping offsets."""
    for pattern in NOT_MATH:
        for m in pattern.finditer(text):
            text = blank_out(text, m.start(), m.end())
    return text


def mask_text_commands(math):
    """Blank out \\text{...} and friends (with nested braces) and \\verb|...|."""
    for m in VERB.finditer(math):
        math = blank_out(math, m.start(), m.end())
    m = TEXT_COMMANDS.search(math)
    while m:
        depth = 1
        i = m.end()
        while i < len(math) and depth > 0:
            if math[i] == "{":
                depth += 1
            elif math[i] == "}":
                depth -= 1
            i += 1
        math = blank_out(math, m.start(), i)
        m = TEXT_COMMANDS.search(math, i)
    return math


def math_spans(masked):
    """(start, end, kind) of every math span's inside; kind is 'display' or 'inline'."""
    spans = []
    for m in DISPLAY_MATH.finditer(masked):
        spans.append((m.start(1), m.end(1), "display"))
    without_display = masked
    for start, end, _ in spans:
        without_display = blank_out(without_display, start - 2, end + 2)
    for m in INLINE_MATH.finditer(without_display):
        spans.append((m.start(1), m.end(1), "inline"))
    return sorted(spans)


def line_kind(source, offset, kind):
    """A heading or a table row wins over inline; display stays display."""
    if kind == "display":
        return kind
    line_start = source.rfind("\n", 0, offset) + 1
    line = source[line_start:].lstrip()
    if line.startswith("#"):
        return "heading"
    if line.startswith("|"):
        return "table"
    return kind


def find_vectors(source):
    """Every written-out sideways vector in a markdown cell: (start, end, kind)."""
    if ON_PURPOSE in source:
        return []
    masked = mask_not_math(source)
    found = []
    for start, end, kind in math_spans(masked):
        math = mask_text_commands(masked[start:end])
        for m in VECTOR.finditer(math):
            if not is_vector(m.group(0)):
                continue
            before = masked[:start] + math[:m.start()]
            if INTERVAL_BEFORE.search(before[-40:]):
                continue
            found.append((start + m.start(), start + m.end(), line_kind(source, start + m.start(), kind)))
    return found


def column(vector_text):
    """'[3, -4]' -> '\\begin{bmatrix} 3 \\\\ -4 \\end{bmatrix}'."""
    entries = [e.strip() for e in vector_text.strip()[1:-1].split(",")]
    return r"\begin{bmatrix} " + r" \\ ".join(entries) + r" \end{bmatrix}"


LANGLE = re.compile(r"(?<!\\left)\\langle")
RANGLE = re.compile(r"(?<!\\right)\\rangle")


def grow_brackets(math):
    """\\langle ... \\rangle around a tall column becomes \\left\\langle ... \\right\\rangle."""
    out = ""
    i = 0
    while True:
        opening = LANGLE.search(math, i)
        if not opening:
            return out + math[i:]
        closing = RANGLE.search(math, opening.end())
        if not closing:
            return out + math[i:]
        inside = math[opening.end():closing.start()]
        if r"\begin{bmatrix}" in inside:
            out += math[i:opening.start()] + r"\left\langle" + inside + r"\right\rangle"
        else:
            out += math[i:closing.end()]
        i = closing.end()


def rewrite_display(source):
    """The cell's source with display-math vectors made tall; and how many changed."""
    changes = [(start, end) for start, end, kind in find_vectors(source) if kind == "display"]
    if not changes:
        return source, 0
    # replace from the back, so earlier offsets stay right
    for start, end in reversed(changes):
        source = source[:start] + column(source[start:end]) + source[end:]
    # then let the angle brackets grow, in display math only
    masked = mask_not_math(source)
    for start, end, kind in reversed(math_spans(masked)):
        if kind == "display":
            source = source[:start] + grow_brackets(source[start:end]) + source[end:]
    return source, len(changes)


def context(source, start, end, width=30):
    """A little of the text around a vector, on one line."""
    left = source[max(0, start - width):start]
    right = source[end:end + width]
    return (left + "«" + source[start:end] + "»" + right).replace("\n", " ")


def report(path):
    nb = nbutil.load(path)
    counts = {"display": 0, "inline": 0, "heading": 0, "table": 0}
    for index, cell in enumerate(nb["cells"]):
        if cell["cell_type"] != "markdown":
            continue
        source = nbutil.text(cell)
        for start, end, kind in find_vectors(source):
            counts[kind] += 1
            print(f"{Path(path).name}\t{cell.get('id', index)}\t{kind}\t{source[start:end]}\t{context(source, start, end)}")
    total = sum(counts.values())
    parts = ", ".join(f"{n} {kind}" for kind, n in counts.items())
    print(f"columnize: {Path(path).name}: {total} sideways vectors ({parts})", file=sys.stderr)
    return total


def display(path):
    nb = nbutil.load(path)
    changed = 0
    for cell in nb["cells"]:
        if cell["cell_type"] != "markdown":
            continue
        new, n = rewrite_display(nbutil.text(cell))
        if n:
            nbutil.set_text(cell, new)
            changed += n
    if changed:
        nbutil.save(path, nb)
    print(f"columnize: {Path(path).name}: {changed} display-math vectors made tall", file=sys.stderr)
    return changed


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find (or, in display math, rewrite) sideways vectors.")
    parser.add_argument("notebooks", nargs="+", help="notebooks to read")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--report", action="store_true", help="list every sideways vector (the default)")
    group.add_argument("--display", action="store_true", help="rewrite display-math vectors as tall columns")
    args = parser.parse_args(argv)
    for path in args.notebooks:
        if args.display:
            display(path)
        else:
            report(path)


if __name__ == "__main__":
    main()
