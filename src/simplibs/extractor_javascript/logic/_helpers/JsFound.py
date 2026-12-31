from collections.abc import MutableSet
from simplibs.text.annotations import Span


class JsFound:
    """What a walk through the source has collected so far."""

    __slots__ = ("comments", "glued", "literals", "failed")

    def __init__(self, failed: MutableSet[int] | None = None) -> None:
        self.comments: list[Span] = []
        self.glued: list[Span] = []
        self.literals: list[Span] = []
        self.failed: MutableSet[int] = set() if failed is None else failed

    def attempt(self) -> "JsFound":
        """Empty lists for something that may turn out not to be there; `failed` stays shared."""
        return JsFound(self.failed)

    def keep(self, other: "JsFound") -> None:
        """Take over what a successful attempt has collected."""
        self.comments.extend(other.comments)
        self.glued.extend(other.glued)
        self.literals.extend(other.literals)


_DESIGN_NOTES = """
# JsFound — One Bag for the Findings

## Purpose
One argument instead of four lists, and a failed attempt is thrown away as a whole.
"""
