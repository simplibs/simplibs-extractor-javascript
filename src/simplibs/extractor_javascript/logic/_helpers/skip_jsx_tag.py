from collections.abc import Callable
# Outers
from ...constants import JS_JSX_NAME_PATTERN
# Inners
from .JsFound import JsFound
from .read_comment import read_comment


def skip_jsx_tag(
    text: str,
    position: int,
    found: JsFound,
    scan_code: Callable[..., int],
    skip_element: Callable[..., int],
) -> tuple[int, bool]:
    """Read the rest of an opening tag: its attributes, up to `>` or `/>`.

    Args:
        text: The source.
        position: The offset just after the name of the tag.
        found: Filled with what the attributes hold.
        scan_code: The walk through code, used for `{...}`.
        skip_element: Used for an element given as an attribute value.

    Returns:
        The offset after the tag (`-1` if this is not a tag) and whether the tag closes itself.
    """
    length = len(text)

    while 0 <= position < length:
        character = text[position]

        # 1. The end of the tag
        if character == ">":
            return position + 1, False
        if text.startswith("/>", position):
            return position + 2, True

        # 2. Blanks, comments and strings
        if character in " \t\r\n=":
            position += 1
        elif text.startswith(("//", "/*"), position):
            position = read_comment(text, position, found)
        elif character in "'\"":
            close = text.find(character, position + 1)
            if close == -1:
                break
            found.literals.append((position, close + 1))
            position = close + 1

        # 3. An expression, an element, or the name of an attribute
        elif character == "{":
            position = scan_code(text, position + 1, found, in_braces=True)
        elif character == "<":
            position = skip_element(text, position, found, scan_code)
        elif attribute := JS_JSX_NAME_PATTERN.match(text, position):
            position = attribute.end()
        else:
            break

    return -1, False


_DESIGN_NOTES = """
# skip_jsx_tag — Attributes

## Purpose
Comments can stand between attributes; strings here have no escapes and may span lines.
"""
