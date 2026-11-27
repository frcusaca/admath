# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Change detection and planning (specification.md, R-WATCH-*, R-PLAN-*)."""
import json
import os

import pytest

from conftest import notebook, write_notebook
from notebook_live_preview.changes import (
    Action, Scanner, empty_snapshot, listing_changes, listing_mark, matches, notebook_title, plan, stale_neighbours, staged_path,
)
from notebook_live_preview.config import load


def snap(notebooks=None, copy=None, rerun_all=None, titles=None):
    """A snapshot; each notebook's title is "# " plus its name unless `titles` says otherwise."""
    notebooks = notebooks or {}
    if titles is None:
        titles = {rel: "# " + rel for rel in notebooks}
    return {"notebooks": notebooks, "copy": copy or {}, "rerun_all": rerun_all or {}, "titles": titles}


def test_nothing_changed_means_nothing_to_do():
    s = snap({"n/a.ipynb": "1"}, {"p.qmd": "2"}, {"lib/x.py": "3"})
    assert plan(s, s) == []


def test_from_an_empty_stage_everything_is_new():
    new = snap({"n/b.ipynb": "1", "n/a.ipynb": "2"}, {"p.qmd": "3"}, {"lib/x.py": "4"})
    assert plan(empty_snapshot(), new, listing=["p.qmd"], restage_neighbours=True) == [
        Action("copy", "p.qmd", "new"),
        Action("execute", "n/a.ipynb", "new"),
        Action("execute", "n/b.ipynb", "new"),
        Action("refresh", "p.qmd", "new n/a.ipynb and 1 more"),   # after the notebooks it lists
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


# The listing: which notebooks there are, and their titles (listing_pages, restage_neighbours).

FIVE = {f"n/{i}.ipynb": str(i) for i in range(5)}


def test_notebook_title():
    def title(cells):
        return notebook_title(json.dumps({"cells": cells}).encode())
    md = {"cell_type": "markdown", "source": ["\n", "# Module 1: Moves\n", "More.\n"]}
    assert title([md]) == "# Module 1: Moves"
    assert title([{"cell_type": "code", "source": "x = 1"}, {"cell_type": "markdown", "source": "  "}, md]) == "# Module 1: Moves"
    assert title([{"cell_type": "markdown", "source": "One line"}]) == "One line"
    assert title([]) == ""
    assert notebook_title(b"not json") == "" and notebook_title(b"[1, 2]") == "" and notebook_title(b'{"cells": 3}') == ""


def test_listing_changes_says_what_changed():
    old = {"a": "A", "b": "B", "c": "C"}
    assert listing_changes(old, old) == ""
    assert listing_changes(old, {"a": "A", "b": "B2", "d": "D", "e": "E"}) == (
        "new d and 1 more, removed c, new title in b")


def test_listing_mark_is_a_comment_that_follows_the_listing():
    one = listing_mark({"a": "A", "b": "B"})
    assert one.startswith("<!-- ") and one.endswith(" -->") and "\n" not in one
    assert listing_mark({"b": "B", "a": "A"}) == one
    assert listing_mark({"a": "A", "b": "B2"}) != one and listing_mark({"a": "A"}) != one


def test_stale_neighbours():
    old = {"a": "A", "b": "B", "c": "C", "d": "D"}
    assert stale_neighbours(old, old) == {}
    assert stale_neighbours(old, {**old, "e": "E"}) == {"d": "e"}               # added at the end
    assert stale_neighbours(old, {**old, "bb": "BB"}) == {"b": "bb", "c": "bb"}  # added in the middle
    assert stale_neighbours(old, {"a": "A", "b": "B", "d": "D"}) == {"b": "d", "d": "b"}   # removed
    assert stale_neighbours(old, {**old, "b": "B, new"}) == {"a": "b", "c": "b"}         # retitled
    assert stale_neighbours({}, old) == {}                                     # all new anyway


def test_an_added_notebook_refreshes_the_listing_and_its_neighbour():
    old = snap(dict(FIVE), {"index.qmd": "i", "other.qmd": "o"})
    new = snap({**FIVE, "n/5.ipynb": "5"}, {"index.qmd": "i", "other.qmd": "o"})
    assert plan(old, new, listing=["index.qmd"], restage_neighbours=True) == [
        Action("execute", "n/4.ipynb", "next to n/5.ipynb"),
        Action("execute", "n/5.ipynb", "new"),
        Action("refresh", "index.qmd", "new n/5.ipynb"),
    ]
    # without restage_neighbours, only the page; without listing pages, nothing more
    assert [a.path for a in plan(old, new, listing=["*.qmd"])] == ["n/5.ipynb", "index.qmd", "other.qmd"]
    assert [a.path for a in plan(old, new)] == ["n/5.ipynb"]


def test_a_removed_or_renamed_notebook_refreshes_both_sides():
    old = snap(dict(FIVE), {"index.qmd": "i"})
    gone = dict(FIVE)
    del gone["n/2.ipynb"]
    assert plan(old, snap(gone, {"index.qmd": "i"}), ["index.qmd"], True) == [
        Action("remove", "n/2.ipynb", "removed"),
        Action("execute", "n/1.ipynb", "next to n/3.ipynb"),
        Action("execute", "n/3.ipynb", "next to n/1.ipynb"),
        Action("refresh", "index.qmd", "removed n/2.ipynb"),
    ]
    renamed = {**gone, "n/2b.ipynb": "2"}
    actions = plan(old, snap(renamed, {"index.qmd": "i"}), ["index.qmd"], True)
    assert [(a.do, a.path) for a in actions] == [
        ("remove", "n/2.ipynb"), ("execute", "n/1.ipynb"), ("execute", "n/2b.ipynb"), ("execute", "n/3.ipynb"),
        ("refresh", "index.qmd")]


def test_a_new_title_refreshes_the_listing_and_neighbours_but_other_edits_do_not():
    old = snap(dict(FIVE), {"index.qmd": "i"})
    edited = snap({**FIVE, "n/2.ipynb": "changed"}, {"index.qmd": "i"}, titles=old["titles"])
    assert plan(old, edited, ["index.qmd"], True) == [Action("execute", "n/2.ipynb", "changed")]
    retitled = snap({**FIVE, "n/2.ipynb": "changed"}, {"index.qmd": "i"},
                    titles={**old["titles"], "n/2.ipynb": "# Module 2, renamed"})
    assert plan(old, retitled, ["index.qmd"], True) == [
        Action("execute", "n/1.ipynb", "next to n/2.ipynb"),
        Action("execute", "n/2.ipynb", "changed"),
        Action("execute", "n/3.ipynb", "next to n/2.ipynb"),
        Action("refresh", "index.qmd", "new title in n/2.ipynb"),
    ]


def test_a_listing_page_is_refreshed_only_if_it_is_staged():
    old = snap(dict(FIVE))
    new = snap({**FIVE, "n/5.ipynb": "5"}, {"index.qmd": "i"})
    assert [a.do for a in plan(old, new, ["index.qmd", "missing.qmd"])] == ["copy", "execute", "refresh"]
    # a page copied in this same plan is refreshed too, after the notebooks it lists
    assert plan(old, new, ["index.qmd"])[-1] == Action("refresh", "index.qmd", "new n/5.ipynb")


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


def test_scanner_reads_titles(project):
    config = load(project / "live.toml")
    scanner = Scanner(config)
    assert scanner.scan()["titles"] == {"notebooks/a.ipynb": "# A", "notebooks/b.ipynb": "# B"}
    write_notebook(project / "notebooks" / "a.ipynb", notebook("# A, renamed", code="print(1)"))
    write_notebook(project / "notebooks" / "c.ipynb", notebook("# C"))
    assert scanner.scan()["titles"] == {
        "notebooks/a.ipynb": "# A, renamed", "notebooks/b.ipynb": "# B", "notebooks/c.ipynb": "# C"}
