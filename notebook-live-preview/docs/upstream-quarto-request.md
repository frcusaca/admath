<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Draft: upstream feature request for Quarto

**Status: draft, not posted.** Posting needs the user's approval (AGENTS.md
rule 6; decision D-2 in `execution-plan.md`). Before posting, search
quarto-dev/quarto-cli issues and discussions for an existing request
("ipynb execute in place", "do not write outputs to notebook", "keep
notebook clean"), and re-run the reproduction on the latest Quarto release.
Suggested venue: GitHub Discussions, category "Ideas" (or a feature-request
issue if the maintainers prefer).

---

## Title

Execute `.ipynb` inputs without writing outputs back to the source notebook (for `render` and `preview`)

## Summary

When Quarto executes a `.qmd`, it works on a transient `<name>.quarto_ipynb`
and the source is left alone. When it executes an `.ipynb` (`--execute` or
`execute: enabled: true`), it executes the source notebook itself and writes
the outputs into it. Projects that commit notebooks **without outputs**
(teaching material where students should predict before they run; repositories
that keep diffs small; notebooks stripped by `nbstripout`) therefore cannot use
`quarto preview` with execution: every preview dirties the sources. We would
like an option to execute `.ipynb` inputs through a transient copy, the way
`.qmd` inputs are executed.

## Reproduction (Quarto 1.11.9, Linux)

```sh
mkdir repro && cd repro
cat > _quarto.yml <<'EOF'
project:
  type: website
EOF
cat > nb.ipynb <<'EOF'
{"nbformat": 4, "nbformat_minor": 5,
 "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}},
 "cells": [{"cell_type": "code", "id": "c", "metadata": {}, "execution_count": null,
            "outputs": [], "source": ["print('OUTPUT', 6 * 7)"]}]}
EOF
quarto preview --render html --execute --no-browser    # stop it with Ctrl-C after "Watching files"
grep -c "OUTPUT 42" nb.ipynb                            # 1: the output is now in the source
```

The same happens with `quarto render --execute`, with
`execute: { enabled: true, freeze: auto }`, and with `--output-dir` pointing
elsewhere. (`execute: cache: true` needs jupyter-cache; from reading
`notebook.py` it writes the notebook back as well.)

**Expected (with the new option):** the site shows the outputs; `nb.ipynb`
is byte-for-byte unchanged.

## Where it happens

- In the Jupyter engine's `target()`, a `.qmd` (or percent script) gets
  `input: <stem>.quarto_ipynb` with `transient: true`, but an `.ipynb` gets
  `input: file` with `transient: false`.
- `share/jupyter/notebook.py`, `notebook_execute`, ends with
  `nb_write(client.nb, input)`, so for an `.ipynb` the executed notebook
  replaces the source.

## Proposal

An option (name up to the maintainers), for example

```yaml
execute:
  enabled: true
  ipynb-in-place: false     # execute a transient copy; never write the source
```

or a command-line flag such as `--execute-transient`. When set, an `.ipynb`
target would be copied to a transient `<stem>.quarto_ipynb` (as `.qmd` targets
are), executed there, and removed afterwards (or kept with `keep-ipynb`).
`freeze` could then store the results as it does for `.qmd`, which would make
`quarto preview` on a clean-notebook project both correct and fast.

## Why it matters

`quarto preview` is the natural tool for writing notebook-based course
material. Today such a project has to copy itself into a staging folder,
execute the notebooks there, and preview the copy; and a preview of the copy
only stays live if a separate watcher keeps the copy in step. (We built
exactly that, a small tool that stages, re-executes changed notebooks and
keeps `quarto preview` running on the copy.) A built-in option would make all
of that unnecessary.

## Workarounds tried

- `freeze: auto`, `cache: true`, `--output-dir`, `keep-ipynb`: see above.
- A `project: pre-render:` script runs during preview (first render and each
  re-render, with `QUARTO_PROJECT_INPUT_FILES`), but cannot change which file
  Quarto reads, so it cannot redirect execution away from the source.
- Converting notebooks to `.qmd` works but changes the authoring format.

One more observation, possibly worth its own issue: files in a previewed
project that change during the preview's first full render, before
"Watching files for changes" appears, are not re-rendered later; touching
them after that line appears fixes it.
