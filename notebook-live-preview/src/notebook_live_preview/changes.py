# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""What changed in the sources, and what to do about it.

A *snapshot* says, for each kind of watched file, which files exist and a
hash of their content, and the title of each notebook:

    {"notebooks": {"notebooks/00_intro.ipynb": "3f2a..."}, "copy": {...}, "rerun_all": {...},
     "titles": {"notebooks/00_intro.ipynb": "# Module 0: Vectors"}}

The paths are relative to the project root, written with "/". Comparing two
snapshots gives a plan: a list of actions (copy a file, execute a notebook,
remove a staged file, refresh a staged page). Content hashes, not
modification times, decide, so a tool that rewrites a file without changing
it causes no work.

The titles are the *listing*: which notebooks there are, in path order, and
what they are called. A page that lists the notebooks (a table of contents)
and the previous / next links of each notebook go stale when the listing
changes, even though their own sources did not; `plan` can refresh such
pages and re-execute such neighbours.

Everything here except `Scanner` is pure and has unit tests.
"""
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

KINDS = ("notebooks", "copy", "rerun_all")    # kinds of watched files
SNAPSHOT_KEYS = KINDS + ("titles",)


@dataclass(frozen=True)
class Action:
    do: str    # "copy", "execute", "remove" or "refresh"
    path: str  # relative to the root (and to the stage)
    why: str   # for the log: "new", "changed", "removed", or the file that forced it


def matches(rel, patterns):
    """Does the relative path match any of the globs? ("**" spans folders.)"""
    pure = PurePosixPath(rel)
    for pattern in patterns:
        if pure.full_match(pattern):
            return True
    return False


def empty_snapshot():
    return {key: {} for key in SNAPSHOT_KEYS}


def notebook_title(data):
    """The first non-blank line of a notebook's first markdown cell with text.

    `data` is the notebook file's bytes. "" if there is none or the file is
    not a notebook. Used only to notice a changed title, so it is not cleaned up.
    """
    try:
        nb = json.loads(data)
    except ValueError:
        return ""
    cells = nb.get("cells") if isinstance(nb, dict) else None
    if not isinstance(cells, list):
        return ""
    for cell in cells:
        if not isinstance(cell, dict) or cell.get("cell_type") != "markdown":
            continue
        source = cell.get("source", "")
        if isinstance(source, list):
            source = "".join(str(part) for part in source)
        for line in str(source).splitlines():
            if line.strip():
                return line.strip()
    return ""


def few(paths):
    """'a' or 'a and 2 more', for the log."""
    return paths[0] if len(paths) == 1 else f"{paths[0]} and {len(paths) - 1} more"


def listing_changes(old, new):
    """What changed between two {notebook: title} tables, for the log; "" if nothing."""
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    retitled = sorted(rel for rel in set(old) & set(new) if old[rel] != new[rel])
    parts = []
    for word, paths in (("new", added), ("removed", removed), ("new title in", retitled)):
        if paths:
            parts.append(f"{word} {few(paths)}")
    return ", ".join(parts)


def listing_mark(titles):
    """A line that names the listing, put at the end of a refreshed page.

    An HTML comment: invisible in Markdown and Quarto pages. It changes
    whenever the listing does, so the staged page's content changes too.
    """
    digest = hashlib.sha256(json.dumps(titles, sort_keys=True).encode()).hexdigest()[:16]
    return f"<!-- notebook-live-preview: listing {digest} -->"


def neighbours(titles):
    """{notebook: ((previous, its title), (next, its title))} in path order; None at the ends."""
    order = sorted(titles)
    table = {}
    for i, rel in enumerate(order):
        before = order[i - 1] if i > 0 else None
        after = order[i + 1] if i + 1 < len(order) else None
        table[rel] = ((before, titles.get(before)), (after, titles.get(after)))
    return table


def stale_neighbours(old, new):
    """{notebook: the neighbour that changed} for each notebook in both tables
    whose previous or next notebook, or that one's title, is not what it was."""
    was, now = neighbours(old), neighbours(new)
    stale = {}
    for rel in sorted(now):
        if rel not in was or was[rel] == now[rel]:
            continue
        for side in (0, 1):
            if was[rel][side] != now[rel][side]:
                stale[rel] = now[rel][side][0] or was[rel][side][0]
                break
    return stale


def plan(old, new, listing=(), restage_neighbours=False):
    """The actions that turn a stage built from `old` into one built from `new`.

    Copies and removals come first (they are quick), then the notebooks to
    execute, each once, in path order, then the pages to refresh.

    When the listing (`titles`: which notebooks, and their titles) changed,
    the staged copies of the copied files that match the globs in `listing`
    are refreshed (staged again with `listing_mark` at the end, so the
    preview renders them again), and with
    `restage_neighbours` each notebook whose previous or next notebook
    changed is executed again (its previous / next links name them).
    """
    quick = []
    execute = {}
    for rel in sorted(new["copy"]):
        if rel not in old["copy"]:
            quick.append(Action("copy", rel, "new"))
        elif old["copy"][rel] != new["copy"][rel]:
            quick.append(Action("copy", rel, "changed"))
    for rel in sorted(old["copy"]):
        if rel not in new["copy"] and rel not in new["notebooks"]:
            quick.append(Action("remove", rel, "removed"))
    for rel in sorted(old["notebooks"]):
        if rel not in new["notebooks"] and rel not in new["copy"]:
            quick.append(Action("remove", rel, "removed"))
    for rel in sorted(new["notebooks"]):
        if rel not in old["notebooks"]:
            execute[rel] = "new"
        elif old["notebooks"][rel] != new["notebooks"][rel]:
            execute[rel] = "changed"
    forced = changed_files(old["rerun_all"], new["rerun_all"])
    if forced:
        reason = forced[0] if len(forced) == 1 else f"{forced[0]} and {len(forced) - 1} more"
        for rel in new["notebooks"]:
            execute.setdefault(rel, f"{reason} changed")
    listed = listing_changes(old["titles"], new["titles"])
    if listed and restage_neighbours:
        for rel, near in stale_neighbours(old["titles"], new["titles"]).items():
            if rel in new["notebooks"]:
                execute.setdefault(rel, f"next to {near}")
    actions = quick
    for rel in sorted(execute):
        actions.append(Action("execute", rel, execute[rel]))
    if listed:
        for rel in sorted(new["copy"]):
            if matches(rel, listing):
                actions.append(Action("refresh", rel, listed))
    return actions


def changed_files(old, new):
    """Paths added, removed or changed between two {path: hash} tables, sorted."""
    paths = set(old) | set(new)
    return sorted(p for p in paths if old.get(p) != new.get(p))


def staged_path(stage, rel):
    """Where a source file goes in the stage. Refuses paths that leave the stage."""
    stage = Path(stage)
    target = (stage / rel).resolve()
    if target == stage.resolve() or stage.resolve() not in target.parents:
        raise ValueError(f"{rel!r} would land outside the stage")
    return target


class Scanner:
    """Finds the watched files and hashes them.

    A file whose size and modification time did not change since the last
    scan keeps its hash, so a scan every second reads almost nothing.
    """

    def __init__(self, config):
        self.config = config
        self.known = {}   # path -> ((mtime_ns, size), hash)
        self.titles = {}  # hash of a notebook -> its title
        self.outside = [config.stage.resolve(), config.work.resolve()]

    def ours(self, path):
        """True for files inside the stage or our work folder: never sources."""
        resolved = path.resolve()
        for folder in self.outside:
            if resolved == folder or folder in resolved.parents:
                return True
        return False

    def find(self, patterns):
        found = set()
        root = self.config.root
        for pattern in patterns:
            for path in root.glob(pattern):
                if not path.is_file() or self.ours(path):
                    continue
                rel = path.relative_to(root).as_posix()
                if not matches(rel, self.config.skip):
                    found.add(rel)
        return found

    def digest(self, rel):
        path = self.config.root / rel
        try:
            info = path.stat()
            stamp = (info.st_mtime_ns, info.st_size)
            if rel in self.known and self.known[rel][0] == stamp:
                return self.known[rel][1]
            value = hashlib.sha256(path.read_bytes()).hexdigest()
        except FileNotFoundError:
            return None   # removed between glob and read; the next scan sees it
        self.known[rel] = (stamp, value)
        return value

    def title(self, rel, digest):
        """The notebook's title, read only when its content (hash) is new."""
        if digest in self.titles:
            return self.titles[digest]
        try:
            data = (self.config.root / rel).read_bytes()
        except FileNotFoundError:
            return ""
        value = notebook_title(data)
        if hashlib.sha256(data).hexdigest() == digest:   # not changed since it was hashed
            self.titles[digest] = value
        return value

    def scan(self):
        notebooks = self.find(self.config.notebooks)
        copies = self.find(self.config.copy) - notebooks
        extra = self.find(self.config.rerun_all)
        snapshot = empty_snapshot()
        for kind, paths in (("notebooks", notebooks), ("copy", copies), ("rerun_all", extra)):
            for rel in sorted(paths):
                value = self.digest(rel)
                if value is not None:
                    snapshot[kind][rel] = value
        for rel, value in snapshot["notebooks"].items():
            snapshot["titles"][rel] = self.title(rel, value)
        return snapshot
