# Outers
from ...constants import JS_CLOSING_TAG
# Inners
from .is_word_char import is_word_char
from .JsFound import JsFound
from .jsx_may_start import jsx_may_start
from .read_comment import read_comment
from .regex_allowed import regex_allowed
from .skip_jsx import skip_jsx
from .skip_regex import skip_regex
from .skip_string import skip_string
from .skip_template import skip_template


def scan_code(text: str, position: int, found: JsFound, in_braces: bool = False) -> int:
    """Walk through JavaScript code and collect its comments and literals.

    Args:
        text: The source.
        position: Where the code starts.
        found: Filled with the comments and with the strings, templates and JSX text.
        in_braces: The code is a `{...}` of JSX: stop after the `}` that closes it.

    Returns:
        The offset where the walk ended; `-1` if `in_braces` and the brace is never closed.
    """

    # 1. State: the brace depth and the last significant token (comments and blanks do not count)
    length = len(text)
    depth = 0
    last = before_last = word = ""
    in_word = False

    while position < length:
        character = text[position]

        # 2. Blanks
        if character in " \t\r\n":
            position += 1
            in_word = False

        # 3. Strings and template literals
        elif character in "'\"`":
            skip = skip_template if character == "`" else skip_string
            end = skip(text, position)
            found.literals.append((position, end))
            position, before_last, last, word, in_word = end, last, '"', "", False

        # 4. `//` right after a colon is left alone (a URL in text that was not recognised as JSX)
        elif text.startswith("//", position) and position > 0 and text[position - 1] == ":":
            position, before_last, last, word, in_word = position + 2, last, "/", "", False

        # 5. Comments
        elif text.startswith(("//", "/*"), position):
            position, in_word = read_comment(text, position, found), False

        # 6. A regular expression, or a division
        elif character == "/":
            if regex_allowed(last, word, before_last, closing_tag=JS_CLOSING_TAG.match(text, position) is not None):
                position, before_last, last, word, in_word = skip_regex(text, position), last, "x", "", False
            else:
                position, before_last, last, word, in_word = position + 1, last, "/", "", False

        # 7. A `<` where an expression begins may open a JSX element
        elif (
            character == "<"
            and jsx_may_start(last, before_last, word)
            and (end := skip_jsx(text, position, found, scan_code)) != -1
        ):
            position, before_last, last, word, in_word = end, last, "x", "", False

        # 8. Anything else: count the braces and follow the word the character belongs to
        else:
            if in_braces and character == "{":
                depth += 1
            elif in_braces and character == "}":
                if depth == 0:
                    return position + 1
                depth -= 1
            word = (word + character if in_word else character) if is_word_char(character) else ""
            in_word = is_word_char(character)
            before_last, last, position = last, character, position + 1

    return -1 if in_braces else length


_DESIGN_NOTES = """
# scan_code — The Walk Through Code

## Purpose
Used for a whole file and for every `{...}` inside JSX, so both follow the same rules.

## Why It Is One Long Loop
It runs once per character, so a call per branch would cost speed, and the branches share one state.
"""
