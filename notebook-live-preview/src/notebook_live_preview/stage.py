# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Carry out a plan in the stage folder.

Every file reaches the stage in one step (`os.replace` from the work folder),
so the preview server never reads a half-written file. Nothing here writes
outside the stage and the work folder (`changes.staged_path` refuses).

The work folder keeps `state.json`: the snapshot the stage was built from,
so a restart only redoes what changed while the tool was not running.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from .changes import SNAPSHOT_KEYS, empty_snapshot, listing_mark, staged_path

EXECUTE_SCRIPT = Path(__file__).with_name("execute.py")
NOTE_ID = "live-preview-note"
TAIL_LINES = 40


def empty_notebook():
    return {"cells": [], "metadata": {}, "nbformat": 4, "nbformat_minor": 5}


def add_note(nb, markdown):
    """Put a markdown note after the first cell (the first cell is usually the title).

    Replaces an earlier note, so a notebook never gets two.
    """
    cells = [c for c in nb.get("cells", []) if c.get("id") != NOTE_ID]
    note = {"cell_type": "markdown", "id": NOTE_ID, "metadata": {}, "source": markdown}
    cells.insert(1 if cells else 0, note)
    nb["cells"] = cells
    return nb


def failure_note(rel, tail):
    lines = "\n".join(tail) if tail else "(the command printed nothing)"
    return (
        f"> **Live preview:** executing `{rel}` failed, so this page may be missing "
        "outputs or show old ones. The end of the log:\n\n"
        f"```\n{lines.replace('```', '` ` `')}\n```\n"
    )


PENDING_NOTE = "> **Live preview:** this notebook is still being executed; its outputs will appear here soon."


def command_for(template, values):
    """Fill {python}, {source}, {out_dir}, {name}, {root} and {stage} into each argument."""
    return [arg.format(**values) for arg in template]


def default_execute(config):
    """The built-in executor (execute.py), with the configured kernel environment."""
    command = ["{python}", str(EXECUTE_SCRIPT)]
    for name in config.kernel_unset:
        command += ["--unset", name]
    for name, value in sorted(config.kernel_set.items()):
        command += ["--set", f"{name}={value}"]
    return command + ["{source}", "{out_dir}"]


def read_notebook(path):
    """The notebook at path, or None if it is missing or not valid JSON."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


class Stage:
    def __init__(self, config, log=print):
        self.config = config
        self.log = log
        self.state_file = config.work / "state.json"
        self.built = empty_snapshot()   # what the stage was built from
        self.recent = None   # a list: every staged path is noted in it (see cli.touch_missed)
        self.warned = False

    # ---- setting up ------------------------------------------------------

    def open(self):
        """Check the folders and load the state; start over if the configuration changed."""
        stage, work = self.config.stage, self.config.work
        if stage.exists() and any(stage.iterdir()) and not work.exists():
            raise SystemExit(
                f"{stage} is not empty and was not made by notebook-live-preview "
                f"(no {work.name}/ next to it). Remove it or pick another stage folder."
            )
        missing = [f"{rel}: {hint}" for rel, hint in self.config.require.items() if not (self.config.root / rel).exists()]
        if missing:
            raise SystemExit("missing required files:\n  " + "\n  ".join(missing))
        work.mkdir(parents=True, exist_ok=True)
        stage.mkdir(parents=True, exist_ok=True)
        state = read_notebook(self.state_file) or {}   # (any JSON file reads the same way)
        if state.get("fingerprint") == self.config.fingerprint() and set(state.get("snapshot", {})) == set(SNAPSHOT_KEYS):
            self.built = state["snapshot"]
        else:
            self.clear()

    def clear(self):
        """Empty the stage, keeping Quarto's cache (.quarto/)."""
        for child in self.config.stage.iterdir():
            if child.name == ".quarto":
                continue
            shutil.rmtree(child) if child.is_dir() and not child.is_symlink() else child.unlink()
        self.built = empty_snapshot()
        self.save()

    def save(self):
        data = {"fingerprint": self.config.fingerprint(), "snapshot": self.built}
        tmp = self.config.work / "state.json.tmp"
        tmp.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        os.replace(tmp, self.state_file)

    # ---- putting files in place -------------------------------------------

    def install(self, rel, prepared):
        """Move a prepared file from the work folder to its place in the stage."""
        target = staged_path(self.config.stage, rel)
        target.parent.mkdir(parents=True, exist_ok=True)
        os.replace(prepared, target)
        if self.recent is not None:
            self.recent.append(target)

    def scratch(self):
        """A fresh, empty folder in the work folder."""
        folder = self.config.work / "tmp"
        if folder.exists():
            shutil.rmtree(folder)
        folder.mkdir()
        return folder

    def write_notebook(self, rel, nb):
        prepared = self.scratch() / Path(rel).name
        prepared.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        self.install(rel, prepared)

    def copy(self, rel, digest):
        prepared = self.scratch() / Path(rel).name
        shutil.copy2(self.config.root / rel, prepared)
        self.install(rel, prepared)
        self.built["copy"][rel] = digest
        self.log(f"copied   {rel}")

    def remove(self, rel):
        target = staged_path(self.config.stage, rel)
        if target.exists():
            target.unlink()
        self.built["copy"].pop(rel, None)
        self.built["notebooks"].pop(rel, None)
        self.log(f"removed  {rel}")

    def refresh(self, rel, why, mark):
        """Stage a page again, with `mark` (changes.listing_mark) as its last line.

        For a page whose own source did not change but whose content is made
        from the stage, such as a table of the notebooks. A touch is not
        enough: `quarto preview` renders a page again only if its content
        differs from what it rendered last (design.md, experiment F).
        """
        source = self.config.root / rel
        try:
            data = source.read_bytes()
        except FileNotFoundError:
            return                      # removed meanwhile; the next scan removes it
        if data and not data.endswith(b"\n"):
            data += b"\n"
        prepared = self.scratch() / Path(rel).name
        prepared.write_bytes(data + mark.encode() + b"\n")
        shutil.copymode(source, prepared)
        self.install(rel, prepared)
        self.log(f"refreshed {rel}  ({why})")

    def placeholder(self, rel):
        """Stage the unexecuted source with a note, if nothing is staged for it yet.

        This lets the preview start at once; the executed copy replaces it.
        """
        if staged_path(self.config.stage, rel).exists():
            return
        nb = read_notebook(self.config.root / rel) or empty_notebook()
        self.write_notebook(rel, add_note(nb, PENDING_NOTE))

    def execute(self, rel, digest):
        """Run the execute command; stage its result, or the failure with a note."""
        source = self.config.root / rel
        out_dir = self.scratch()
        template = self.config.execute or default_execute(self.config)
        values = {
            "python": sys.executable, "source": str(source), "out_dir": str(out_dir),
            "name": source.name, "root": str(self.config.root), "stage": str(self.config.stage),
        }
        command = command_for(template, values)
        start = time.time()
        code, tail = run_and_tail(command, self.config.root)
        result = out_dir / source.name
        seconds = time.time() - start
        if code == 0 and read_notebook(result) is not None:
            self.install(rel, result)
            self.log(f"executed {rel}  ({seconds:.1f} s)")
        else:
            if code == 0:
                tail = tail + [f"(the command wrote no valid {source.name} into {{out_dir}})"]
            nb = read_notebook(result) or read_notebook(source) or empty_notebook()
            self.write_notebook(rel, add_note(nb, failure_note(rel, tail)))
            self.log(f"FAILED   {rel}  (exit code {code}, {seconds:.1f} s); staged with a note")
        self.built["notebooks"][rel] = digest

    # ---- a whole plan ------------------------------------------------------

    def apply(self, actions, snapshot, finished=True):
        """Carry out the actions; record the snapshot they came from.

        The `rerun_all` files and the titles are recorded only when `finished`:
        a plan that stops halfway (Ctrl-C) re-executes every notebook, or
        refreshes the listing pages and the neighbours, on the next start.
        """
        for action in actions:
            if action.do == "copy":
                self.copy(action.path, snapshot["copy"][action.path])
            elif action.do == "remove":
                self.remove(action.path)
            elif action.do == "execute":
                self.log(f"execute  {action.path}  ({action.why})")
                self.execute(action.path, snapshot["notebooks"][action.path])
            elif action.do == "refresh":
                self.refresh(action.path, action.why, listing_mark(snapshot["titles"]))
            self.save()
        if finished:
            self.built["rerun_all"] = dict(snapshot["rerun_all"])
            self.built["titles"] = dict(snapshot["titles"])
            self.save()


def run_and_tail(command, cwd):
    """Run a command, pass its output through, and return (exit code, last lines)."""
    tail = []
    try:
        process = subprocess.Popen(
            command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace",
        )
    except OSError as err:
        return 127, [f"could not start {command[0]}: {err}"]
    for line in process.stdout:
        print(line, end="", flush=True)
        tail.append(line.rstrip("\n"))
        if len(tail) > TAIL_LINES:
            tail.pop(0)
    return process.wait(), tail
