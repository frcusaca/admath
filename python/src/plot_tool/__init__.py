# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""
plot_tool - pictures you can turn with the mouse, for the Linear Algebra Circle course.

vecdraw is the small drawing library you read and change. plot_tool is different:
it holds a few ready-made pictures, each built for one place in the lessons.
Each picture lives in a module named after the place it is used:

    plot_tool.module0.part1    which_way_is_up: the same list [3, 2, 4] in two 3D worlds
    plot_tool.module1.part5    robot_picture: what the searching robot has checked so far
    plot_tool.module3.part5    supply_sheet: the supply robot's sheet and the explorers' lines

Every picture comes back as one value. Show it by putting it last in a cell.
In Jupyter, Colab and on the course website you can turn it with the mouse
(it is drawn by plotly, in the browser). In a PDF, which cannot turn anything,
the same picture appears as a still image (drawn by matplotlib).
"""
