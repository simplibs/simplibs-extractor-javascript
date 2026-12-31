from simplibs.extractor_javascript.constants import JS_DIST_DIR_NAMES


def test_value() -> None:
    assert JS_DIST_DIR_NAMES == ("dist",)
