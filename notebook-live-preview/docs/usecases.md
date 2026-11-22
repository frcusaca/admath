<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-live-preview: use cases (2026-11-22)

Who uses the tool and how. Requirements are in `specification.md` (R-...).

## Actors

- **Author**: writes lessons in Jupyter, VS Code or a text editor, and watches
  the preview in a browser.
- **Agent**: an AI coding agent that edits notebooks in the same checkout,
  often several at once, while the author watches.
- **Maintainer**: runs `make check`, changes the build, sets the tool up.
- **Another project**: any Quarto project with output-free notebooks.

## UC-1 Edit a notebook and see it

1. The author runs `make preview-watch`; the browser opens on the site.
2. The author saves a change to `notebooks/01_rover.ipynb`.
3. Within about two seconds the tool prints `execute notebooks/01_rover.ipynb
   (changed)`; a few seconds later `executed ...`.
4. Quarto re-renders that page and the browser reloads.

Acceptance: the source has no outputs afterwards (R-SAFE-1); only that
notebook ran (R-PLAN-1). Measured in this course: about 4 s to execute
Module 1, 3 s to render, so 8 to 10 s from save to reload.

## UC-2 An agent edits several notebooks

1. The preview runs; an agent rewrites three notebooks within a minute.
2. Each settled change is executed once, in path order (R-WATCH-3, R-PLAN-3).
3. A notebook the agent saves again while it is executing is executed again
   right after (R-EXEC-5 would stop the stale run earlier).

## UC-3 `make check` while the preview runs

1. The preview runs on `.build/preview/`.
2. The maintainer runs `make check`, which stages `.build/site/`.
3. Neither disturbs the other (R-SAFE-6). (Before this tool both used
   `.build/site/`, and on 2026-11-22 they broke each other's build.)

## UC-4 A cell raises an error

1. The author saves a notebook with a typo in a code cell.
2. The tool prints `FAILED ... staged with a note`.
3. The page shows a note under its title with the end of the log (R-EXEC-3).
4. The author fixes the typo; the next save executes it again.

For a teacher guide whose "Check the key" fails, the executed copy is staged
with the note, so the answers are still visible.

## UC-5 The library changes

1. The author changes `python/src/vecdraw/__init__.py`.
2. Every notebook is executed again, once (R-PLAN-2), because each imports it.

## UC-6 Restart after a break

1. The author stops the preview (Ctrl-C) and edits two notebooks offline.
2. `make preview-watch` again: the tool prints `2 to execute` and redoes
   only those (R-PLAN-4). Quarto re-renders pages whose inputs changed.

## UC-7 Teacher guides

`make preview-watch-teacher` uses the `teacher` variant: its own stage
(`.build/preview-teacher/`), only the teacher guides executed, and
`quarto preview --profile teacher`. Both previews can run at once (on
different ports).

## UC-8 A notebook is added, renamed or removed

A new notebook matching the globs is executed and staged; a removed one is
removed from the stage (R-PLAN-1). A website sidebar built with
`contents: auto` may not list a new page until the preview restarts (not
tested yet).

## UC-9 Another project adopts it

1. The maintainer writes a `live.toml` with `stage`, `notebooks`, `copy`, and
   maybe `rerun_all` and `kernel_unset`.
2. `PYTHONPATH=.../src python -m notebook_live_preview --config live.toml`.
3. With no `execute` command, the built-in executor runs each notebook in its
   own folder (R-EXEC-2).
