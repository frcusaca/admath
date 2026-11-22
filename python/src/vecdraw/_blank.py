# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""The blank, ___, that exercises leave for your answer.

The setup cell puts it in your notebook under the name ___ (three
underscores). A cell that still has a blank in it does not crash: wherever
the blank shows up, it prints a reminder to fill it in.

There is only one blank. So `thing is BLANK` tells exactly whether
something is the blank.
"""

BLANK_MESSAGE = (
    "(This is an empty blank. Find the ___ in your code, delete it, "
    "and type your answer in its place.)"
)


class Blank:
    """The blank: it shows the reminder instead of a value."""

    def __repr__(self):
        return BLANK_MESSAGE

    def __str__(self):
        return BLANK_MESSAGE

    # Arithmetic with a blank, like ___ + 1 or 2 * ___, is still a blank.
    def _still_blank(self, other):
        return self

    __add__ = __radd__ = _still_blank
    __sub__ = __rsub__ = _still_blank
    __mul__ = __rmul__ = _still_blank
    __truediv__ = __rtruediv__ = _still_blank
    __pow__ = __rpow__ = _still_blank

    def __neg__(self):
        return self

    # Using a blank as a rule, like ___(3), is still a blank too.
    def __call__(self, *things):
        return self


BLANK = Blank()      # the one and only blank


def holds_blank(thing):
    """True if thing is the blank, or a list (or array) with a blank inside."""
    if thing is BLANK:
        return True
    if isinstance(thing, (list, tuple)):
        for part in thing:
            if holds_blank(part):
                return True
    if hasattr(thing, "dtype") and thing.dtype == object and thing.ndim > 0:
        for part in thing:              # an array that holds a blank is an array of objects
            if holds_blank(part):
                return True
    if hasattr(thing, "dtype") and thing.dtype == object and thing.ndim == 0:
        return holds_blank(thing.item())
    return False
