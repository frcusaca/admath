<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Migration dump: the main session's working state, for the agent on the new machine

On 2026-12-12 the user moved this work to another machine. Everything moves through git (user: "Everything has to pass through git."). This file holds what git did not hold yet: the main session's memories, how it works with the user and with subagents, where the work stands, and what it learned that is written nowhere else. The repository holds the rest: `AGENTS.md` (rules, map, gotchas), `docs/conventions.md`, and `docs/todo/scratch.todo.md` (every open item, every decision waiting for the user, all history).

## How to use this file (keep this section to the end)

You are the new main session. Work down this file until it is empty, so it shrinks as you catch up:

1. Read a section. Do what it says: write a memory, check something on this machine, or just take it in.
2. When the section is absorbed, delete it from this file and commit that alone: `Migration: <section> absorbed (LA course)`, with the usual trailers (AGENTS.md rule 9). `make check` comes first, as always (rule 8).
3. Something may be wrong or out of date on this machine (a path, a tool, a version). Fix it where it belongs, in `AGENTS.md`, `maintainer.readme.md` or the scratch list, not here.
4. When only this section is left, delete the file and its line in `AGENTS.md` ("Migration in progress") in one commit, and update the map. You are caught up: carry on with the user from `docs/todo/scratch.todo.md`.

Push only when the user says so (rule 6). Pushing this file was the user's request of 2026-12-12; later pushes need their word again.

## 4. Where the work stands (2026-12-12)

- `jia` at `939ebdc` (v0.6.25) plus this file's commit. `make check` passed. This push (user, 2026-12-12) sends the 17 commits that were waiting, including the user's right-hand model in `inputs/2026/12/11/` and the still they later deleted (in commit `b9a2b4e`, removed again in `8d5d2e7`). Pushing settled the open question of scrubbing that still from the history: it is public now.
- No subagents running, no worktrees.
- Last done: (206), the user's 3D right-hand model in Part 0.1 with three.js vendored, and (210), unit vectors written $\mathbf{1}_{\mathbf{a}}$ (bold 1, the vector as subscript), with `check-latex` keeping hats out. Both are in the scratch Log.
- The user's own `make preview-watch` usually runs on port 7961. It is theirs: don't stop it, and don't take the port.
