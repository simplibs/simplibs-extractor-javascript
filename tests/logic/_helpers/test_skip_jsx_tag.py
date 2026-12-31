import pytest
from simplibs.extractor_javascript.logic._helpers import JsFound, scan_code, skip_jsx, skip_jsx_tag


def _run(text):
    return skip_jsx_tag(text, 0, JsFound(), scan_code, skip_jsx)


@pytest.mark.parametrize(("text", "result"), [
    (">x", (1, False)),
    (" />x", (3, True)),
    (" a='>' b={c}>", (13, False)),
    (" a=<i/>>", (8, False)),
    (" ?>", (-1, False)),
    (" a='x", (-1, False)),
    (" a={", (-1, False)),
    (" a", (-1, False)),
])
def test_the_end_of_the_tag(text, result) -> None:
    assert _run(text) == result
