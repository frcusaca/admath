# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Publish the student site (_site/) to GitHub Pages, by hand, one version at a time.

    make publish                     build and test both sites, then run this
    python tools/publish_pages.py    publish the _site/ that is already built

The user, 2026-12-29: "Let's compile to github pages, we can set a version and updated
when we wish to publish to githubpage." Nothing publishes on its own: the site goes
out only when someone runs this. It refuses unless

- the working tree is clean and HEAD is already on GitHub (origin/<branch>), so the
  published site is exactly a commit anyone can check out;
- _site/ exists and its pages show the version tools/version.py computes now, so it
  was built from HEAD (a stale build would carry an older number).

Then it commits the contents of _site/ (plus .nojekyll, so GitHub serves every file
as it is) as one commit on the branch `gh-pages`, on top of the last published one,
with the version and the source commit in its message, and pushes it. It also tags
the source commit `pages/vX.Y.Z` and pushes the tag, so each published version can
be found again. It never checks anything out: the commit is built with a separate
index file under .build/, so the working tree is untouched.

Only the student site is published. The teacher site holds every answer key and
stays off Pages. GitHub serves the branch once the repository's Settings > Pages
says "Deploy from a branch: gh-pages, / (root)".
"""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import version as course_version  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
BRANCH = "gh-pages"
INDEX = ROOT / ".build" / "pages.index"


def git(*args, env=None, check=True):
    """Run git in the repository and return what it printed, without the last newline."""
    out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, env=env)
    if check and out.returncode != 0:
        sys.exit(f"publish: git {' '.join(args)} failed:\n{out.stderr.strip()}")
    return out.stdout.strip()


def problems(dirty, unpushed, site_exists, site_version, wanted):
    """Why publishing must not go ahead (an empty list when it may)."""
    found = []
    if dirty:
        found.append("the working tree has changes: commit them (and push) first")
    if unpushed:
        found.append("HEAD is not on GitHub yet: push it first, so the site matches a commit anyone can see")
    if not site_exists:
        found.append("_site/ is missing: run `make site` (or `make publish`, which builds it)")
    elif "+unknown" in wanted:
        found.append(f"the version cannot be counted ({wanted}): is the `since` commit of course.toml here?")
    elif site_version != wanted:
        found.append(f"_site/ shows {site_version or 'no version'}, HEAD is {wanted}: rebuild it with `make site`")
    return found


def built_version():
    """The version the built site's front page shows in its footer, or None."""
    page = SITE / "index.html"
    if not page.exists():
        return None
    text = page.read_text(encoding="utf-8", errors="replace")
    number = course_version.version()
    return number if f">{number}<" in text else None


def message(number, source):
    """The gh-pages commit's message: which version, built from which commit."""
    return f"Publish the student site {number}\n\nBuilt from {source} by tools/publish_pages.py (make publish).\n"


def main():
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    git("fetch", "-q", "origin")
    head = git("rev-parse", "HEAD")
    dirty = bool(git("status", "--porcelain"))
    upstream = git("rev-parse", "-q", "--verify", f"origin/{branch}", check=False)
    unpushed = not upstream or bool(git("rev-list", f"origin/{branch}..HEAD"))
    number = course_version.version()
    found = problems(dirty, unpushed, SITE.is_dir(), built_version(), number)
    if found:
        sys.exit("publish: not publishing:\n  - " + "\n  - ".join(found))

    (SITE / ".nojekyll").write_text("")
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    if INDEX.exists():
        INDEX.unlink()
    env = dict(os.environ, GIT_INDEX_FILE=str(INDEX))
    # every file of _site/, whatever the repository's .gitignore says about it
    git("--work-tree", str(SITE), "add", "--all", "--force", ".", env=env)
    tree = git("write-tree", env=env)
    INDEX.unlink()
    parent = git("rev-parse", "-q", "--verify", f"origin/{BRANCH}", check=False)
    if parent and git("rev-parse", f"{parent}^{{tree}}") == tree:
        print(f"publish: GitHub Pages already shows this site ({number}); nothing to do")
        return
    args = ["commit-tree", tree, "-m", message(number, head)]
    if parent:
        args[2:2] = ["-p", parent]
    commit = git(*args)
    git("push", "-q", "origin", f"{commit}:refs/heads/{BRANCH}")
    tag = f"pages/{number}"
    if not git("rev-parse", "-q", "--verify", f"refs/tags/{tag}", check=False):
        git("tag", "-a", tag, head, "-m", f"The student site {number}, published to GitHub Pages")
    git("push", "-q", "origin", f"refs/tags/{tag}")
    print(f"publish: the student site {number} is on branch {BRANCH} ({commit[:7]}), tagged {tag}")


if __name__ == "__main__":
    main()
