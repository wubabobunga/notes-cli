import pytest

from notescli.factories import (
    create_date_filter,
    create_keyword_search,
    create_pipeline,
    create_tag_filter,
)


@pytest.fixture
def sample_notes():
    return [
        {"title": "A", "content": "python cli", "tags": ["work", "py"], "created_at": "2026-10-01"},
        {"title": "B", "content": "book list", "tags": ["study"], "created_at": "2026-11-15"},
        {"title": "C", "content": "pasta", "tags": ["home"], "created_at": "2026-12-01"},
    ]


@pytest.mark.parametrize("tag,expected_len", [("py", 1), ("study", 1), ("missing", 0)])
def test_tag_filter(sample_notes, tag, expected_len):
    fn = create_tag_filter(tag)
    assert len(fn(sample_notes)) == expected_len


def test_date_filter(sample_notes):
    fn = create_date_filter("2026-11-01")
    res = fn(sample_notes)
    assert [n["title"] for n in res] == ["B", "C"]


def test_keyword_search(sample_notes):
    fn = create_keyword_search("pasta")
    assert len(fn(sample_notes)) == 1


def test_pipeline_combines_filters(sample_notes):
    pipe = create_pipeline([create_date_filter("2026-10-01"), create_tag_filter("py")])
    assert len(pipe(sample_notes)) == 1


def test_filters_empty_input():
    assert create_tag_filter("py")([]) == []
    assert create_keyword_search("x")([]) == []
