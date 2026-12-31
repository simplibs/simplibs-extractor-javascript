import pytest
from simplibs.extractor_javascript.logic._helpers import JsFound, read_comment


@pytest.mark.parametrize(("text", "start", "end", "span"), [
    ("x // c\n", 2, 6, (1, 6)),
    ("x // c\r\n", 2, 6, (1, 6)),
    ("// c", 0, 4, (0, 4)),
    ("/* c */\n", 0, 7, (0, 7)),
    ("/* open", 0, 7, (0, 7)),
])
def test_the_end_and_the_span(text, start, end, span) -> None:
    found = JsFound()
    assert read_comment(text, start, found) == end
    assert found.comments == [span] and found.glued == []


def test_a_glued_block_comment_is_marked() -> None:
    found = JsFound()
    read_comment("a/*c*/b", 1, found)
    assert found.comments == found.glued == [(1, 6)]
