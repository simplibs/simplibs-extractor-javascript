# Inners
from .JsFound import JsFound
from .JsScan import JsScan
from .scan_code import scan_code


def scan_js(text: str) -> JsScan:
    """Read a JavaScript or TypeScript source once and find its comments and literals.

    Args:
        text: The source.

    Returns:
        The comments, the comments that need a space left behind and the string and template literals.
    """

    # 1. One walk fills the three lists; a failed JSX attempt is remembered, not repeated
    found = JsFound()
    scan_code(text, 0, found)

    # 2. An element is collected after what is inside it was found, so put the spans in order
    return JsScan(tuple(sorted(found.comments)), tuple(sorted(found.glued)), tuple(sorted(found.literals)))


_DESIGN_NOTES = """
# scan_js — A Scanner, Not a Regex Over the Whole Text

## Purpose
Everything the JavaScript steps need to know about a source comes from this
one pass: it knows strings, template literals and regular expressions, so a
`//` in a URL string or a `/*` in a regex is never taken for a comment.

## Not a Parser
It does not build a tree. It follows only what decides where a comment or a
literal begins: quotes, backticks, slashes and the last significant token
before a slash. That is why it cannot fail: there is no syntax it refuses.

## Errors Stay on One Line
A string that is not closed ends at its line, a regex that is not closed is
dropped at its line. The worst a surprising source can do is spoil the line it
is on.

## The `//` After a Colon
`http://example.com` in JSX text (outside any string) is not a comment. A
`//` right after `:` is therefore two slashes. The price: `case 1://note`
keeps its comment.

## A Block Comment Between Two Tokens
`a/**/b` must not become `ab`. A comment with no separator on either side is
reported in `glued`, and the step leaves a single space in its place.
"""
