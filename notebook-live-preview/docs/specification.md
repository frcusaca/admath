<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-live-preview: specification (2026-11-22)

What the tool must do. `design.md` says how (and records the experiments that
shaped it), `usecases.md` who uses it and how, and `execution-plan.md` what is
built and what is next. The background is scratch item (147) of
`docs/todo/scratch.todo.md`.

"Must" is required in the first version (v1); "should" is wanted later; "may"
is allowed. Each requirement says where it is met: a module, a test, or
**not yet**.

## 1. Scope

- **R-SCOPE-1** The tool gives a live preview of a Quarto project whose
  `.ipynb` sources are committed without outputs and must never be executed
  in place. (v1)
- **R-SCOPE-2** It is generic: nothing in its code names a particular
  project, folder, profile or environment variable. A project's settings come
  from a configuration file. (v1; `config.py`)
- **R-SCOPE-3** It needs only Python 3.13+ and its standard library, plus
  Jupyter's `nbclient` and `nbformat` for the built-in executor. (v1)
- **R-NONGOAL-1** It does not replace `quarto render` for publishing; the
  release build stays a full, clean stage (`make site`).
- **R-NONGOAL-2** It does not render anything itself; `quarto preview` does.

## 2. Safety

- **R-SAFE-1** It never writes, moves or deletes a source file. All writes go
  to the stage folder or the work folder beside it. (v1; `changes.staged_path`,
  `test_first_build_stages_executed_copies_and_never_writes_sources`)
- **R-SAFE-2** It refuses a stage folder that is the project root or contains
  it. (v1; `config.check_stage`, `test_stage_never_holds_the_project`)
- **R-SAFE-3** It refuses a non-empty stage folder it did not create. (v1;
  `test_refuses_a_stage_it_did_not_make`)
- **R-SAFE-4** Files inside the stage or work folder are never treated as
  sources, even if a glob matches them. (v1; `test_scanner_kinds_skip_and_stage`)
- **R-SAFE-5** The built-in executor refuses to write over its source. (v1)
- **R-SAFE-6** Its stage is its own: running it never disturbs another build
  (in this course, `make check` stages in `.build/site/`; the live preview in
  `.build/preview/`). (v1; `tools/live_preview.toml`)

## 3. Watching

- **R-WATCH-1** It watches three kinds of files, chosen by globs: notebooks
  (executed), copied files, and `rerun_all` files (not staged; a change
  re-executes every notebook). (v1)
- **R-WATCH-2** Content decides, not times: a file rewritten with the same
  bytes causes no work. (v1; `test_scanner_sees_content_not_times`)
- **R-WATCH-3** It waits until a change has settled (two scans in a row
  agree) before acting, so a file still being written is not executed. (v1)
- **R-WATCH-4** It polls (default every second) and needs no watcher library.
  It should stay cheap: unchanged files (same size and time) are not re-read. (v1)
- **R-WATCH-5** It should react to events (inotify and friends) instead of
  polling, if polling ever proves too slow. **Not yet.**

## 4. Planning

- **R-PLAN-1** Only what changed is redone: a changed notebook is executed,
  a changed file is copied, a removed source is removed from the stage. (v1;
  `test_changes.py`)
- **R-PLAN-2** A `rerun_all` change (added, removed or changed) executes every
  notebook once, even if several things changed. (v1)
- **R-PLAN-3** Quick actions (copies, removals) come before executions;
  executions run one at a time in path order; refreshes (R-PLAN-5) come last. (v1)
- **R-PLAN-4** The stage remembers what it was built from (`state.json`), so
  a restart only redoes what changed meanwhile. A changed configuration
  starts the stage over, keeping Quarto's cache `.quarto/`. The listing is
  recorded only when a plan finishes, so an interrupted one refreshes the
  listing pages and neighbours on the next start. (v1;
  `test_an_interrupted_listing_change_is_redone_on_the_next_start`)
- **R-PLAN-5** The *listing* is which notebooks there are, in path order,
  and their titles (the first non-blank line of each one's first markdown
  cell). When it changes (a notebook added, removed or renamed, or a title
  changed), the configured `listing_pages` are staged again after the plan's
  executions, with an HTML comment naming the listing as their last line, so
  that their content changes and a page that lists the notebooks when it
  renders shows the new list (a touch is not enough: `design.md`, experiment F). Added 2026-11-27: the course's index page kept
  showing Modules 0 to 4 after Module 5 appeared. (`changes.plan`,
  `test_an_added_notebook_refreshes_the_listing_and_its_neighbour`,
  `test_a_new_notebook_while_watching_refreshes_the_listing_page`)
- **R-PLAN-6** With `restage_neighbours`, the same change also re-executes
  each notebook whose previous or next notebook, or that one's title, is not
  what it was, since its previous / next links name them. (`changes.stale_neighbours`,
  `test_stale_neighbours`)

## 5. Executing

- **R-EXEC-1** A notebook is executed by a configurable command that writes
  the executed copy into a fresh temporary folder. The project can use its
  own runner (this course: `tools/stage_site.py --notebook`, which also does
  the site rewrites and the teacher guides' answer-key check). (v1)
- **R-EXEC-2** Without a configured command, the built-in executor runs the
  notebook with nbclient in the source's folder, with configurable kernel
  environment (`kernel_unset`, `kernel_set`). (v1; `test_execute.py`)
- **R-EXEC-3** A failed execution (non-zero exit, or no valid notebook
  written) is staged with a note under the first cell that shows the end of
  the log; it is not retried until the source changes again. (v1)
- **R-EXEC-4** The command's output is passed through to the terminal. (v1)
- **R-EXEC-5** It should stop an execution whose source changes again while it
  runs, and start over. **Not yet** (today the next scan re-executes it after).

## 6. Staging

- **R-STAGE-1** Every file reaches the stage in one rename from the work
  folder, so the preview never reads a half-written file. (v1;
  `test_install_is_atomic_rename`)
- **R-STAGE-2** The preview starts at once: copies first, and each notebook
  without a staged copy yet is staged unexecuted with a "still being
  executed" note, replaced when its execution finishes. (v1)

## 7. The preview

- **R-PREV-1** It runs one `quarto preview` in the stage folder, with the
  configured and command-line arguments, in its own process group. (v1)
- **R-PREV-2** It relies on `quarto preview` to re-render a replaced file
  and reload the browser (`design.md`, experiment C). (v1)
- **R-PREV-3** Files staged or refreshed before the preview starts watching
  are touched again once it does, since Quarto misses them (`design.md`,
  experiment E). (v1)
- **R-PREV-4** Ctrl-C, SIGTERM and SIGHUP stop the tool and the preview
  server; if the preview exits, the tool exits with its code. (v1)

## 8. Configuration and command line

- **R-CFG-1** One TOML file; unknown keys and wrong types are errors naming
  the key. (v1; `test_config.py`)
- **R-CFG-2** `[variant.NAME]` tables override top-level keys (`--variant`),
  for a second profile with its own stage. A variant cannot change `root`. (v1)
- **R-CLI-1** `--once` updates the stage and exits (for scripts, tests and
  agents that want the stage without a server). (v1)
- **R-CLI-2** Everything after `--` goes to `quarto preview`. (v1)

## 9. Tests

- **R-TEST-1** The pure parts (configuration, change detection, planning,
  path mapping, notes, command filling) have unit tests; staging is tested
  end to end with a stand-in executor; the built-in executor with a real
  kernel when one is installed. (v1; `tests/`, `make test-live-preview`)
- **R-TEST-2** The loop with a real `quarto preview` is tested by hand
  (`design.md`, "Manual test"). It should get an automated smoke test.
  **Not yet.**
