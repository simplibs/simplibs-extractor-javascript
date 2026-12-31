from collections.abc import Callable
# Inners
from .JsFound import JsFound


def skip_jsx_children(
    text: str,
    position: int,
    name: str,
    found: JsFound,
    scan_code: Callable[..., int],
    skip_element: Callable[..., int],
) -> int:
    """Read what stands between an opening tag and its closing tag.

    Args:
        text: The source.
        position: The offset just after the opening tag.
        name: The name the closing tag has to carry; empty for a fragment.
        found: Filled with the text chunks and with what `{...}` and child elements hold.
        scan_code: The walk through code, used for `{...}`.
        skip_element: Used for a child element.

    Returns:
        The offset just after the closing tag; `-1` if it cannot be reached.
    """
    length = len(text)
    chunk = position

    while 0 <= position < length:
        character = text[position]
        if character not in "<{}>":
            position += 1
            continue

        # 1. A bare `>` or `}` cannot stand in JSX text
        if character in "}>":
            break

        # 2. The text before this point is a literal
        if position > chunk:
            found.literals.append((chunk, position))

        # 3. An expression, the closing tag, or a child element
        if character == "{":
            position = scan_code(text, position + 1, found, in_braces=True)
        elif text.startswith("</", position):
            end = text.find(">", position)
            return end + 1 if end != -1 and text[position + 2:end].strip() == name else -1
        else:
            position = skip_element(text, position, found, scan_code)
        chunk = position

    return -1


_DESIGN_NOTES = """
# skip_jsx_children — Text, Expressions, Elements

## Purpose
Text is recorded as literals, so `//`, quotes or an `import` line in it mean nothing.
"""
