import pytest
from simplibs.extractor_javascript.logic._helpers import JsFound, scan_code, skip_jsx


def _run(text):
    found = JsFound()
    end = skip_jsx(text, 0, found, scan_code)
    return end, [text[a:b] for a, b in found.comments], [text[a:b] for a, b in found.literals]


@pytest.mark.parametrize("element", [
    "<br/>",
    "<br />",
    "<></>",
    "<a></a >",
    "<p>src/*.js // ` ' \"</p>",
    "<Foo.Bar data-id=\"//\" title='/*' disabled />",
    "<div {...props} a={{ b: 1 }} c=<i/>>x</div>",
    "<List<Array<string>> items={x}></List>",
    "<ul>\n  {xs.map(x => <li key={x}>Don't</li>)}\n</ul>",
    "<a><b><c>//</c></b></a>",
])
def test_a_complete_element_is_read_to_its_end(element) -> None:
    assert _run(element + "; rest")[0] == len(element)


@pytest.mark.parametrize("text", [
    "<",
    "<=b",
    "< b",
    "<div",
    "<div a='x",
    "<div a={",
    "<div ?>",
    "<div>",
    "<a></b></a>",
    "<a></a",
    "<a>{</a>",
    "<a>}</a>",
    "<a> > </a>",
    "<a><b></a>",
    "<a b=<c>></a>",
    "<List<string",
    "<a><a></a>",
    "<T,>(x: T) => x",
    "<T>(x: T) => x; const s = '</T>'",
    "<T extends object>(x: T): T => x",
    "<string>value",
])
def test_what_is_not_an_element_collects_nothing(text) -> None:
    assert _run(text) == (-1, [], [])


def test_comments_in_tags_and_braces_are_found() -> None:
    text = "<a // one\n b /* two */>{/* three */} // text</a>"
    assert _run(text)[1] == [" // one", "/* two */", "/* three */"]


def test_text_between_the_tags_is_a_literal() -> None:
    assert _run("<pre>\nimport a from 'a'\n</pre>")[2] == ["\nimport a from 'a'\n"]


def test_a_failure_is_remembered() -> None:
    found = JsFound()
    skip_jsx("<a>", 0, found, scan_code)
    assert found.failed == {0}
    assert skip_jsx("<a/>", 0, found, scan_code) == -1
