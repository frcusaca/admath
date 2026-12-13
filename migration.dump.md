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

## 1. Bring up the new machine

- Clone `git@github.com:frcusaca/admath.git` and check out `jia`, the working branch and the remote's default. The other branch on the remote, `copilot/fix-...`, is not ours; leave it alone.
- `git config user.name` "Hc Busy" and `git config user.email` the repository's noreply address, `22866129+frcusaca@users.noreply.github.com` (SECURITY.md SEC-006). Never a personal address.
- `make setup` (Python `.venv/`, `node_modules/`, `.tools/` with Quarto and TinyTeX, the explorer), then `make check`. It needs Chrome and the network: the site tests load KaTeX from jsDelivr.
- `make version` should print `v0.6.N`, with N one more than on the old machine for every commit since `939ebdc` (v0.6.25). If it prints `v0.6+unknown`, the clone is shallow; fetch the full history.
- Left behind on purpose, never pushed:
  - three local branches, `backup/pre-chapters-rewrite`, `backup/pre-email-rewrite` and `backup/pre-inputs-rewrite`. They are copies made before earlier rewrites of unpushed history, which removed private material from it. They must never reach the public remote.
  - `.claude/` (the old machine's Claude Code settings).
  - `.remember/` (plugin logs).
  - The user's private repositories, the CAeHius repository with The CAheius Matrix Problems and the private exam material behind scratch (193) and (196). The user moves those; nothing about them goes into this repository beyond what `AGENTS.md` and `docs/research/` already say.

## 2. Memories to recreate

The old session kept four memories outside the repository. Write each one into your own memory store (for Claude Code: one file per memory plus a line in `MEMORY.md`), in your own words if you like, then delete it here.

- **Profit-motive reminders** (feedback, user 2026-11-28). The user wants frequent reminders that the more of `inputs/` the course uses, the more money is given away for free, and wants to be asked often how the profit motive is being served. Everything in `inputs/` is under the CAehi.us Property License 1.0: all rights reserved except non-commercial research with citation. The user made those inputs at high cost. The course is under Prosperity 3.0 (code, docs) and CC BY-NC-SA 4.0 (lessons) "for now".
  - *How to apply:* when work draws on `inputs/`, say so and say roughly how much moves into the open course. At checkpoints (end of a package, before a push or a publish), ask about the plan: licensing, paid tiers, keeping the catalogs and FOE private, a commercial license for schools.
  - Ideas offered so far: exam-style versions (scratch (196)) as a paid tier; costly inputs kept in the private CAeHius repository, not in `inputs/`.
  - Remember that this repository is **public**: a push publishes `inputs/` too.
- **The CAheius Matrix Problems** (reference, user 2026-11-29). The user's problem collection lives in their private CAeHius repository, under `math/the_caheius_matrix_problems/`. This repository's catalog of it is `docs/research/2026-11-28-the-caheius-matrix-problems.md`. Only **chapters 1 to 3** (foundations, factorizations, special matrices) may be used, cited or discussed until the user says otherwise. Use ideas only, restated, never wording or numbers, and give no counts or names from beyond chapter 3. Never copy it into this repository, and never write its local path (it names the user's home folder).
- **Suggest version bumps** (feedback, user 2026-12-08). The major and minor numbers are the user's call, but the user wants them proposed at milestones: a minor bump when a convention switch lands or a module's bank and assignments are done, and 1.0 when Modules 0 to 5 with banks and assignments are ready for a school year. Never bump without the user's yes. How a bump is made: `AGENTS.md`, "The version number".
- **Subagent model choice** (feedback, user 2026-12-09: "switch to sonnet for all but module 5, keep opus for module 5 it requires more advanced thinking and interact with me as you need it"). Give subagents Sonnet for mechanical or well-specified work, and Opus only where a package needs advanced mathematical or teaching judgment, such as Module 5's rework. Such an Opus agent stops and reports proposals, so the main session can relay the user's decisions.

## 3. How the main session works

- **Small work inline, big work in subagents.** A subagent gets its own git worktree (Claude Code: `isolation: "worktree"`), starts with `git reset --hard <jia's commit>`, and links the main checkout's `.venv`, `node_modules` and `.tools` (see the worktree gotcha in `AGENTS.md`).
  - A brief names the scratch item, quotes the user's words, lists the files, and says the agent commits with its own model's trailers (Sonnet: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`, `Model: claude-sonnet-5-5`), never pushes, never touches `docs/`-internal or private material in lessons, and never kills processes it did not start.
- **Merging an agent's work:**
  1. Audit its commits: author and committer are the noreply address, the trailers are there, and no private email, home path or private material appears (`git diff | grep`).
  2. Cherry-pick them onto a temporary branch off `jia`.
  3. Run the full `make check`.
  4. `git merge --ff-only` into `jia`. History on `jia` stays linear, or the version's patch count drifts.
  5. Remove the worktree after `git cherry` shows nothing unmerged.
  - When an agent's commits only pass together (a book change whose guide key fails without the next commit), squash them with `git cherry-pick -n` and one commit.
- **One `make check` at a time.** Several worktrees running it at once collide (Chrome, ports). The old session serialized them with `flock <lockfile> make check > log 2>&1; echo "make exit=$?" >> log` and a lock file in its scratch folder.
- **Every commit:** after a passing `make check`, with the noreply address and the main session's own trailers (AGENTS.md rule 9), one concern each. The subject ends with the scratch id and thread, such as `(scratch (210), LA course)`.
- **The scratch list is the queue.**
  - The user often says "queue up" or "enqueue". That means: write the item with the user's words verbatim, and change nothing until the user asks ("that width adjustment is also a project to queue up, don't change yet").
  - When an item is done, move its text to the Log with a "Done" line naming the commits.
  - Offer choices with a recommended option first; the user often answers "(Recommended)".
- **Reports to the user:** short, what was done and verified, what waits on them, nothing pushed unless they said so. Remind them about the profit motive at checkpoints (section 2).

## 4. Where the work stands (2026-12-12)

- `jia` at `939ebdc` (v0.6.25) plus this file's commit. `make check` passed. This push (user, 2026-12-12) sends the 17 commits that were waiting, including the user's right-hand model in `inputs/2026/12/11/` and the still they later deleted (in commit `b9a2b4e`, removed again in `8d5d2e7`). Pushing settled the open question of scrubbing that still from the history: it is public now.
- No subagents running, no worktrees.
- Last done: (206), the user's 3D right-hand model in Part 0.1 with three.js vendored, and (210), unit vectors written $\mathbf{1}_{\mathbf{a}}$ (bold 1, the vector as subscript), with `check-latex` keeping hats out. Both are in the scratch Log.
- The user's own `make preview-watch` usually runs on port 7961. It is theirs: don't stop it, and don't take the port.

## 5. Waiting on the user

All of it is in `docs/todo/scratch.todo.md`: the decisions in "Decisions waiting for the user", the items under "Open items". Nothing below is to be built without the user's go.

- **(212)** The hand model's first view, from the (-x, +y, +z) octant facing the palm, and the PDF still drawn the same way.
  - The user's correction, verbatim: "that right handed, default starting view is "right handed rule, Point rule, 3d view should look from (-x,+y, +z) that's the octant where x takes on negative values."
  - Also to fix: in the still, "y (other fingers)" is cut off and "right thumb" overlaps the z axis. Ready to build once the user says go.
- **The hand model's axis colors.** The agent drew them ink-black like `right_hand_rule()`'s. The user's original had red, green and blue. Keep black or bring the colors back? Not answered yet.
- **(209)** A coin on a list's `index()`, `count()`, `sort()`, `reverse()` in Module 0's indexing section. Planned, waiting for a go.
- **(207), (208), (211), (213)** Queued only: slot-name lists in prose, sentences split across display math, a page almost twice as wide with a smaller, higher-contrast code font, and a "skip the setup" link.
- **Older open items** carried from before, all in the scratch list:
  - block back-to-back reuse in the assignments;
  - the sub-section-0 hint wording;
  - tighten the bank key's check cell;
  - Open in Colab links;
  - LICENSE wording ("analyse");
  - backups.

## 6. Learned the hard way, not yet in AGENTS.md

Move each one into `AGENTS.md`'s Gotchas (or the maintainer manual) if it still holds on this machine, then delete it here.

- **`pkill -f <pattern>` kills its own shell** when the pattern also appears in that shell's command line. Find the process id with `ps -eo pid,args | grep "[h]ttp.server 8765" | awk '{print $1}' | xargs -r kill` instead.
- **Never touch other projects' processes.** The old machine ran other people's jobs (a `make test` of another project, a jupyter-lab). Stop only what you started.
- **A network drop fails `test-site`** with "katex is not defined" (KaTeX comes from jsDelivr). Rerun `make test-site`, then `make check-clean`; it is not a code bug.
- **`quarto render --to pdf` run by hand** fails to load fonts with the system TeX. Put TinyTeX first: `PATH="$PWD/.tools/TinyTeX/bin/x86_64-linux:$PATH"`. The Makefile already does this.
- **Playwright's MCP browser** opens only files under the repository and blocks `file:` URLs. Serve the page with `python -m http.server` from `.playwright-mcp/` (ignored), look at it, then delete it.

## 7. Standing wishes of the user

Most are rules in `AGENTS.md`. These were said in conversation:

- **Private things stay private.**
  - The user's personal email: commits use only the noreply address.
  - Kids' data (FOE).
  - The CAheius Matrix Problems (section 2).
  - The exam material, ideas only.
  - Paths of the user's home folder never go into files here.
- **`docs/`, `inputs/` and this file are internal:** never quoted in or linked from student or teacher material.
- **Ask before pushing, publishing, changing remotes or licenses, or rewriting pushed history** (rule 6).
- **Network and power drops are common.** After one, check which background jobs died, resume or restart the subagents, and rerun what failed.
