from .JsFound import JsFound
from .JsScan import JsScan
from .jsx_may_start import jsx_may_start
from .find_matches_outside import find_matches_outside
from .is_word_char import is_word_char
from .read_comment import read_comment
from .regex_allowed import regex_allowed
from .remove_with_gaps import remove_with_gaps
from .scan_code import scan_code
from .scan_js import scan_js
from .skip_jsx import skip_jsx
from .skip_jsx_children import skip_jsx_children
from .skip_jsx_tag import skip_jsx_tag
from .skip_regex import skip_regex
from .skip_string import skip_string
from .skip_template import skip_template
from .skip_type_arguments import skip_type_arguments


_DESIGN_NOTES = """
# _helpers — The Scanner and Its Parts

Private. Plain imports, no `__all__`.

## Internal Components Registry

| Component              | Type     | Description                                                          |
| :--------------------- | :------- | :------------------------------------------------------------------- |
| `JsFound`              | Class    | What a walk has collected so far.                                    |
| `jsx_may_start`        | Function | Whether a `<` stands where an element can begin.                     |
| `JsScan`               | Class    | Comments, glued comments and literals found in one pass.             |
| `find_matches_outside` | Function | Line-pattern matches that start in code, not in a string or comment. |
| `is_word_char`         | Function | A character of an identifier, a number or regex flags.               |
| `read_comment`         | Function | Records one comment and finds where it ends.                         |
| `regex_allowed`        | Function | Is this slash the start of a regular expression?                     |
| `remove_with_gaps`     | Function | Removes spans, leaving a space where one was marked.                 |
| `scan_code`            | Function | The walk through code, also inside `{...}` of JSX.                   |
| `scan_js`              | Function | One pass over a source: comments and literals.                       |
| `skip_jsx`             | Function | The end of a JSX element; its text is not code.                      |
| `skip_jsx_children`    | Function | What stands between the two tags.                                    |
| `skip_jsx_tag`         | Function | The attributes of an opening tag.                                    |
| `skip_regex`           | Function | The end of a regular expression literal.                             |
| `skip_string`          | Function | The end of a quoted string.                                          |
| `skip_template`        | Function | The end of a template literal, expressions included.                 |
| `skip_type_arguments`  | Function | Passes the type arguments in a tag.                                  |
"""
