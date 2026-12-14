# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Find written-out sideways vectors in a notebook's math; the guard that keeps vectors columns.

    python tools/columnize.py notebooks/00_vectors_and_inner_product.ipynb            # --report
    python tools/columnize.py --display notebooks/00_vectors_and_inner_product.ipynb
    python tools/columnize.py --check notebooks/*.ipynb                               # make check-columns

Since 2026-12-08 a vector is a column (docs/conventions.md, "Vectors are columns"),
and the lessons used to write many vectors sideways, $[3, 4]$. The conversion is done
(scratch (194), 2026-12-09); with --check this tool is the guard that keeps it so.
It reads only markdown cells: the math in them ($...$ and $$...$$), and the plain text
for a list of slot names in square brackets, [goldfish, snails, plants] (kind prose; slot
names stand the same way as the numbers they name, docs/conventions.md). A
written-out vector is a list in square brackets of two or more entries, where an
entry is a number, a letter or a little arithmetic on them: 3, -2, 0.5, \\frac{1}{2},
\\sqrt{2}, 0 + 3, x, -y, c + d, 2k, \\dots, and numbers with units, 400 \\text{ m}.

--report (the default) lists each one with its cell id, its kind and a little
of the text around it. The kinds are:
    display   in display math, $$...$$
    inline    in inline math, $...$
    heading   in a heading line (# ...)
    table     in a markdown table row (| ... |)
    grid      in display math inside a matrix or an array, where it may be a row
    prose     a list of slot names in square brackets in plain text, [goldfish, snails, plants]
--check does the same and exits 1 when there is any (`make check-columns`).
A cell can switch it off for itself with a first line,
<!-- check-columns: rows on purpose -->, for rows written sideways on purpose.

--display rewrites only the display ones, in place, into tall columns,
\\begin{bmatrix} 3 \\\\ 4 \\end{bmatrix}, and turns \\langle ... \\rangle and
\\lVert ... \\rVert around a tall column into \\left\\langle ... \\right\\rangle and
\\left\\lVert ... \\right\\rVert, so the brackets grow. Inline, heading and table
vectors are never rewritten: a person decides (give the vector a name, move it to a
display line, keep a short one, or use a small column in a table). A "grid" vector,
inside \\begin{bmatrix} ... \\end{bmatrix} or an array, may be a row of a matrix or a
table and the tool cannot tell, so it is reported, never rewritten.

It never touches, and never reports:
- code cells, code spans (`...`) and fenced code;
- a hover hint's title="..." text, link text and link targets, HTML comments;
- \\texttt{...}, \\mathtt{...} and \\verb|...| inside math (the words of \\text{...}
  count as a unit or a name, not as code, so [400 \\text{ m}, 60 \\text{ s}] is a vector);
- intervals: a list of two right after \\in, or after a word that makes an interval:
  "interval", "range", "in", "inside", "within", "over", "leaves", "stays", "spread".
  So t \\in [0, 1], "over $[-1, 1]$", "never leaves $[-1, 1]$". "From" and "between"
  do not make an interval: "from $[0, 2]$ to $[5, 3]$" and "the angle between
  $[3, 0]$ and $[0, 4]$" hold vectors;
- an index right after a letter, a brace or a subscript sign, v[1, 2], x_[1, 2];
- Check yourself ids, $[m, p, n]$: three whole numbers whose first is this notebook's
  module number, in inline, heading or table math (check-your-turn requires them
  sideways). In a student notebook, only in a cell that mentions "Check yourself". In a
  teacher guide anywhere, and the part number p must be 9 or less: the guides' tables
  of ids (silent exercises, answers) and prose ("accept either in $[3, 3, 1]$") do not
  say "Check yourself". Nothing else is exempt: $[0, 0, 4]$ as a vector in a student
  cell without "Check yourself", or in another module's notebook, is found; in a
  module's own teacher guide such a vector is hidden, so write vectors as columns;
- a list of bold vectors, [\\mathbf{r}, \\mathbf{s}, \\mathbf{t}] (a list of vectors given
  to code, not a vector);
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

# A cell whose first line is this keeps its sideways vectors (rows on purpose): --check
# and --report skip it, --display leaves it alone.
ROWS_ON_PURPOSE = "<!-- check-columns: rows on purpose -->"

# What an entry may be made of: letters, digits, arithmetic, \dots, a unit in \text{}.
# Anything else in it ("=", "|", "<", "&", an \in, a nested environment) makes the
# bracket something else than a vector.
ENTRY_CHARS = re.compile(r"[\w\s.+\-*/^(){}\\']*")
NOT_IN_ENTRY = re.compile(r"\\(?:begin|end|in|langle|rangle|left|right|lVert|rVert)\b|\\\\")
HAS_CONTENT = re.compile(r"[A-Za-z0-9]")

CLOSER = {"(": ")", "{": "}", "[": "]"}


def parse_list(math, i):
    """If math[i] is '[' opening a list of two or more entries, return (end, entries):
    end is just past the closing ']' and each entry is (start, end). Otherwise None."""
    stack = []
    entries = []
    entry_start = i + 1
    j = i + 1
    while j < len(math):
        c = math[j]
        escaped = math[j - 1] == "\\"
        if c in CLOSER and not escaped:
            stack.append(CLOSER[c])
        elif c in ")}]" and not escaped:
            if stack:
                if stack.pop() != c:
                    return None
            elif c == "]":
                entries.append((entry_start, j))
                return (j + 1, entries) if len(entries) >= 2 else None
            else:
                return None
        elif c == "," and not stack:
            entries.append((entry_start, j))
            entry_start = j + 1
        j += 1
    return None


def entry_ok(text):
    """One entry of a vector: some content, and only math that belongs in an entry."""
    return (HAS_CONTENT.search(text) is not None
            and ENTRY_CHARS.fullmatch(text) is not None
            and NOT_IN_ENTRY.search(text) is None)


def split_entries(vector_text):
    """'[3, -4]' -> ['3', '-4'] (commas inside braces or parentheses stay in their entry)."""
    end, entries = parse_list(vector_text, 0)
    return [vector_text[a:b].strip() for a, b in entries]


# Right before a list of two, these make it an interval, not a vector: \in in the math
# (t \in [0, 1]), or one of these words in the text: "the interval", "in", "over",
# "never leaves", ... ("from" and "between" are not here: they take vectors).
INTERVAL_BEFORE = re.compile(
    r"(?:\\in|\\subseteq|\\subset|\binterval|\brange|\bin|\binside|\bwithin|\bover|"
    r"\bleaves?|\bstays?|\bspread)\s*\$*\s*$",
    re.IGNORECASE)

# A list right after one of these is an index, v[1, 2], or in a subscript, x_{[1, 2]}
INDEXED = re.compile(r"[A-Za-z}_^]$|[_^]\{$")

# A Check yourself id [m, p, n] is three whole numbers; m is the notebook's module
CHECK_ID = re.compile(r"\[\s*(\d+)\s*,\s*(\d+)\s*,\s*\d+\s*\]")
CHECK_WORDS = re.compile(r"check\s+yourself", re.IGNORECASE)

# Environments whose rows are written one at a time: a sideways list in one may be a row
GRID = re.compile(r"\\begin\{(\w*matrix|array|tabular)\}.*?\\end\{\1\}", re.DOTALL)

# Parts of a markdown cell that are not lesson math: code, hover-hint titles, links, comments
NOT_MATH = [
    re.compile(r"```.*?```", re.DOTALL),                 # fenced code
    re.compile(r"`[^`\n]*`"),                            # code spans
    re.compile(r"<!--.*?-->", re.DOTALL),                # HTML comments
    re.compile(r'title="[^"]*"'),                        # hover hints' notes
    re.compile(r"\[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\]\([^)\n]*\)"),  # links: [text](target), text may hold [3, 4]
]

# Text commands inside math: \texttt and \mathtt hold code, \text and \textrm words or units
TEXT_COMMANDS = re.compile(r"\\(text|texttt|mathtt|textrm|mathrm)\s*\{")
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
    """Blank out \\texttt{...}, \\mathtt{...} and \\verb|...| (code), and fill \\text{...}
    and \\textrm{...} (a unit or a name, 400 \\text{ m}) with T: its words stay content
    of an entry, and a bracket inside it is not a vector. Keeps every offset."""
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
        if m.group(1) in ("texttt", "mathtt"):
            math = blank_out(math, m.start(), i)
        else:
            math = math[:m.start()] + "T" * (i - m.start()) + math[i:]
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


def is_check_id(vector_text, module, anywhere):
    """A Check yourself id: [m, p, n], m this notebook's module and p a part number (9 or
    less); anywhere is True where ids may stand without the words "Check yourself"."""
    m = CHECK_ID.fullmatch(vector_text)
    return bool(m and anywhere and module is not None and int(m.group(1)) == module
                and int(m.group(2)) <= 9)


def is_rows_on_purpose(source):
    return source.lstrip().startswith(ROWS_ON_PURPOSE)


# A list of slot names in square brackets in plain prose, [goldfish, snails, plants]:
# two or more entries, each made of words (letters, digits, spaces, hyphens, apostrophes,
# periods, degree signs), at least two of them with a letter in them.
PROSE_LIST = re.compile(r"\[([^\[\]\n,]+(?:,[^\[\]\n,]+)+)\]")
PROSE_ENTRY = re.compile(r"[\w\s'.\-\u00b0]+")


def find_prose_lists(source):
    """Every slot-name list in square brackets in plain prose, outside math, code,
    hover-hint titles, links and comments: (start, end, 'prose'). Slot names stand
    the same way as the numbers they name (docs/conventions.md), so such a list is
    stacked in display math, or said in words."""
    if ON_PURPOSE in source or is_rows_on_purpose(source):
        return []
    masked = mask_not_math(source)
    for start, end, kind in math_spans(masked):
        pad = 2 if kind == "display" else 1
        masked = blank_out(masked, start - pad, end + pad)
    found = []
    for m in PROSE_LIST.finditer(masked):
        entries = [e.strip() for e in m.group(1).split(",")]
        if not all(PROSE_ENTRY.fullmatch(e) or e == "..." for e in entries):
            continue
        if sum(1 for e in entries if re.search(r"[^\W\d_]", e)) >= 2:
            found.append((m.start(), m.end(), "prose"))
    return found


def find_vectors(source, module=None, guide=False):
    """Every written-out sideways vector in a markdown cell: (start, end, kind).
    module is the notebook's module number (None: no Check yourself id is exempt);
    guide is True in a teacher guide, where an id needs no "Check yourself" near it."""
    if ON_PURPOSE in source or is_rows_on_purpose(source):
        return []
    masked = mask_not_math(source)
    ids_here = guide or CHECK_WORDS.search(masked) is not None
    found = []
    for start, end, kind in math_spans(masked):
        math = mask_text_commands(masked[start:end])
        grids = [(g.start(), g.end()) for g in GRID.finditer(math)] if kind == "display" else []
        for i, c in enumerate(math):
            if c != "[" or (i > 0 and INDEXED.search(math[:i])):
                continue
            parsed = parse_list(math, i)
            if not parsed:
                continue
            stop, entries = parsed
            if not all(entry_ok(math[a:b]) for a, b in entries):
                continue
            if all(math[a:b].strip().startswith("\\mathbf") for a, b in entries):
                continue
            text = source[start + i:start + stop]
            before = masked[:start] + math[:i]
            if len(entries) == 2 and INTERVAL_BEFORE.search(before[-40:]):
                continue
            if kind != "display" and is_check_id(text, module, ids_here):
                continue
            where = line_kind(source, start + i, kind)
            if any(a <= i < b for a, b in grids):
                where = "grid"
            found.append((start + i, start + stop, where))
    return sorted(found + find_prose_lists(source))


def column(vector_text):
    """'[3, -4]' -> '\\begin{bmatrix} 3 \\\\ -4 \\end{bmatrix}'."""
    return r"\begin{bmatrix} " + r" \\ ".join(split_entries(vector_text)) + r" \end{bmatrix}"


# A pair of brackets that must grow around a tall column: \langle ... \rangle, \lVert ... \rVert
BRACKET_PAIRS = [
    (re.compile(r"(?<!\\left)\\langle"), re.compile(r"(?<!\\right)\\rangle"), r"\left\langle", r"\right\rangle"),
    (re.compile(r"(?<!\\left)\\lVert"), re.compile(r"(?<!\\right)\\rVert"), r"\left\lVert", r"\right\rVert"),
]


def grow_brackets(math):
    """\\langle ... \\rangle and \\lVert ... \\rVert around a tall column become
    \\left\\langle ... \\right\\rangle and \\left\\lVert ... \\right\\rVert."""
    for opener, closer, new_open, new_close in BRACKET_PAIRS:
        out = ""
        i = 0
        while True:
            opening = opener.search(math, i)
            closing = closer.search(math, opening.end()) if opening else None
            if not closing:
                out += math[i:]
                break
            inside = math[opening.end():closing.start()]
            if r"\begin{bmatrix}" in inside:
                out += math[i:opening.start()] + new_open + inside + new_close
            else:
                out += math[i:closing.end()]
            i = closing.end()
        math = out
    return math


def rewrite_display(source, module=None, guide=False):
    """The cell's source with display-math vectors made tall; and how many changed.
    A vector inside a matrix or an array (kind 'grid') may be a row: not rewritten."""
    changes = [(start, end) for start, end, kind in find_vectors(source, module, guide) if kind == "display"]
    if not changes:
        return source, 0
    # replace from the back, so earlier offsets stay right
    for start, end in reversed(changes):
        source = source[:start] + column(source[start:end]) + source[end:]
    # then let the angle brackets and bars grow, in display math only
    masked = mask_not_math(source)
    for start, end, kind in reversed(math_spans(masked)):
        if kind == "display":
            source = source[:start] + grow_brackets(source[start:end]) + source[end:]
    return source, len(changes)


# A display line is for math: the words of a sentence belong in the text around it
# (scratch (208)). A \text{...} of this many words, outside a matrix and outside an
# underbrace label, is only warned about, never a failure.
LONG_TEXT_WORDS = 4
BRACKETED = re.compile(r"\\begin\{(\w*matrix|array)\}.*?\\end\{\1\}", re.DOTALL)
LABEL = re.compile(r"_\{\\text\{[^{}]*\}\}")


def long_text_in_displays(source):
    """The \\text{...} clauses of four or more words inside display math, outside
    matrices and underbrace labels: a sentence running through a display."""
    if ON_PURPOSE in source or is_rows_on_purpose(source):
        return []
    found = []
    masked = mask_not_math(source)
    for m in DISPLAY_MATH.finditer(masked):
        body = LABEL.sub("", BRACKETED.sub("M", m.group(1)))
        for clause in re.findall(r"\\text\{([^{}]*)\}", body):
            if len(clause.split()) >= LONG_TEXT_WORDS:
                found.append(clause.strip())
    return found


def context(source, start, end, width=30):
    """A little of the text around a vector, on one line."""
    left = source[max(0, start - width):start]
    right = source[end:end + width]
    return (left + "«" + source[start:end] + "»" + right).replace("\n", " ")


KINDS = ("display", "inline", "heading", "table", "grid", "prose")


def report(path):
    nb = nbutil.load(path)
    module = nbutil.module_number(path)
    guide = nbutil.is_teacher(path)
    counts = {kind: 0 for kind in KINDS}
    for index, cell in enumerate(nb["cells"]):
        if cell["cell_type"] != "markdown":
            continue
        source = nbutil.text(cell)
        for clause in long_text_in_displays(source):
            print(f"columnize: warning: {Path(path).name} {cell.get('id', index)}: a display holds the words "
                  f"\"{clause}\"; say them in the text around it", file=sys.stderr)
        for start, end, kind in find_vectors(source, module, guide):
            counts[kind] += 1
            print(f"{Path(path).name}\t{cell.get('id', index)}\t{kind}\t{source[start:end]}\t{context(source, start, end)}")
    total = sum(counts.values())
    parts = ", ".join(f"{n} {kind}" for kind, n in counts.items())
    print(f"columnize: {Path(path).name}: {total} sideways vectors ({parts})", file=sys.stderr)
    return total


def display(path):
    nb = nbutil.load(path)
    module = nbutil.module_number(path)
    guide = nbutil.is_teacher(path)
    changed = 0
    for cell in nb["cells"]:
        if cell["cell_type"] != "markdown":
            continue
        new, n = rewrite_display(nbutil.text(cell), module, guide)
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
    group.add_argument("--check", action="store_true", help="list them, and exit 1 if there are any")
    group.add_argument("--display", action="store_true", help="rewrite display-math vectors as tall columns")
    args = parser.parse_args(argv)
    total = 0
    for path in args.notebooks:
        if args.display:
            display(path)
        else:
            total += report(path)
    if args.check:
        if total:
            print(f"check-columns: {total} sideways vectors left; make each a column"
                  f" (docs/conventions.md, \"Vectors are columns\"), or start the cell with {ROWS_ON_PURPOSE}",
                  file=sys.stderr)
            sys.exit(1)
        print("check-columns: no sideways vectors.", file=sys.stderr)


if __name__ == "__main__":
    main()
