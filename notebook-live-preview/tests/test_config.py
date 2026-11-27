# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Reading the configuration (specification.md, R-CFG-*)."""
import pytest

from notebook_live_preview.config import ConfigError, from_table, load

BASE = {"stage": ".build/preview", "notebooks": ["*.ipynb"]}


def test_defaults_and_paths(tmp_path):
    config = from_table(dict(BASE), tmp_path)
    assert config.root == tmp_path.resolve()
    assert config.stage == tmp_path.resolve() / ".build" / "preview"
    assert config.work == tmp_path.resolve() / ".build" / "preview.work"
    assert config.copy == [] and config.poll == 1.0 and config.quarto == "quarto"


def test_root_is_relative_to_the_configuration_file(tmp_path):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "live.toml").write_text('root = ".."\nstage = "out"\nnotebooks = ["*.ipynb"]\n')
    config = load(tmp_path / "tools" / "live.toml")
    assert config.root == tmp_path.resolve()
    assert config.stage == tmp_path.resolve() / "out"


@pytest.mark.parametrize("missing", ["stage", "notebooks"])
def test_required_keys(tmp_path, missing):
    table = dict(BASE)
    del table[missing]
    with pytest.raises(ConfigError, match=missing):
        from_table(table, tmp_path)


def test_unknown_key_and_wrong_type(tmp_path):
    with pytest.raises(ConfigError, match="unknown"):
        from_table({**BASE, "stagee": "x"}, tmp_path)
    with pytest.raises(ConfigError, match="list"):
        from_table({**BASE, "copy": "*.qmd"}, tmp_path)
    with pytest.raises(ConfigError, match="at least one"):
        from_table({**BASE, "notebooks": []}, tmp_path)


def test_listing_keys(tmp_path):
    config = from_table(dict(BASE), tmp_path)
    assert config.listing_pages == [] and config.restage_neighbours is False
    config = from_table({**BASE, "listing_pages": ["index.qmd"], "restage_neighbours": True}, tmp_path)
    assert config.listing_pages == ["index.qmd"] and config.restage_neighbours is True
    with pytest.raises(ConfigError, match="bool"):
        from_table({**BASE, "restage_neighbours": "yes"}, tmp_path)


def test_poll_accepts_whole_numbers(tmp_path):
    assert from_table({**BASE, "poll": 2}, tmp_path).poll == 2.0


@pytest.mark.parametrize("stage", [".", "..", "../.."])
def test_stage_never_holds_the_project(tmp_path, stage):
    (tmp_path / "a" / "b").mkdir(parents=True)
    with pytest.raises(ConfigError, match="contain the project"):
        from_table({**BASE, "stage": stage}, tmp_path / "a" / "b")


def test_variant_overrides_top_level_keys(tmp_path):
    table = {**BASE, "preview_args": [], "variant": {"teacher": {"stage": "t", "preview_args": ["--profile", "teacher"]}}}
    plain = from_table(table, tmp_path)
    teacher = from_table(table, tmp_path, "teacher")
    assert plain.stage.name == "preview" and plain.preview_args == []
    assert teacher.stage.name == "t" and teacher.preview_args == ["--profile", "teacher"]
    assert teacher.notebooks == ["*.ipynb"]


def test_unknown_variant_and_variant_root(tmp_path):
    with pytest.raises(ConfigError, match="no \\[variant.x\\]"):
        from_table(dict(BASE), tmp_path, "x")
    with pytest.raises(ConfigError, match="root"):
        from_table({**BASE, "variant": {"x": {"root": ".."}}}, tmp_path, "x")


def test_fingerprint_follows_what_decides_the_stage(tmp_path):
    one = from_table(dict(BASE), tmp_path)
    same = from_table({**BASE, "poll": 5, "quarto": "other"}, tmp_path)
    other = from_table({**BASE, "execute": ["run", "{source}"]}, tmp_path)
    assert one.fingerprint() == same.fingerprint()
    assert one.fingerprint() != other.fingerprint()
