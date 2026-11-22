# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Change detection and planning (specification.md, R-WATCH-*, R-PLAN-*)."""
import os

import pytest

from notebook_live_preview.changes import Action, Scanner, empty_snapshot, matches, plan, staged_path
from notebook_live_preview.config import load


def snap(notebooks=None, copy=None, rerun_all=None):
    return {"notebooks": notebooks or {}, "copy": copy or {}, "rerun_all": rerun_all or {}}


def test_nothing_changed_means_nothing_to_do():
    s = snap({"n/a.ipynb": "1"}, {"p.qmd": "2"}, {"lib/x.py": "3"})
    assert plan(s, s) == []


def test_from_an_empty_stage_everything_is_new():
    new = snap({"n/b.ipynb": "1", "n/a.ipynb": "2"}, {"p.qmd": "3"}, {"lib/x.py": "4"})
    assert plan(empty_snapshot(), new) == [
        Action("copy", "p.qmd", "new"),
        Action("execute", "n/a.ipynb", "new"),
        Action("execute", "n/b.ipynb", "new"),
    ]


def test_only_the_changed_notebook_is_executed():
    old = snap({"n/a.ipynb": "1", "n/b.ipynb": "2"})
    new = snap({"n/a.ipynb": "1", "n/b.ipynb": "changed"})
    assert plan(old, new) == [Action("execute", "n/b.ipynb", "changed")]


def test_changed_and_removed_files():
    old = snap({"n/a.ipynb": "1", "n/gone.ipynb": "2"}, {"p.qmd": "3", "old.qmd": "4"})
    new = snap({"n/a.ipynb": "1"}, {"p.qmd": "new"})
    assert plan(old, new) == [
        Action("copy", "p.qmd", "changed"),
        Action("remove", "old.qmd", "removed"),
        Action("remove", "n/gone.ipynb", "removed"),
    ]


def test_a_library_change_reexecutes_every_notebook_once():
    old = snap({"n/a.ipynb": "1", "n/b.ipynb": "2"}, rerun_all={"lib/x.py": "1"})
    new = snap({"n/a.ipynb": "1", "n/b.ipynb": "changed"}, rerun_all={"lib/x.py": "2"})
    assert plan(old, new) == [
        Action("execute", "n/a.ipynb", "lib/x.py changed"),
        Action("execute", "n/b.ipynb", "changed"),
    ]


def test_a_removed_or_added_library_file_counts_too():
    base = snap({"n/a.ipynb": "1"}, rerun_all={"lib/x.py": "1"})
    for other in ({}, {"lib/x.py": "1", "lib/y.py": "2"}):
        assert [a.do for a in plan(base, snap({"n/a.ipynb": "1"}, rerun_all=other))] == ["execute"]


@pytest.mark.parametrize("rel, patterns, expected", [
    ("notebooks/00_x.ipynb", ["notebooks/[0-9]*_*.ipynb"], True),
    ("notebooks/00_teacher_guide.ipynb", ["notebooks/*teacher*.ipynb"], True),
    ("notebooks/sub/00_x.ipynb", ["notebooks/*.ipynb"], False),
    ("python/src/pkg/sub/m.py", ["python/src/pkg/**/*.py"], True),
    ("index.qmd", ["*.qmd"], True),
    ("docs/a.qmd", ["*.qmd"], False),
])
def test_matches(rel, patterns, expected):
    assert matches(rel, patterns) is expected


def test_staged_path_stays_in_the_stage(tmp_path):
    assert staged_path(tmp_path, "notebooks/a.ipynb") == (tmp_path / "notebooks" / "a.ipynb").resolve()
    for bad in ("../a.ipynb", "x/../../a.ipynb", "/etc/passwd", "."):
        with pytest.raises(ValueError):
            staged_path(tmp_path, bad)


def test_scanner_kinds_skip_and_stage(project):
    config = load(project / "live.toml")
    config.skip = ["notebooks/b.ipynb"]
    config.copy = ["*.qmd", "notebooks/*.ipynb"]      # notebooks are never also copied
    # files inside the stage are never sources, even if a glob matches them
    (config.stage / "notebooks").mkdir(parents=True)
    (config.stage / "inside.qmd").write_text("x")
    config.notebooks = ["notebooks/*.ipynb", "**/*.ipynb"]
    (config.stage / "notebooks" / "a.ipynb").write_text("{}")
    s = Scanner(config).scan()
    assert sorted(s["notebooks"]) == ["notebooks/a.ipynb"]
    assert sorted(s["copy"]) == ["page.qmd"]
    assert sorted(s["rerun_all"]) == ["lib/helper.py"]


def test_scanner_sees_content_not_times(project):
    config = load(project / "live.toml")
    scanner = Scanner(config)
    first = scanner.scan()
    page = project / "page.qmd"
    os.utime(page, ns=(1, 1))                  # touched, same content
    assert scanner.scan() == first
    page.write_text("---\ntitle: page\n---\nHello again.\n")
    second = scanner.scan()
    assert second["copy"]["page.qmd"] != first["copy"]["page.qmd"]
    assert plan(first, second) == [Action("copy", "page.qmd", "changed")]
