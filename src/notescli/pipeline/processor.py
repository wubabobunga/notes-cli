from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from notescli.analyzers import NoteBook
from notescli.decorators import log_calls, measure_time
from notescli.factories import NoteFilter

_logger = logging.getLogger("notescli")


class NotePipeline:
    def __init__(self, steps: list[NoteFilter] | None = None) -> None:
        self._steps: list[NoteFilter] = list(steps or [])

    def __len__(self) -> int:
        return len(self._steps)

    def __iter__(self):
        return iter(self._steps)

    @log_calls
    @measure_time
    def process(self, notebook: NoteBook) -> NoteBook:
        for step in self._steps:
            before = len(notebook)
            notebook(step)
            step_name = getattr(step, "__name__", type(step).__name__)
            _logger.debug("[%s] осталось: %d (было %d)", step_name, len(notebook), before)
        notebook.sort_by_date(reverse=True)
        return notebook

    def analyze(self, notebook: NoteBook) -> dict[str, Any]:
        self.process(notebook)
        grouped = notebook.group_by_tags()
        return {
            "total": len(notebook),
            "duplicates": notebook.find_duplicates(),
            "tags_count": {k: len(v) for k, v in grouped.items()},
            "history": notebook.history(),
        }

    def stats(self, notebook: NoteBook) -> dict[str, Any]:
        grouped = notebook.group_by_tags()
        return {
            "total": len(notebook),
            "by_date": notebook.stats_by_date(),
            "by_tag": {k: len(v) for k, v in grouped.items()},
        }

    @staticmethod
    def save_json(path: Path, payload: Any) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
