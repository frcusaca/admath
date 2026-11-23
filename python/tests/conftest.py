# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")   # no windows during tests

# Test the code next to these tests (src/vecdraw, src/plot_tool), even when the
# environment has another checkout installed, as a git worktree sharing .venv does.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
