import pytest
from simplibs.extractor_javascript.logic._helpers import skip_type_arguments


@pytest.mark.parametrize(("text", "end"), [("<a> x", 3), ("<a<b<c>>> x", 9), ("<a", 2), ("<a<b>", 5)])
def test_the_end(text, end) -> None:
    assert skip_type_arguments(text, 0) == end
