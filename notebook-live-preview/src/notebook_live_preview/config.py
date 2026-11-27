# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Read the configuration file (TOML) into a Config.

A configuration names the project root, the stage folder, and three kinds of
watched files (globs relative to the root):

    notebooks   executed, and the executed copy is staged
    copy        staged as they are
    rerun_all   not staged; a change re-executes every notebook (a library
                the notebooks import, for example)

Two keys deal with the *listing* (which notebooks there are, and their
titles): `listing_pages`, copied pages that list the notebooks and are
refreshed when it changes, and `restage_neighbours`, which re-executes the
notebooks next to a change (for previous / next links).

A `[variant.NAME]` table overrides top-level keys when `--variant NAME` is
given (for example a second Quarto profile with its own stage folder).
See ../../README.md for every key.
"""
import hashlib
import json
import tomllib
from dataclasses import dataclass, field
from pathlib import Path


class ConfigError(Exception):
    """The configuration is missing a key, has a wrong type, or is unsafe."""


# key -> (type, default). None as default means "required".
KEYS = {
    "root": (str, "."),
    "stage": (str, None),
    "notebooks": (list, None),
    "copy": (list, []),
    "rerun_all": (list, []),
    "skip": (list, []),
    "listing_pages": (list, []),
    "restage_neighbours": (bool, False),
    "require": (dict, {}),
    "execute": (list, []),
    "kernel_unset": (list, []),
    "kernel_set": (dict, {}),
    "quarto": (str, "quarto"),
    "preview_args": (list, []),
    "poll": (float, 1.0),
}


@dataclass
class Config:
    root: Path
    stage: Path
    notebooks: list
    copy: list = field(default_factory=list)
    rerun_all: list = field(default_factory=list)
    skip: list = field(default_factory=list)
    listing_pages: list = field(default_factory=list)
    restage_neighbours: bool = False
    require: dict = field(default_factory=dict)
    execute: list = field(default_factory=list)
    kernel_unset: list = field(default_factory=list)
    kernel_set: dict = field(default_factory=dict)
    quarto: str = "quarto"
    preview_args: list = field(default_factory=list)
    poll: float = 1.0

    @property
    def work(self):
        """Our own folder next to the stage: state file and temporary files.

        It sits beside the stage, not inside it, so that Quarto never sees
        half-written files.
        """
        return self.stage.with_name(self.stage.name + ".work")

    def fingerprint(self):
        """Changes when anything that decides the staged content changes."""
        parts = {
            "notebooks": self.notebooks, "copy": self.copy, "rerun_all": self.rerun_all,
            "skip": self.skip, "execute": self.execute,
            "kernel_unset": self.kernel_unset, "kernel_set": self.kernel_set,
        }
        return hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()


def merge(table, variant):
    """The top-level keys, with the variant's keys on top."""
    values = {k: v for k, v in table.items() if k != "variant"}
    if variant is None:
        return values
    variants = table.get("variant", {})
    if variant not in variants:
        known = ", ".join(sorted(variants)) or "none"
        raise ConfigError(f"no [variant.{variant}] in the configuration (known: {known})")
    if "root" in variants[variant]:
        raise ConfigError("a variant cannot change `root`")
    values.update(variants[variant])
    return values


def from_table(table, base_dir, variant=None):
    """Build a Config from a parsed TOML table. Paths are relative to base_dir."""
    values = merge(table, variant)
    unknown = sorted(set(values) - set(KEYS))
    if unknown:
        raise ConfigError(f"unknown key(s): {', '.join(unknown)}")
    checked = {}
    for key, (kind, default) in KEYS.items():
        if key not in values:
            if default is None:
                raise ConfigError(f"missing required key `{key}`")
            checked[key] = default
            continue
        value = values[key]
        if kind is float and isinstance(value, int):
            value = float(value)
        if not isinstance(value, kind):
            raise ConfigError(f"`{key}` must be a {kind.__name__}")
        checked[key] = value
    if not checked["notebooks"]:
        raise ConfigError("`notebooks` needs at least one glob")
    root = (Path(base_dir) / checked.pop("root")).resolve()
    stage = (root / checked.pop("stage")).resolve()
    check_stage(root, stage)
    return Config(root=root, stage=stage, **checked)


def check_stage(root, stage):
    """The stage must never be the project itself or hold it: we write and delete there."""
    if stage == root or stage in root.parents:
        raise ConfigError(f"the stage {stage} would contain the project; pick a folder of its own")


def load(path, variant=None):
    path = Path(path)
    try:
        table = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as err:
        raise ConfigError(f"{path}: {err}") from None
    return from_table(table, path.parent, variant)
