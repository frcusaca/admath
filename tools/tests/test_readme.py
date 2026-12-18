# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""README.md's Colab table: one row per module, every link names a real notebook at course.toml's
repository and ref, and every lesson, problem bank and worksheet assignments notebook has a link."""
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))

from nbutil import ROOT, assignment_notebooks, course_config, problem_bank_notebooks, student_notebooks  # noqa: E402

LINK = re.compile(r"\(https://colab\.research\.google\.com/github/([^)]+)\)")


def colab_links():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    return LINK.findall(readme)


def test_every_colab_link_names_a_real_notebook_at_the_course_ref():
    repo = course_config()["repository"]
    prefix = repo["url"].removeprefix("https://github.com/") + "/blob/" + repo["ref"] + "/notebooks/"
    links = colab_links()
    assert links, "README.md has no Colab links"
    for link in links:
        assert link.startswith(prefix), link
        assert (ROOT / "notebooks" / link.removeprefix(prefix)).exists(), link


def test_every_lesson_bank_and_assignments_notebook_has_a_colab_link():
    names = {link.rsplit("/", 1)[-1] for link in colab_links()}
    for path in student_notebooks() + problem_bank_notebooks() + assignment_notebooks():
        assert path.name in names, f"README.md has no Colab link for {path.name}"
