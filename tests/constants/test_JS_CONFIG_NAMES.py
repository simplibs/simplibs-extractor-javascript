import pytest
from simplibs.extractor_javascript.constants import JS_CONFIG_NAMES


@pytest.mark.parametrize("name", [
    "package.json", "tsconfig.json", "yarn.lock", ".eslintrc.js", ".prettierrc",
    "eslint.config.js", "vite.config.js", "vite.config.mjs", "next.config.mjs",
    "vitest.config.ts", "jest.setup.js", "vitest.setup.ts",
])
def test_the_usual_configuration_files_are_listed(name) -> None:
    assert name in JS_CONFIG_NAMES


def test_an_application_config_is_not_listed() -> None:
    assert "app.config.ts" not in JS_CONFIG_NAMES


def test_no_name_is_listed_twice() -> None:
    assert len(JS_CONFIG_NAMES) == len(set(JS_CONFIG_NAMES))


def test_is_a_tuple_of_strings() -> None:
    assert isinstance(JS_CONFIG_NAMES, tuple)
    assert all(isinstance(name, str) for name in JS_CONFIG_NAMES)


def test_no_name_is_listed_twice() -> None:
    assert len(JS_CONFIG_NAMES) == len(set(JS_CONFIG_NAMES))


def test_every_name_is_a_plain_file_name() -> None:
    """A name is compared with the name of a file, so it holds no folder and no whitespace."""
    for name in JS_CONFIG_NAMES:
        assert name and name == name.strip(), name
        assert "/" not in name and "\\" not in name, name
        assert not any(char.isspace() for char in name), name


def test_the_dot_files_are_named_too() -> None:
    """The base rule already leaves dot files out; the names are here so a wider own `include` is covered."""
    assert ".eslintrc.js" in JS_CONFIG_NAMES
    assert ".prettierrc" in JS_CONFIG_NAMES
