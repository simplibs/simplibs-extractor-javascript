from typing import Final


_TOOLS = ("next", "tailwind", "postcss", "vite", "vitest", "webpack", "rollup", "babel", "jest", "eslint", "prettier")
_SUFFIXES = ("js", "ts", "mjs", "cjs", "mts", "cts")

JS_CONFIG_NAMES: Final[tuple[str, ...]] = (
    "package.json",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "tsconfig.json",
    ".eslintrc.js",
    ".prettierrc",
    *(f"{tool}.config.{suffix}" for tool in _TOOLS for suffix in _SUFFIXES),
    *(f"{tool}.setup.{suffix}" for tool in ("jest", "vitest") for suffix in _SUFFIXES),
)
"""File names of JavaScript and TypeScript project configuration."""


_DESIGN_NOTES = """
# JS_CONFIG_NAMES — Tooling, Not Components

## Purpose
Used by `JS_CONFIG`. Build, lint and test tool settings.

## The Dot Files
`.eslintrc.js` and `.prettierrc` start with a dot, so `build_js_base()` already
leaves them out; they are named here so the strict exclusion is complete for
a profile with an own, wider `include`.
"""
