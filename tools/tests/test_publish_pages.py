# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""tools/publish_pages.py: it refuses to publish anything that is not exactly a pushed, freshly built commit."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import publish_pages as p  # noqa: E402


def test_a_clean_pushed_fresh_build_may_be_published():
    assert p.problems(False, False, True, "v0.7.50", "v0.7.50") == []


def test_changes_in_the_working_tree_stop_it():
    assert any("working tree" in x for x in p.problems(True, False, True, "v0.7.50", "v0.7.50"))


def test_a_commit_not_on_github_stops_it():
    assert any("not on GitHub" in x for x in p.problems(False, True, True, "v0.7.50", "v0.7.50"))


def test_a_missing_site_stops_it():
    assert any("missing" in x for x in p.problems(False, False, False, None, "v0.7.50"))


def test_a_stale_build_stops_it():
    found = p.problems(False, False, True, None, "v0.7.51")
    assert any("rebuild" in x for x in found)


def test_an_uncountable_version_stops_it():
    assert any("cannot be counted" in x for x in p.problems(False, False, True, None, "v0.7+unknown"))


def test_the_message_names_the_version_and_the_source_commit():
    text = p.message("v0.7.50", "abc123")
    assert text.startswith("Publish the student site v0.7.50")
    assert "abc123" in text
