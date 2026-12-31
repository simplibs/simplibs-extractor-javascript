"""Every refusal of the public API carries the mark of the extractor family."""
import pytest
from simplibs.exception import AlreadyExistsError, ValidationError
from simplibs.extractor.exceptions import SimplibsExtractorError
from simplibs.extractor_javascript import (
    js_comment_spans,
    register_all,
    remove_js_imports,
    remove_js_requires,
    strip_js_comments,
    strip_js_exports,
)
from simplibs.extractor_javascript.actions import (
    RemoveJsImports,
    RemoveJsRequires,
    StripJsComments,
    StripJsExports,
)
from simplibs.extractor_javascript.file_rules import build_js_base
from simplibs.extractor_javascript.presets import JS_CLEAN, JS_NO_IMPORTS

REFUSED = {
    "js_comment_spans": lambda: js_comment_spans(5),
    "remove_js_imports": lambda: remove_js_imports(5),
    "remove_js_requires": lambda: remove_js_requires(5),
    "strip_js_comments": lambda: strip_js_comments(5),
    "strip_js_exports": lambda: strip_js_exports(5),
    "RemoveJsImports": lambda: RemoveJsImports()(5),
    "RemoveJsRequires": lambda: RemoveJsRequires()(5),
    "StripJsComments": lambda: StripJsComments()(5),
    "StripJsExports": lambda: StripJsExports()(5),
    "chain": lambda: (StripJsComments() >> RemoveJsImports())(5),
    "JS_CLEAN": lambda: JS_CLEAN(5),
    "JS_NO_IMPORTS": lambda: JS_NO_IMPORTS(5),
    "build_js_base-include_index": lambda: build_js_base(include_index="yes"),
    "build_js_base-include_underscore": lambda: build_js_base(include_underscore="yes"),
    "build_js_base-include_dist": lambda: build_js_base(include_dist="yes"),
    "register_all": lambda: register_all(replace_existing="yes"),
}


@pytest.mark.parametrize("name", REFUSED)
def test_a_refused_parameter_carries_the_mark(name) -> None:
    with pytest.raises(SimplibsExtractorError) as caught:
        REFUSED[name]()
    assert isinstance(caught.value, ValidationError)


def test_a_taken_key_carries_the_mark() -> None:
    register_all()
    with pytest.raises(SimplibsExtractorError) as caught:
        register_all(replace_existing=False)
    assert isinstance(caught.value, AlreadyExistsError)
