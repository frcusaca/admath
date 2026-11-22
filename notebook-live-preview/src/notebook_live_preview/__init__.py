# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""notebook-live-preview: a live Quarto preview for projects whose notebooks stay output-free.

The sources are never executed in place. The tool keeps an executed copy of
the project in a stage folder, re-executes only the notebooks that change,
and runs `quarto preview` on that copy. See ../../README.md.
"""
