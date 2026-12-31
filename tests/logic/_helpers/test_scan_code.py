import pytest
from simplibs.extractor_javascript.logic._helpers import JsFound, scan_code


def _run(text, in_braces=False):
    found = JsFound()
    end = scan_code(text, 0, found, in_braces)
    return end, [text[a:b] for a, b in found.comments]


def test_a_whole_text() -> None:
    assert _run("a // c") == (6, [" // c"])


@pytest.mark.parametrize(("text", "end"), [("a}", 2), ("{{}}}x", 5), ("'}}'}}", 5), ("/* }} */}}", 9)])
def test_stops_after_the_closing_brace(text, end) -> None:
    assert _run(text, in_braces=True)[0] == end


def test_a_brace_that_is_never_closed() -> None:
    assert _run("70", in_braces=True)[0] == -1
