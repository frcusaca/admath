# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""tools/version.py: the patch is the number of commits since `since`, and it never crashes."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import version as v  # noqa: E402


def git(root, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=root, check=True,
                   capture_output=True)


def commit(root, n):
    (root / "f.txt").write_text(str(n))
    git(root, "add", "f.txt")
    git(root, "commit", "-q", "-m", f"c{n}")


def head(root):
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True).stdout.strip()


def course(root, since, base=3):
    (root / "course.toml").write_text(f'[version]\nversion = "0.6"\npatch_base = {base}\nsince = "{since}"\n')


def test_the_patch_is_the_base_plus_the_commits_since(tmp_path):
    git(tmp_path, "init", "-q")
    commit(tmp_path, 0)
    course(tmp_path, head(tmp_path))
    assert v.version(tmp_path) == "v0.6.3"
    commit(tmp_path, 1)
    commit(tmp_path, 2)
    assert v.version(tmp_path) == "v0.6.5"


def test_an_unknown_commit_gives_unknown_and_does_not_crash(tmp_path):
    git(tmp_path, "init", "-q")
    commit(tmp_path, 0)
    course(tmp_path, "0" * 40)
    assert v.version(tmp_path) == "v0.6+unknown"


def test_no_git_repository_gives_unknown(tmp_path):
    course(tmp_path, "0" * 40)
    assert v.commits_since("0" * 40, tmp_path) is None
    assert v.version(tmp_path) == "v0.6+unknown"


def test_the_real_course_has_a_version():
    assert v.version().startswith("v0.")


def test_the_footer_file_shows_the_number_on_the_site_and_in_the_pdf():
    text = v.footer_yaml("v1.2.3")
    assert 'right: "v1.2.3"' in text
    assert "\\ofoot*{\\small v1.2.3 \\textperiodcentered{} \\pagemark}" in text
    assert "cfoot" not in text      # the center would overlap the long copyright line
    assert "include-in-header" not in text     # it would replace _quarto.yml's own list
