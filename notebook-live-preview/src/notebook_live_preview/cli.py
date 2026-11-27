# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Command line: stage, start `quarto preview` on the stage, then keep it fresh.

    python -m notebook_live_preview --config FILE [--variant NAME] [--once]
                                    [--quarto PATH] [-- ARGS FOR QUARTO PREVIEW]

The loop, once a second (`poll`):
1. scan the sources (content hashes);
2. if the scan differs from the last one, wait one more poll (an editor or
   an agent may still be writing);
3. otherwise compare it with what the stage was built from, and carry out
   the plan: copy files, execute changed notebooks, remove deleted ones, and
   when the list of notebooks or a title changed, refresh the pages that list
   them (`listing_pages`) and re-execute the neighbours (`restage_neighbours`).
Quarto's preview notices each replaced file, re-renders it and reloads the
browser (design.md, experiment C). It does not notice files replaced while
its first render runs, before it starts watching (design.md, experiment E):
those files are touched again once it prints "Watching files for changes".
"""
import argparse
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

from .changes import Scanner, plan
from .config import ConfigError, load
from .stage import Stage


def log(message):
    print(f"live-preview: {message}", flush=True)


def summary(actions):
    counts = {}
    for action in actions:
        counts[action.do] = counts.get(action.do, 0) + 1
    if not counts:
        return "the stage is up to date"
    return ", ".join(f"{n} to {do}" for do, n in sorted(counts.items()))


def quarto_command(config, extra):
    """The `quarto preview` command line; a quarto path with a "/" is relative to the root."""
    quarto = config.quarto
    if "/" in quarto:
        quarto = str((config.root / quarto).resolve())
    elif shutil.which(quarto) is None:
        raise SystemExit(f"cannot find `{quarto}` on PATH; set `quarto` in the configuration or pass --quarto")
    return [quarto, "preview", *config.preview_args, *extra]


READY = "Watching files for changes"   # what quarto preview prints once it watches
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def is_ready_line(line):
    return READY in ANSI.sub("", line)


def start_preview(config, extra):
    """Start quarto preview; returns (process, event set once it watches files)."""
    command = quarto_command(config, extra)
    log(f"starting {' '.join(command[1:])} in {config.stage}")
    # its own process group, so that stopping it also stops the server it starts
    process = subprocess.Popen(
        command, cwd=config.stage, start_new_session=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace",
    )
    ready = threading.Event()

    def echo():
        for line in process.stdout:
            print(line, end="", flush=True)
            if is_ready_line(line):
                ready.set()

    threading.Thread(target=echo, daemon=True).start()
    return process, ready


def plan_for(config, stage, snapshot):
    return plan(stage.built, snapshot, config.listing_pages, config.restage_neighbours)


def touch_missed(stage, ready, started):
    """Once quarto watches, touch what was staged before, so it renders those again."""
    if stage.recent is None:
        return
    if not ready.is_set():
        if time.time() - started > 120 and not stage.warned:
            log(f"quarto preview has not printed {READY!r} yet; pages staged before it does may be stale")
            stage.warned = True
        return
    for path in stage.recent:
        if path.exists():
            os.utime(path)
    if stage.recent:
        log(f"touched {len(stage.recent)} file(s) staged while quarto preview was starting")
    stage.recent = None


def stop(process):
    """Stop the whole process group: quarto is a shell script that starts the server."""
    if process is None:
        return
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        return          # the group is gone already
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass


def parse(argv):
    parser = argparse.ArgumentParser(
        prog="notebook_live_preview",
        description="A live Quarto preview of a project whose notebooks stay output-free.",
    )
    parser.add_argument("--config", required=True, type=Path, help="the TOML configuration file")
    parser.add_argument("--variant", help="apply the [variant.NAME] table of the configuration")
    parser.add_argument("--quarto", help="the quarto executable (overrides the configuration)")
    parser.add_argument("--once", action="store_true", help="bring the stage up to date, then exit (no preview)")
    parser.add_argument("extra", nargs="*", help="after --: arguments for `quarto preview` (e.g. --port 4444)")
    return parser.parse_args(argv)


def stop_on_signal(number, frame):
    """SIGTERM and SIGHUP end the tool like Ctrl-C does, so quarto is stopped too
    (it runs in its own process group and would outlive us)."""
    raise KeyboardInterrupt


def main(argv=None):
    args = parse(sys.argv[1:] if argv is None else argv)
    signal.signal(signal.SIGTERM, stop_on_signal)
    signal.signal(signal.SIGHUP, stop_on_signal)
    try:
        config = load(args.config, args.variant)
    except ConfigError as err:
        raise SystemExit(f"{args.config}: {err}") from None
    if args.quarto:
        config.quarto = args.quarto
    stage = Stage(config, log)
    stage.open()
    scanner = Scanner(config)
    snapshot = scanner.scan()
    actions = plan_for(config, stage, snapshot)
    log(f"stage {config.stage}: {summary(actions)}")

    if args.once:
        stage.apply(actions, snapshot)
        log("done")
        return 0

    process = None
    try:
        # Start the preview at once: quick actions first, and the source with a
        # "still being executed" note for each notebook that has no staged copy yet.
        # Refreshes come after the executions: the pages they render read the stage.
        quick = [a for a in actions if a.do in ("copy", "remove")]
        slow = [a for a in actions if a.do not in ("copy", "remove")]
        stage.apply(quick, snapshot, finished=not slow)
        for action in slow:
            if action.do == "execute":
                stage.placeholder(action.path)
        stage.recent = []                # what quarto may miss while it starts
        process, ready = start_preview(config, args.extra)
        started = time.time()
        if slow:
            stage.apply(slow, snapshot)
            log("all notebooks staged; watching for changes")
        previous = snapshot
        while process.poll() is None:
            time.sleep(config.poll)
            touch_missed(stage, ready, started)
            current = scanner.scan()
            if current != previous:
                previous = current      # still changing? look again next time
                continue
            actions = plan_for(config, stage, current)
            if actions:
                log(summary(actions))
                stage.apply(actions, current)
                log("watching for changes")
        log(f"quarto preview exited (code {process.returncode})")
        return process.returncode
    except KeyboardInterrupt:
        log("stopping")
        return 130
    finally:
        stop(process)
