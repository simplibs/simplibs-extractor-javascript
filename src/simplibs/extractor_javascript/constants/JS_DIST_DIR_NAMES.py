from typing import Final


JS_DIST_DIR_NAMES: Final[tuple[str, ...]] = ("dist",)
"""Names of folders that hold only bundled output, left out by every profile."""


_DESIGN_NOTES = """
# JS_DIST_DIR_NAMES — Bundles Nobody Reads

## Purpose
`build` and `out` may hold sources, `dist` does not: only it is dropped by `JS_BASE`.
"""
