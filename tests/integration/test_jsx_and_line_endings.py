import pytest
from simplibs.extractor_javascript import remove_js_imports, remove_js_requires, strip_js_comments, strip_js_exports


@pytest.mark.parametrize("text", [
    "<p>Use // for comments</p>\n",
    "const a = <p>src/*.js</p>;\nfunction f() {}\nconst b = '*/';\n",
    "<p>Press ` to open</p>\nconst u = `see /* this */ text`;\n",
    "export default <p>// text</p>;\n",
    "x = cond ? <b>//</b> : <i>/*</i>;\n",
])
def test_jsx_text_is_never_taken_for_a_comment(text) -> None:
    assert strip_js_comments(text) == text


def test_comments_around_jsx_still_go() -> None:
    assert strip_js_comments("return (\n  // a\n  <p>it's</p> // b\n);\n") == "return (\n  <p>it's</p>\n);\n"


def test_a_generic_function_keeps_working() -> None:
    assert strip_js_comments("const f = <T,>(x: T) => x; // c\n") == "const f = <T,>(x: T) => x;\n"


def test_an_import_inside_jsx_text_stays() -> None:
    text = "const a = <pre>\nimport a from 'a'\n</pre>;\n"
    assert remove_js_imports(text) == text


@pytest.mark.parametrize(("step", "line"), [
    (remove_js_imports, "import a from 'a';"),
    (remove_js_imports, "import a from 'a'"),
    (remove_js_requires, "const a = require('a');"),
    (remove_js_requires, "const a = require('a')"),
    (strip_js_exports, "export { a };"),
    (strip_js_exports, "export default A;"),
    (strip_js_exports, "export default A"),
])
def test_crlf_line_endings(step, line) -> None:
    assert step(line + "\r\nrun();\r\n").strip() == "run();"


def test_a_line_comment_keeps_the_crlf_whole() -> None:
    assert strip_js_comments("a; // c\r\nb;\r\n") == "a;\r\nb;\r\n"
