import pytest
from simplibs.extractor_javascript.logic._helpers import jsx_may_start


@pytest.mark.parametrize(("last", "before", "word"), [("", "", ""), ("(", "", ""), ("=", "", ""), (">", "=", ""), ("n", "r", "return"), ("t", "l", "default")])
def test_where_an_expression_begins(last, before, word) -> None:
    assert jsx_may_start(last, before, word) is True


@pytest.mark.parametrize(("last", "before", "word"), [("a", "", "a"), (")", "", ""), ("]", "", ""), (">", "a", ""), ('"', "", "")])
def test_after_a_value(last, before, word) -> None:
    assert jsx_may_start(last, before, word) is False
