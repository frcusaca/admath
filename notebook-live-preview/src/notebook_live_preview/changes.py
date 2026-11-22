# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""What changed in the sources, and what to do about it.

A *snapshot* says, for each kind of watched file, which files exist and a
hash of their content:

    {"notebooks": {"notebooks/00_intro.ipynb": "3f2a..."}, "copy": {...}, "rerun_all": {...}}

The paths are relative to the project root, written with "/". Comparing two
snapshots gives a plan: a list of actions (copy a file, execute a notebook,
remove a staged file). Content hashes, not modification times, decide, so a
tool that rewrites a file without changing it causes no work.

Everything here except `Scanner` is pure and has unit tests.
"""
import hashlib
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

KINDS = ("notebooks", "copy", "rerun_all")


@dataclass(frozen=True)
class Action:
    do: str    # "copy", "execute" or "remove"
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
    return {kind: {} for kind in KINDS}


def plan(old, new):
    """The actions that turn a stage built from `old` into one built from `new`.

    Copies and removals come first (they are quick), then the notebooks to
    execute, each once, in path order.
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
    actions = quick
    for rel in sorted(execute):
        actions.append(Action("execute", rel, execute[rel]))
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
        return snapshot
