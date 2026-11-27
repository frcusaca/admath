# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Staging: copying, executing with a stand-in executor, notes, state (R-STAGE-*, R-EXEC-*)."""
import json
import os
import sys

import pytest

from conftest import notebook, write_notebook
from notebook_live_preview.changes import Scanner, listing_mark, plan
from notebook_live_preview.cli import is_ready_line, main, summary
from notebook_live_preview.config import load
from notebook_live_preview.stage import NOTE_ID, Stage, add_note, command_for, default_execute


def build(project, log=None):
    """Open the stage and bring it up to date, as `--once` does."""
    config = load(project / "live.toml")
    stage = Stage(config, log=log or (lambda m: None))
    stage.open()
    snapshot = Scanner(config).scan()
    stage.apply(plan(stage.built, snapshot, config.listing_pages, config.restage_neighbours), snapshot)
    return config, stage


def listing(project):
    """Make page.qmd a listing page and re-execute neighbours."""
    with open(project / "live.toml", "a") as f:
        f.write('listing_pages = ["page.qmd"]\nrestage_neighbours = true\n')


def staged(config, rel):
    return json.loads((config.stage / rel).read_text())


def sources(project):
    return {p: p.read_bytes() for p in project.rglob("*") if p.is_file() and ".build" not in p.parts}


def test_add_note_goes_after_the_title_and_replaces_an_old_one():
    nb = add_note(notebook(), "first")
    nb = add_note(nb, "second")
    ids = [c["id"] for c in nb["cells"]]
    assert ids == ["title", NOTE_ID, "code"]
    assert nb["cells"][1]["source"] == "second"
    assert add_note({"cells": []}, "x")["cells"][0]["id"] == NOTE_ID


def test_command_for_and_default_executor(project):
    values = {"python": "py", "source": "/s/a.ipynb", "out_dir": "/o", "name": "a.ipynb", "root": "/r", "stage": "/st"}
    assert command_for(["{python}", "run", "{source}", "--into", "{out_dir}/{name}"], values) == [
        "py", "run", "/s/a.ipynb", "--into", "/o/a.ipynb"]
    config = load(project / "live.toml")
    config.kernel_unset = ["MPLBACKEND"]
    config.kernel_set = {"B": "2", "A": "1"}
    command = default_execute(config)
    assert command[0] == "{python}" and command[1].endswith("execute.py")
    assert command[2:] == ["--unset", "MPLBACKEND", "--set", "A=1", "--set", "B=2", "{source}", "{out_dir}"]


def test_first_build_stages_executed_copies_and_never_writes_sources(project):
    before = sources(project)
    config, stage = build(project)
    out = staged(config, "notebooks/a.ipynb")
    assert out["cells"][1]["outputs"][0]["text"] == ["EXECUTED\n"]
    assert (config.stage / "page.qmd").read_text() == (project / "page.qmd").read_text()
    assert not (config.stage / "lib").exists()          # rerun_all files are watched, not staged
    assert sources(project) == before


def test_restart_redoes_nothing_then_only_what_changed(project):
    config, _ = build(project)
    again = Stage(config, log=lambda m: None)
    again.open()
    scanner = Scanner(config)
    assert plan(again.built, scanner.scan()) == []
    write_notebook(project / "notebooks" / "b.ipynb", notebook("# B, edited"))
    assert [(a.do, a.path) for a in plan(again.built, scanner.scan())] == [("execute", "notebooks/b.ipynb")]


def test_a_failure_is_staged_with_a_note_and_not_retried(project):
    write_notebook(project / "notebooks" / "a.ipynb", notebook("# A", code="FAIL"))
    config, stage = build(project)
    out = staged(config, "notebooks/a.ipynb")
    assert out["cells"][1]["id"] == NOTE_ID
    assert "failed" in out["cells"][1]["source"] and "a cell failed on purpose" in out["cells"][1]["source"]
    assert plan(stage.built, Scanner(config).scan()) == []     # waits for the next edit


def test_a_command_that_writes_nothing_is_a_failure(project):
    toml = (project / "live.toml").read_text().replace('"fake_execute.py", ', '"-c", "pass", ')
    (project / "live.toml").write_text(toml)
    config, _ = build(project)
    note = staged(config, "notebooks/a.ipynb")["cells"][1]["source"]
    assert "wrote no valid a.ipynb" in note


def test_removed_sources_leave_the_stage(project):
    config, stage = build(project)
    (project / "notebooks" / "b.ipynb").unlink()
    (project / "page.qmd").unlink()
    snapshot = Scanner(config).scan()
    stage.apply(plan(stage.built, snapshot), snapshot)
    assert not (config.stage / "notebooks" / "b.ipynb").exists()
    assert not (config.stage / "page.qmd").exists()
    assert (config.stage / "notebooks" / "a.ipynb").exists()


def test_a_changed_configuration_starts_over_but_keeps_quartos_cache(project):
    config, _ = build(project)
    (config.stage / ".quarto").mkdir()
    (config.stage / "leftover.txt").write_text("x")
    (project / "live.toml").write_text((project / "live.toml").read_text().replace('copy = ["*.qmd"]', "copy = []"))
    config = load(project / "live.toml")
    stage = Stage(config, log=lambda m: None)
    stage.open()
    assert not (config.stage / "leftover.txt").exists()
    assert (config.stage / ".quarto").exists()
    assert stage.built["notebooks"] == {}


def test_refuses_a_stage_it_did_not_make(project):
    config = load(project / "live.toml")
    config.stage.mkdir(parents=True)
    (config.stage / "precious.txt").write_text("x")
    with pytest.raises(SystemExit, match="not made by"):
        Stage(config).open()
    assert (config.stage / "precious.txt").exists()


def test_missing_required_file(project):
    with open(project / "live.toml", "a") as f:
        f.write('require = { "dist/page.html" = "build it first" }\n')
    with pytest.raises(SystemExit, match="build it first"):
        Stage(load(project / "live.toml")).open()


def test_once_from_the_command_line(project, capsys):
    assert main(["--config", str(project / "live.toml"), "--once"]) == 0
    out = capsys.readouterr().out
    assert "2 to execute" in out and "1 to copy" in out
    assert main(["--config", str(project / "live.toml"), "--once"]) == 0
    assert "up to date" in capsys.readouterr().out


def test_log_helpers():
    assert is_ready_line("\x1b[32mWatching files for changes\x1b[39m\n")
    assert not is_ready_line("Listening on http://127.0.0.1:4444/")
    assert summary([]) == "the stage is up to date"


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX paths")
def test_install_is_atomic_rename(project):
    """The staged file is replaced by a rename from the work folder (same file system)."""
    config, stage = build(project)
    target = config.stage / "notebooks" / "a.ipynb"
    before = target.stat().st_ino
    write_notebook(project / "notebooks" / "a.ipynb", notebook("# A2"))
    snapshot = Scanner(config).scan()
    stage.apply(plan(stage.built, snapshot), snapshot)
    assert target.stat().st_ino != before
    assert staged(config, "notebooks/a.ipynb")["cells"][0]["source"] == ["# A2"]


def test_a_new_notebook_refreshes_the_listing_page_and_reexecutes_its_neighbour(project):
    listing(project)
    config, stage = build(project)
    page = config.stage / "page.qmd"
    os.utime(page, ns=(1, 1))
    write_notebook(project / "notebooks" / "c.ipynb", notebook("# C"))
    snapshot = Scanner(config).scan()
    actions = plan(stage.built, snapshot, config.listing_pages, config.restage_neighbours)
    assert [(a.do, a.path) for a in actions] == [
        ("execute", "notebooks/b.ipynb"), ("execute", "notebooks/c.ipynb"), ("refresh", "page.qmd")]
    stage.recent = []
    stage.apply(actions, snapshot)
    # new content (quarto preview ignores a touch on a page it rendered before): the source plus a mark
    source = (project / "page.qmd").read_text()
    first = page.read_text()
    assert first == source + listing_mark(snapshot["titles"]) + "\n"
    assert stage.recent[-1] == page                           # touched again if quarto was not watching yet
    assert stage.built["titles"]["notebooks/c.ipynb"] == "# C"
    assert plan(stage.built, Scanner(config).scan(), config.listing_pages, True) == []
    # a new title: the mark changes and replaces the old one
    write_notebook(project / "notebooks" / "c.ipynb", notebook("# C, renamed"))
    snapshot = Scanner(config).scan()
    stage.apply(plan(stage.built, snapshot, config.listing_pages, True), snapshot)
    assert page.read_text() == source + listing_mark(snapshot["titles"]) + "\n" != first


def test_an_interrupted_listing_change_is_redone_on_the_next_start(project):
    listing(project)
    config, stage = build(project)
    write_notebook(project / "notebooks" / "c.ipynb", notebook("# C"))
    snapshot = Scanner(config).scan()
    actions = plan(stage.built, snapshot, config.listing_pages, config.restage_neighbours)
    stage.apply(actions[1:2], snapshot, finished=False)      # c executed, then Ctrl-C
    again = Stage(config, log=lambda m: None)
    again.open()
    redo = plan(again.built, Scanner(config).scan(), config.listing_pages, config.restage_neighbours)
    assert [(a.do, a.path) for a in redo] == [("execute", "notebooks/b.ipynb"), ("refresh", "page.qmd")]


def test_a_removed_notebook_refreshes_the_listing_page(project):
    listing(project)
    config, stage = build(project)
    (project / "notebooks" / "b.ipynb").unlink()
    messages = []
    stage.log = messages.append
    snapshot = Scanner(config).scan()
    stage.apply(plan(stage.built, snapshot, config.listing_pages, config.restage_neighbours), snapshot)
    assert messages[0] == "removed  notebooks/b.ipynb"
    assert messages[-1] == "refreshed page.qmd  (removed notebooks/b.ipynb)"
    assert "notebooks/b.ipynb" not in stage.built["titles"]


def test_an_old_state_without_titles_starts_over(project):
    config, _ = build(project)
    state = json.loads((config.work / "state.json").read_text())
    del state["snapshot"]["titles"]
    (config.work / "state.json").write_text(json.dumps(state))
    stage = Stage(config, log=lambda m: None)
    stage.open()
    assert stage.built["notebooks"] == {}
