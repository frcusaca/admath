<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# notebook-live-preview: design (2026-11-22)

First the experiments with Quarto that decided the design, then the design
itself. Requirements are in `specification.md`.

## 1. Experiments (Quarto 1.11.9, 2026-11-22)

All on a throwaway website (one `index.qmd`, one `nb.ipynb` whose code cell
prints `OUTPUT-MARKER 42`, a `pre-render` script that logs its environment),
never on the course's notebooks. Reload messages were read by connecting to
the preview's websocket (`ws://host/<page>/`, as `quarto-preview.js` does).

### A. Does `quarto preview --execute` write outputs into the source `.ipynb`?

**Yes.** `quarto preview --render html --execute` wrote the executed outputs
into `nb.ipynb`. `quarto render` with `execute: enabled: true` does the same.
The reason is in Quarto's Jupyter engine: for a `.qmd` the execution target is
a transient `<name>.quarto_ipynb`, but for an `.ipynb` it is the file itself
(`target: { source: file, input: file, data: { transient: false } }` in
`quarto.js`), and `share/jupyter/notebook.py` ends execution with
`nb_write(client.nb, input)`. Without `--execute`, an `.ipynb` is rendered as
it is: no outputs.

### B. Do `project: pre-render:` scripts run during `quarto preview`?

**Yes, both times.** On the first render with `QUARTO_PROJECT_RENDER_ALL=1`
and every input in `QUARTO_PROJECT_INPUT_FILES`; on each re-render after a
file change with only the changed file in `QUARTO_PROJECT_INPUT_FILES`. They
run in the project folder, before Quarto reads the input, but they cannot
point Quarto at a different file. So a pre-render script could execute a
changed notebook *into* the folder Quarto previews, which is the source folder:
no help. It would help only in a staged copy, where we don't need it.

### C. Does `quarto preview` reload when a staged `.ipynb` is replaced by a script?

**Yes.** Replacing `nb.ipynb` by a rename (`mv`) gave `render:start`,
`render:stop:true` and `reload/nb.html` on the page's websocket within about
1 s, and the page showed the new content. A change to another page
(`index.qmd`) is re-rendered too, though the browser on `nb.html` is not
reloaded. A plain `touch` also triggers a re-render. After a restart, the
preview first re-renders inputs that changed while it was stopped
("Preparing to preview ... [1/1] nb.ipynb").

### D. Does a Quarto option already solve it?

**No.**

| Option | Result |
| --- | --- |
| `execute: freeze: auto` | executes once and writes outputs into the source (tested) |
| `execute: cache: true` | needs `jupyter-cache` (not installed); `notebook.py` writes the notebook back on a cache hit and after executing too (read in the code) |
| `--output-dir` elsewhere | outputs still written into the source (tested) |
| `keep-ipynb` | applies to `.qmd` (keeps the transient notebook); no effect on `.ipynb` |
| `--no-execute`, default | no outputs at all |
| converting to `.qmd` (`quarto convert`) | would execute through a transient file, but changes the source format; not wanted |

So the staged copy stays, and the gap upstream is narrow: "execute an
`.ipynb` through a transient copy, like a `.qmd`". Drafted in
`upstream-quarto-request.md`.

### E. Found while building: files replaced during the first render are missed

Starting `quarto preview` at once and replacing staged notebooks while its
first full render ran left one page showing the unexecuted placeholder: the
file was replaced after Quarto had rendered it but before it printed
"Watching files for changes". Fetching the page did not re-render it;
touching the file did. Hence R-PREV-3: the tool reads the preview's output,
and once that line appears it touches every file it staged since starting
the preview.

## 2. Design

```
sources (root)                 the tool (one process)                 quarto preview (child)
notebooks/*.ipynb  ─┐   scan every second, content hashes
*.qmd, _quarto.yml ─┼─▶ settled? plan(state, scan) ──▶ copy / execute ──▶ <stage>/...  ──▶ re-render, reload
python/src/** ──────┘   (rerun_all: execute all)       into <stage>.work/tmp,
                                                       then os.replace
```

### Modules (`src/notebook_live_preview/`)

| Module | Job | Pure? |
| --- | --- | --- |
| `config.py` | TOML into a `Config`; variants; key and type checks; stage safety; a fingerprint of the keys that decide the staged content | yes, except `load` |
| `changes.py` | `Scanner` (glob, hash with a size-and-time cache); `plan(old, new)`; `staged_path` | all but `Scanner` |
| `stage.py` | `Stage`: open (checks, state), copy, remove, execute, placeholder, notes, `state.json` | no |
| `execute.py` | the built-in executor (nbclient), run as a script by path | no |
| `cli.py` | arguments, the first build, starting and stopping `quarto preview`, the loop, the touch after "Watching files" | no |

### Data

- **Snapshot**: `{"notebooks": {rel: sha256}, "copy": {...}, "rerun_all": {...}}`.
- **State** (`<stage>.work/state.json`): the configuration fingerprint and the
  snapshot the stage was built from. Updated after every action, so an
  interrupted run loses at most the action in progress. `rerun_all` hashes are
  recorded only when a whole plan finished, so an interrupted "execute all"
  is redone.
- **Plan**: a list of `Action(do, path, why)`: copies and removals first, then
  executions in path order, each notebook once.

### The loop

1. `open`: refuse a foreign non-empty stage; check `require`; load the state;
   if the fingerprint differs, empty the stage (keeping `.quarto/`).
2. Scan; plan against the state; do the quick actions; stage a placeholder
   (source plus a "still being executed" note) for each notebook with no
   staged copy; start `quarto preview` in the stage; execute the rest.
3. Every `poll` seconds: scan; if it differs from the previous scan, wait for
   the next one; else plan against the state and carry it out.
4. On Ctrl-C, SIGTERM or SIGHUP: stop the preview's process group.

### Executing one notebook

`execute` is a command template. It runs with the root as working folder and
must write `{out_dir}/{name}` (a fresh folder in `<stage>.work/`); the tool
then renames it into the stage. A non-zero exit or a missing or invalid
result is a failure: the result (if any) or the source is staged with a note
after its first cell. Output is passed through and its last 40 lines kept for
the note.

The course's command is `tools/stage_site.py --notebook SRC --into DIR`. It
runs `run_notebooks.py` on the one notebook (kernel without `MPLBACKEND`, with
`VECDRAW_ALWAYS_RUN=1`, the teacher guides' "Check the key") and then the
same site rewrites as `make stage` (`<<`/`>>` links to `.html` pages, hover
hints to footnotes), through one shared function, `rewrite_for_site`.

### Why these choices

- **Polling, not events.** No watcher is installed (no entr, watchexec,
  inotifywait), the standard library has none, and a scan of about 30 files a
  second costs nothing measurable. `watchfiles` (MIT) is the candidate if
  that changes (R-WATCH-5).
- **Hashes, not times.** Agents and `make strip` rewrite files without
  changing them; editors save in several steps (R-WATCH-2, R-WATCH-3).
- **One execution at a time.** Simple, and the course's notebooks take 4 to
  10 s each. Parallel runs are a later option.
- **A command, not a plug-in API.** The project keeps its own runner and
  rewrites in its own code; the tool stays generic and dependency-free.
- **Rename into place.** Quarto watches the stage; it must never see half a
  notebook (R-STAGE-1).

### Known limits

- The `<<`/`>>` strip of a notebook names its neighbours' titles. A changed
  title updates the neighbours' strips only when they are executed again.
- A notebook being executed is not interrupted when it changes again (R-EXEC-5).
- A failed notebook's note-carrying copy skips the course's site rewrites
  (it is the source plus a note), so its `<<`/`>>` links point at Colab.
- Edits to `explorer/src/` need `make explorer` first; the built page is
  then copied (it is in `copy`), and the Python copy of the explorer is in
  `rerun_all`.

## 3. Manual test (2026-11-22)

On a copy of the repository in the scratch folder: `make preview-watch
ARGS="--no-browser --port 4721"`. First start: 9 files copied, 5 notebooks
executed (31 s in all), "touched 5 file(s)" once Quarto watched; every page
had its outputs. Editing Module 1's title: executed in 4.4 s, the page's
websocket got `reload/notebooks/01_...html` 9 s after the save, and the page
showed the new title. A `raise ValueError` in Module 3: `FAILED ... staged
with a note`, and the page showed the note and the error. SIGTERM to the tool
stopped Quarto. `git status` showed no change to any notebook.
