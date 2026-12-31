import pytest
from simplibs.extractor_javascript.constants import JS_JSX_NAME_PATTERN


@pytest.mark.parametrize("name", ["div", "Foo.Bar", "data-id", "xlink:href", "_a", "$a", "Čaj"])
def test_a_name_is_matched_whole(name) -> None:
    assert JS_JSX_NAME_PATTERN.fullmatch(name)


@pytest.mark.parametrize("text", ["1a", ">", " a", "-a", "="])
def test_what_is_not_a_name(text) -> None:
    assert JS_JSX_NAME_PATTERN.match(text) is None
