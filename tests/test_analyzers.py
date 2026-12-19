from pathlib import Path

import pytest

from notescli.analyzers import NoteBook
from notescli.decorators import count_calls, log_calls, measure_time
from notescli.factories import create_tag_filter


def test_notebook_magic_and_history():
    nb = NoteBook.from_notes_list(
        [
            {"title": "Dup", "content": "1", "tags": ["a"], "created_at": "2026-11-01"},
            {"title": "Dup", "content": "2", "tags": ["a"], "created_at": "2026-11-02"},
        ]
    )
    assert len(nb) == 2
    assert "NoteBook(2)" in str(nb)
    nb(create_tag_filter("a"))
    assert len(nb.history()) == 1
    assert nb.find_duplicates() == ["dup"]


def test_notebook_from_json_and_empty(tmp_path: Path):
    empty_file = tmp_path / "empty.json"
    empty_file.write_text("", encoding="utf-8")
    assert len(NoteBook.from_json(empty_file)) == 0

    data_file = tmp_path / "notes.json"
    data_file.write_text('[{"title": "X", "tags": ["t"], "created_at": "2026-10-10"}]', encoding="utf-8")
    nb = NoteBook.from_json(data_file)
    assert len(nb) == 1
    assert list(nb)[0]["title"] == "X"


def test_notebook_invalid_json_type(tmp_path: Path):
    bad = tmp_path / "bad.json"
    bad.write_text('{"a": 1}', encoding="utf-8")
    with pytest.raises(ValueError):
        NoteBook.from_json(bad)


def test_decorators_preserve_metadata_and_count():
    @log_calls
    @count_calls
    @measure_time
    def sample(x: int) -> int:
        return x * 2

    assert sample.__name__ == "sample"
    assert sample(3) == 6
    assert sample(4) == 8
    assert sample.calls == 2
