from simplibs.extractor_javascript.logic._helpers import JsFound


def test_it_starts_empty() -> None:
    found = JsFound()
    assert (found.comments, found.glued, found.literals, found.failed) == ([], [], [], set())


def test_an_attempt_shares_only_the_failures() -> None:
    found = JsFound()
    attempt = found.attempt()
    attempt.comments.append((0, 1))
    assert attempt.failed is found.failed
    assert found.comments == []


def test_keep_takes_all_three_lists() -> None:
    found, other = JsFound(), JsFound()
    other.comments.append((0, 1))
    other.glued.append((0, 1))
    other.literals.append((2, 3))
    found.keep(other)
    assert (found.comments, found.glued, found.literals) == ([(0, 1)], [(0, 1)], [(2, 3)])
