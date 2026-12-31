import pytest
from simplibs.extractor_javascript.logic._helpers import JsFound, scan_code, skip_jsx, skip_jsx_children


def _run(text, name="a"):
    found = JsFound()
    return skip_jsx_children(text, 0, name, found, scan_code, skip_jsx), [text[a:b] for a, b in found.literals]


@pytest.mark.parametrize(("text", "end"), [("</a>", 4), ("//x{1}<b/></a >;", 15)])
def test_up_to_the_closing_tag(text, end) -> None:
    assert _run(text)[0] == end


@pytest.mark.parametrize("text", ["</b>", "</a", "x>", "x}", "x", "{", "<b>"])
def test_a_closing_tag_that_cannot_be_reached(text) -> None:
    assert _run(text)[0] == -1


def test_the_text_is_a_literal() -> None:
    assert _run("it's{x}/*</a>")[1] == ["it's", "/*"]
