import re
from typing import Final


JS_JSX_NAME_PATTERN: Final[re.Pattern[str]] = re.compile(r"(?:[^\W\d]|\$)[\w$.:\-]*")
"""The name of a JSX tag or attribute: `div`, `Foo.Bar`, `data-id`, `xlink:href`."""


_DESIGN_NOTES = """
# JS_JSX_NAME_PATTERN — Names Inside JSX Tags

## Purpose
Used by `skip_jsx` to read a tag or an attribute name.
"""
