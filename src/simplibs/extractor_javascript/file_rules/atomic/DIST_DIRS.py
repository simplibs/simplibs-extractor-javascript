from typing import Final
from simplibs.path.rules import AnyParentNameIs
from simplibs.rules import IsIn, Rule
# Outers
from ...constants import JS_DIST_DIR_NAMES


DIST_DIRS: Final[Rule] = AnyParentNameIs(IsIn(JS_DIST_DIR_NAMES))
"""The file lies inside a `dist` folder."""


_DESIGN_NOTES = """
# DIST_DIRS — The `dist` Folder

## Purpose
The part of `OUTPUT_DIRS` that `JS_BASE` leaves out.
"""
