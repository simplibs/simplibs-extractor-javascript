# Outers
from ...constants import JS_REGEX_KEYWORDS


def jsx_may_start(last: str, before_last: str, word: str) -> bool:
    """Whether a `<` here stands where an expression begins, so that it may open a JSX element.

    Args:
        last: The last significant character before the `<`; empty at the start.
        before_last: The one before it (for `=>`).
        word: The word that `last` ends, if any (for `return`, `default`...).
    """
    return last in "(,=:[!&|?{};+-*%~^" or (last == ">" and before_last == "=") or word in JS_REGEX_KEYWORDS


_DESIGN_NOTES = """
# jsx_may_start — Element or Comparison

## Purpose
After a value, `<` is a comparison or a type argument and no element is tried.
"""
