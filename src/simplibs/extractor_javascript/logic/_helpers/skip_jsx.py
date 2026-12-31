from collections.abc import Callable
# Outers
from ...constants import JS_JSX_NAME_PATTERN
# Inners
from .JsFound import JsFound
from .skip_jsx_children import skip_jsx_children
from .skip_jsx_tag import skip_jsx_tag
from .skip_type_arguments import skip_type_arguments


def skip_jsx(text: str, start: int, found: JsFound, scan_code: Callable[..., int]) -> int:
    """Read a whole JSX element (or fragment) that starts at a `<`.

    The text between the tags and the attribute strings are literals: `//`, `/*`, quotes and
    backticks in them mean nothing. Only `{...}` and the tags themselves can hold comments.

    Args:
        text: The source.
        start: The offset of the `<`.
        found: Filled with what the element holds; untouched if there is no element.
        scan_code: The walk through code, used for `{...}`.

    Returns:
        The offset just after the element; `-1` if this is not a complete element
        (a comparison, a TypeScript generic...).
    """
    if start in found.failed:
        return -1
    attempt = found.attempt()

    # 1. The name; a fragment `<>` has none
    name_match = JS_JSX_NAME_PATTERN.match(text, start + 1)
    name = name_match.group() if name_match else ""
    position = start + 1 + len(name)
    closed = False
    if not name and not text.startswith(">", position):
        position = -1

    # 2. The rest of the opening tag
    else:
        if name and text.startswith("<", position):
            position = skip_type_arguments(text, position)
        position, closed = skip_jsx_tag(text, position, attempt, scan_code, skip_jsx)

    # 3. The children; without a closing tag ahead there is no element (the cheap way out for generics)
    if position != -1 and not closed:
        if text.find("</" + name, position) == -1:
            position = -1
        else:
            position = skip_jsx_children(text, position, name, attempt, scan_code, skip_jsx)

    # 4. What was found counts only if the whole element could be read
    if position == -1:
        found.failed.add(start)
    else:
        found.keep(attempt)
    return position


_DESIGN_NOTES = """
# skip_jsx — JSX Text Is Not Code

## Purpose
Without it `<p>src/*.js</p>` opens a block comment and the code after it is lost.

## When It Gives Up
Anything it cannot read as a complete element is left to `scan_code` as ordinary code.

## Why the Callables
`scan_code` and `skip_jsx` are passed down, so the files call each other without a circle of imports.
"""
