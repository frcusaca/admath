# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The built-in executor: run one notebook, save the executed copy elsewhere.

    python execute.py [--unset NAME]... [--set NAME=VALUE]... SOURCE OUT_DIR

Writes OUT_DIR/<name of SOURCE>; never writes SOURCE. The kernel runs in the
source's folder, as Jupyter would, with this process's environment minus the
--unset names plus the --set ones. Exits 1 if a cell raises an error.

Used when the configuration has no `execute` command. Needs nbclient and
nbformat (any Jupyter install has them); the rest of the tool does not.
Run as a script, by path, so it needs no installed package.
"""
import argparse
import os
import sys
from pathlib import Path


def kernel_environment(environ, unset, assignments):
    """A copy of environ without the unset names and with NAME=VALUE assignments."""
    env = dict(environ)
    for name in unset:
        env.pop(name, None)
    for item in assignments:
        name, sep, value = item.partition("=")
        if not sep or not name:
            raise SystemExit(f"--set needs NAME=VALUE, got {item!r}")
        env[name] = value
    return env


def main(argv=None):
    parser = argparse.ArgumentParser(description="Execute one notebook into another folder.")
    parser.add_argument("--unset", action="append", default=[], metavar="NAME")
    parser.add_argument("--set", action="append", default=[], metavar="NAME=VALUE", dest="assign")
    parser.add_argument("--timeout", type=int, default=600, help="seconds per cell (default 600)")
    parser.add_argument("source", type=Path)
    parser.add_argument("out_dir", type=Path)
    args = parser.parse_args(argv)
    source = args.source.resolve()
    target = (args.out_dir / source.name).resolve()
    if target == source:
        raise SystemExit("refusing to write the executed notebook over its source")

    import nbformat
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError

    nb = nbformat.read(source, as_version=4)
    client = NotebookClient(nb, timeout=args.timeout, resources={"metadata": {"path": str(source.parent)}})
    try:
        client.execute(env=kernel_environment(os.environ, args.unset, args.assign))
    except CellExecutionError as err:
        print("\n".join(str(err).splitlines()[:40]), file=sys.stderr)
        return 1
    nbformat.write(nb, str(target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
