<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Licenses

Copyright © 2026-present CAehi.us.

This repository holds three kinds of work under three licenses. Every file names
its license in an `SPDX-License-Identifier` line near the top (notebooks: in
their metadata and last cell; `package.json`: in its `license` field).

## Course content: CC BY-NC-SA 4.0

The lessons, the teacher guides and the website pages (`notebooks/`, `*.qmd`),
including the code cells inside the notebooks, are licensed under the
**Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International**
license: [`LICENSES/CC-BY-NC-SA-4.0.txt`](LICENSES/CC-BY-NC-SA-4.0.txt),
<https://creativecommons.org/licenses/by-nc-sa/4.0/>.

In short: you may share and adapt the material for noncommercial purposes if
you credit CAehi.us, link to the license, say what you changed, and share your
adaptations under the same license.

## Software: Prosperity Public License 3.0.0

Everything else (the `vecdraw` and `plot_tool` libraries in `python/`, the Angle Explorer in
`explorer/`, the tools, the build configuration and the documentation) is
licensed under **The Prosperity Public License 3.0.0**:
[`LICENSES/LicenseRef-Prosperity-3.0.0.md`](LICENSES/LicenseRef-Prosperity-3.0.0.md),
<https://prosperitylicense.com/versions/3.0.0>.

In short: free for noncommercial use, including by any educational institution
or charity, and a thirty-day trial for commercial use. For a commercial
license, contact CAehi.us.

## Research inputs: CAehi.us Property License 1.0

Everything under `inputs/`, the user's research inputs (notes, research,
tables, scripts and PDFs), is
licensed under the **CAehi.us Property License 1.0**:
[`LICENSES/LicenseRef-CAehi-Property-1.0.md`](LICENSES/LicenseRef-CAehi-Property-1.0.md).

In short: all rights reserved, except non-commercial scientific research,
with citation; no teaching, commercial or AI-training use without a written
license from CAehi.us. Problems quoted or adapted from other sources remain
their authors'; each is credited in its source line, and their own terms apply.

## The assumed-knowledge list: CAehi.us Property License 1.0

`docs/assumed-knowledge/`, the numbered list of the math the course assumes
(alpha quality), is licensed under the same **CAehi.us Property License 1.0**,
the course's most restrictive (user, 2026-12-14), not Prosperity 3.0.

## Third-party material

The Angle Explorer bundles two fonts under the SIL Open Font License 1.1; see
[`explorer/THIRD_PARTY_NOTICES.md`](explorer/THIRD_PARTY_NOTICES.md).

`plot_tool` uses [plotly](https://plotly.com/python/) (MIT license, Copyright
Plotly, Inc.) as an installed dependency; none of its code is copied into this
repository. Executed notebooks and the rendered website carry plotly.js inside
the output of their first turnable picture, under plotly.js's own header,
which names its MIT license.

`plot_tool` ships [three.js](https://threejs.org) r128 (MIT license, Copyright
2010-2021 three.js authors) whole, as `python/src/plot_tool/static/three.min.js`,
from the npm package `three` 0.128.0; its license text is in
[`python/src/plot_tool/static/THIRD_PARTY_NOTICES.md`](python/src/plot_tool/static/THIRD_PARTY_NOTICES.md).
Executed notebooks and the rendered website carry it inside the page of each
right-hand-rule model, under its own header, which names its MIT license.

The lessons use [tqdm](https://github.com/tqdm/tqdm) (MPL 2.0 and MIT
licenses) as an installed dependency for progress bars; none of its code is
copied into this repository.

These summaries are not the licenses; the license texts are.
