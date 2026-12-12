# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The three.js that plot_tool ships is exactly the npm package we pin."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHIPPED = ROOT / "python" / "src" / "plot_tool" / "static" / "three.min.js"
NPM = ROOT / "node_modules" / "three" / "build" / "three.min.js"


def test_three_is_pinned_to_an_exact_version():
    package = json.loads((ROOT / "package.json").read_text())
    assert package["devDependencies"]["three"] == "0.128.0"      # r128, no ^ and no ~


def test_the_shipped_three_js_is_the_pinned_npm_build():
    assert NPM.is_file(), "run `make setup` (npm install) first: node_modules/three is missing"
    assert SHIPPED.read_bytes() == NPM.read_bytes()


def test_the_shipped_three_js_keeps_its_license_line_and_has_a_notice_next_to_it():
    assert "SPDX-License-Identifier: MIT" in SHIPPED.read_text(encoding="utf-8")[:300]
    notice = (SHIPPED.parent / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    assert "three.js authors" in notice and "Permission is hereby granted" in notice


def test_the_shipped_three_js_cannot_end_a_script_tag_early():
    assert "</script" not in SHIPPED.read_text(encoding="utf-8").lower()
