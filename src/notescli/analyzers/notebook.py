from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Callable, Iterator

Note = dict[str, Any]
NoteTransformer = Callable[[list[Note]], list[Note]]


class NoteBook:
    def __init__(self, notes: list[Note] | None = None) -> None:
        self._notes: list[Note] = [dict(n) for n in (notes or [])]
        self._history: list[str] = []

    @classmethod
    def from_json(cls, path: Path) -> NoteBook:
        raw = path.read_text(encoding="utf-8").strip()
        if not raw:
            return cls([])
        data = json.loads(raw)
        if not isinstance(data, list):
            raise ValueError("JSON должен содержать список заметок")
        return cls(data)

    @classmethod
    def from_notes_list(cls, notes: list[Note]) -> NoteBook:
        return cls(notes)

    @property
    def notes(self) -> list[Note]:
        return [dict(n) for n in self._notes]

    def history(self) -> list[str]:
        return list(self._history)

    def __call__(self, transformer: NoteTransformer) -> NoteBook:
        self._notes = transformer(self._notes)
        name = getattr(transformer, "__name__", type(transformer).__name__)
        self._history.append(name)
        return self

    def __len__(self) -> int:
        return len(self._notes)

    def __iter__(self) -> Iterator[Note]:
        return iter(self._notes)

    def __str__(self) -> str:
        preview = ", ".join(str(n.get("title", "")) for n in self._notes[:3])
        return f"NoteBook({len(self._notes)}): [{preview}]"

    def sort_by_date(self, reverse: bool = True) -> NoteBook:
        self._notes.sort(key=lambda n: str(n.get("created_at", "")), reverse=reverse)
        self._history.append("sort_by_date")
        return self

    def find_duplicates(self) -> list[str]:
        counts = Counter(str(n.get("title", "")).strip().lower() for n in self._notes)
        return [title for title, cnt in counts.items() if title and cnt > 1]

    def group_by_tags(self) -> dict[str, list[Note]]:
        grouped: dict[str, list[Note]] = defaultdict(list)
        for note in self._notes:
            tags = note.get("tags", [])
            if isinstance(tags, list):
                for tag in tags:
                    grouped[str(tag)].append(note)
        return dict(grouped)

    def stats_by_date(self) -> dict[str, int]:
        counts = Counter(str(n.get("created_at", "")) for n in self._notes)
        return dict(sorted(counts.items()))
