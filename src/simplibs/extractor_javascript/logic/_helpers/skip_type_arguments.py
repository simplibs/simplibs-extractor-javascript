def skip_type_arguments(text: str, position: int) -> int:
    """Find the end of the TypeScript type arguments of a tag: `<List<string> ...>`.

    Args:
        text: The source.
        position: The offset of the opening `<`.

    Returns:
        The offset just after the matching `>`; the end of the text if there is none.
    """
    depth = 0
    length = len(text)
    while position < length:
        depth += {"<": 1, ">": -1}.get(text[position], 0)
        position += 1
        if depth == 0:
            break
    return position


_DESIGN_NOTES = """
# skip_type_arguments — Brackets in a Tag Name

## Purpose
Counts `<` and `>` so that nested type arguments are passed as a whole.
"""
