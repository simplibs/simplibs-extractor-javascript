from pathlib import Path
import pytest
from simplibs.extractor_javascript.file_rules import DIST_DIRS


@pytest.mark.parametrize("path", ["dist/a.js", "pkg/dist/esm/a.js"])
def test_a_file_in_dist(path) -> None:
    assert DIST_DIRS(Path(path)) is True


@pytest.mark.parametrize("path", ["a.js", "dist.js", "distance/a.js", "build/a.js"])
def test_a_file_elsewhere(path) -> None:
    assert DIST_DIRS(Path(path)) is False
