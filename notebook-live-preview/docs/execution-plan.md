<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-live-preview: execution plan (2026-11-22)

What is built, what could come next, and what the user decides. Each step is
one small commit (AGENTS.md rule 8). Efforts are rough, in focused hours (h).

## Phase 0: experiments (done, 2026-11-22)

Experiments A to D in `design.md` on a throwaway project: Quarto writes
outputs into an executed `.ipynb`, no option avoids it, `pre-render` cannot
redirect the input, and `quarto preview` reloads when a staged file is
replaced. Decided: keep a staged copy, built by our own small tool ("plan B",
user, 2026-11-22).

## Phase 1: first working version (done, 2026-11-22)

| Step | What | Requirements |
| --- | --- | --- |
| 1.1 | Package: configuration, scan and plan, stage, built-in executor, loop | R-SCOPE-*, R-SAFE-*, R-WATCH-1 to 4, R-PLAN-*, R-EXEC-1 to 4, R-STAGE-*, R-PREV-*, R-CFG-*, R-CLI-* |
| 1.2 | Unit and end-to-end tests with a stand-in executor (`make test-live-preview`, in `make check`) | R-TEST-1 |
| 1.3 | Course wiring: `tools/live_preview.toml`, `stage_site.py --notebook`, `make preview-watch`, `make preview-watch-teacher` | R-EXEC-1, R-SAFE-6 |
| 1.4 | Experiment E found and fixed: touch files staged before Quarto watches | R-PREV-3 |
| 1.5 | Manual test on a copy of the repository (`design.md`, section 3) | R-TEST-2 (by hand) |

## Phase 2: polish (proposed, about 1 day)

| Step | What | Effort |
| --- | --- | --- |
| 2.1 | Automated smoke test: the throwaway project, `quarto preview` on a free port, replace a notebook, wait for the websocket's `reload` (R-TEST-2). Slow (about 15 s); maybe only in `make check`, not `make test`. | 3 h |
| 2.2 | Stop a running execution when its source changes again (R-EXEC-5). | 2 h |
| 2.3 | A failure note that keeps the course's site rewrites (run the rewrite on the source copy too). | 1 h |
| 2.4 | Re-render the neighbours' `<<`/`>>` strips when a title changes. **Done 2026-11-27** by re-executing them (`restage_neighbours`), with `listing_pages` for the index; a rewrite without executing would be faster. | 2 h |
| 2.5 | Decide D-1 (what `make preview` becomes) and apply it. | 0.5 h |

## Phase 3: maybe

- Events instead of polling (`watchfiles`, MIT) if polling is ever too slow (R-WATCH-5).
- Execute several notebooks at once.
- A `pyproject.toml` so other projects can `pip install` it; its own
  repository; publishing on PyPI. Each needs the user's approval (rule 6).
- If Quarto adopts the upstream request (`upstream-quarto-request.md`), much
  of this tool may become a Quarto setting plus a pre-render step; revisit then.

## Decisions

The user decides these. "Recommended" is this plan's suggestion only.

| Id | Decision | Recommended |
| --- | --- | --- |
| D-1 | `make preview`: keep it one-shot on `.build/site/` (it still collides with `make check`), point it at its own folder, or make it an alias of `make preview-watch` | alias of `preview-watch` (and `preview-teacher` of `preview-watch-teacher`) |
| D-2 | Post the upstream request (`upstream-quarto-request.md`) to quarto-dev/quarto-cli, as a discussion or an issue, and from which account | a GitHub Discussion ("Ideas"), after a search for an existing one |
| D-3 | Name: `notebook-live-preview` / `notebook_live_preview`, next to `notebook-i18n` | keep |
| D-4 | Phase 2: which steps, and whether the smoke test (2.1) runs in `make check` | 2.1 (in `make check`), 2.3, 2.5 |
| D-5 | Later: its own repository and package (rule 6) | stay here until a second project wants it |
