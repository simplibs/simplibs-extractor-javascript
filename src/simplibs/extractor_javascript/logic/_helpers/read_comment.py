# Outers
from ...constants import JS_SEPARATORS
# Inners
from .JsFound import JsFound


def read_comment(text: str, position: int, found: JsFound) -> int:
    """Record the comment that starts at a position and find where it ends.

    Args:
        text: The source.
        position: The offset of `//` or `/*`.
        found: Gets the span of the comment; in `glued` too, if a space has to stay in its place.

    Returns:
        The offset just after the comment; the line break of a `//` comment is not part of it.
    """

    # 1. Where the comment ends; a `\r` belongs to the line break, not to the comment
    length = len(text)
    line = text.startswith("//", position)
    if line:
        end = text.find("\n", position)
        end = length if end == -1 else end
        if text[end - 1] == "\r":
            end -= 1
    else:
        close = text.find("*/", position + 2)
        end = length if close == -1 else close + 2

    # 2. A block comment between two tokens, with no blank around it, must leave a space
    start = position
    after = text[end] if end < length else "\n"
    before = text[start - 1] if start > 0 else "\n"
    if line or after in " \t\r\n":
        while start > 0 and text[start - 1] in " \t":
            start -= 1
    elif before not in JS_SEPARATORS and after not in JS_SEPARATORS:
        found.glued.append((start, end))

    found.comments.append((start, end))
    return end


_DESIGN_NOTES = """
# read_comment — One Comment

## Purpose
The comment rules in one place: code and JSX tags share them.
"""
