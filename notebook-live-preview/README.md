<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-live-preview

A live `quarto preview` for projects whose Jupyter notebooks must stay
output-free. Quarto writes the outputs back into any `.ipynb` it executes
(`docs/design.md`, experiment A), so such a project cannot let Quarto execute
its sources. This tool keeps an executed copy of the project in a stage
folder, re-executes only the notebook that changed, and keeps one
`quarto preview` running on the copy. Quarto then re-renders the page and
reloads the browser.

It is generic: nothing in `src/` names this course. A project describes itself
in a small TOML file. It was built for *Linear Algebra Circle* (scratch item
(147)), whose settings are in `../tools/live_preview.toml`.

**Status: first working version (2026-11-22).** Python 3.13 or later, standard
library only; the built-in executor also needs `nbclient` and `nbformat`.

## Use

In this repository:

```sh
make preview-watch                              # student site, staged in .build/preview/, port 34961
make preview-watch-teacher                      # teacher guides, in .build/preview-teacher/, port 34962
make preview-watch PREVIEW_PORT=4444 ARGS="--no-browser"   # another port; more arguments for quarto preview
```

Anywhere else:

```sh
PYTHONPATH=notebook-live-preview/src python -m notebook_live_preview \
    --config live.toml [--variant NAME] [--quarto PATH] [--once] [-- QUARTO PREVIEW ARGS]
```

`--once` brings the stage up to date and exits without starting the preview.
Ctrl-C stops the tool and the preview server.

What it prints:

```
live-preview: stage .../.build/preview: 9 to copy, 5 to execute
live-preview: starting preview in .../.build/preview
live-preview: execute  notebooks/01_rover.ipynb  (changed)
live-preview: executed notebooks/01_rover.ipynb  (4.4 s)
live-preview: FAILED   notebooks/03_home.ipynb  (exit code 1, 2.5 s); staged with a note
live-preview: execute  notebooks/04_basis.ipynb  (next to notebooks/05_matrix.ipynb)
live-preview: refreshed index.qmd  (new notebooks/05_matrix.ipynb)
```

A failed notebook is staged with a note under its title, showing the end of
the log, so the preview shows the problem instead of an old page.

## Configuration

Paths and globs are relative to `root`; `root` is relative to the file.

| Key | Meaning | Default |
| --- | --- | --- |
| `root` | the project folder | `"."` |
| `stage` | the stage folder (the tool also keeps `<stage>.work/` beside it) | required |
| `notebooks` | globs of notebooks to execute and stage | required |
| `skip` | globs never watched | `[]` |
| `copy` | globs of files staged as they are (pages, `_quarto.yml`, ...) | `[]` |
| `rerun_all` | globs whose change re-executes every notebook (a library they import) | `[]` |
| `listing_pages` | globs of copied pages that list the notebooks (a table of contents built when the page renders): refreshed (staged again after the executions, with a comment line `<!-- notebook-live-preview: listing ... -->` at the end, so a Markdown-like page only) when a notebook is added, removed or renamed, or its title (the first line of its first markdown cell) changes | `[]` |
| `restage_neighbors` | `true`: on such a change, also re-execute each notebook whose previous or next notebook (in path order), or that one's title, changed, for "previous / next" links the executor writes | `false` |
| `execute` | the command that executes one notebook: placeholders `{python}`, `{source}`, `{out_dir}`, `{name}`, `{root}`, `{stage}`; it must write `{out_dir}/{name}` and exit 0 | the built-in executor |
| `kernel_unset`, `kernel_set` | environment for the built-in executor's kernel | `[]`, `{}` |
| `require` | `{ "path" = "hint" }`: files that must exist before staging | `{}` |
| `quarto` | the quarto executable (a path with `/` is relative to `root`) | `"quarto"` |
| `preview_args` | extra arguments for `quarto preview` | `[]` |
| `poll` | seconds between scans | `1.0` |
| `[variant.NAME]` | any of the above but `root`, used with `--variant NAME` | |

## In this folder

| Path | What it is |
| --- | --- |
| `src/notebook_live_preview/` | The package: `config.py` (TOML), `changes.py` (scan, plan; pure), `stage.py` (carry out a plan), `execute.py` (built-in executor), `cli.py` (the loop and `quarto preview`). |
| `tests/` | pytest, run by `make test-live-preview` (part of `make check`). |
| `docs/specification.md` | Numbered requirements (R-...). |
| `docs/usecases.md` | Use cases UC-1 to UC-9. |
| `docs/design.md` | The experiments with Quarto 1.11.9 that decided the design, then the design. |
| `docs/execution-plan.md` | What is done, what comes next, and the open decisions. |
| `docs/upstream-quarto-request.md` | A draft feature request for Quarto. **Not posted.** |

## Borrowing

Nothing is copied in yet. Following `AGENTS.md` rule 10, permissively licensed
code may be borrowed later (for example a file watcher such as `watchfiles`,
MIT), with its notice kept.
