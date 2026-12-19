from __future__ import annotations

from datetime import date
from typing import Callable

Note = dict[str, object]
NoteFilter = Callable[[list[Note]], list[Note]]


def _parse_date(value: object) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def create_tag_filter(tag: str) -> NoteFilter:
    target = tag.strip().lower()

    def filter_fn(notes: list[Note]) -> list[Note]:
        result: list[Note] = []
        for note in notes:
            raw_tags = note.get("tags", [])
            if isinstance(raw_tags, list):
                normalized = {str(t).strip().lower() for t in raw_tags}
                if target in normalized:
                    result.append(note)
        return result

    filter_fn.__name__ = f"tag_filter({tag})"
    return filter_fn


def create_date_filter(after_date: str) -> NoteFilter:
    threshold = date.fromisoformat(after_date)

    def filter_fn(notes: list[Note]) -> list[Note]:
        result: list[Note] = []
        for note in notes:
            parsed = _parse_date(note.get("created_at"))
            if parsed is not None and parsed >= threshold:
                result.append(note)
        return result

    filter_fn.__name__ = f"date_filter(>={after_date})"
    return filter_fn


def create_keyword_search(keyword: str) -> NoteFilter:
    needle = keyword.strip().lower()

    def filter_fn(notes: list[Note]) -> list[Note]:
        result: list[Note] = []
        for note in notes:
            title = str(note.get("title", "")).lower()
            content = str(note.get("content", "")).lower()
            if needle in title or needle in content:
                result.append(note)
        return result

    filter_fn.__name__ = f"keyword_search({keyword})"
    return filter_fn


def create_pipeline(filters: list[NoteFilter]) -> NoteFilter:
    def pipeline_fn(notes: list[Note]) -> list[Note]:
        current = list(notes)
        for step in filters:
            current = step(current)
        return current

    pipeline_fn.__name__ = "pipeline"
    return pipeline_fn
