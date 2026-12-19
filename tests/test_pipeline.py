from pathlib import Path

from notescli.analyzers import NoteBook
from notescli.factories import create_tag_filter
from notescli.pipeline import NotePipeline


def test_pipeline_process_analyze_stats(tmp_path: Path):
    nb = NoteBook(
        [
            {"title": "One", "content": "a", "tags": ["x"], "created_at": "2026-11-01"},
            {"title": "Two", "content": "b", "tags": ["y"], "created_at": "2026-11-02"},
        ]
    )
    pipe = NotePipeline([create_tag_filter("x")])
    assert len(pipe) == 1
    assert len(list(pipe)) == 1

    processed = pipe.process(NoteBook(nb.notes))
    assert len(processed) == 1

    analysis = pipe.analyze(NoteBook(nb.notes))
    assert analysis["total"] == 1

    st = pipe.stats(nb)
    assert st["total"] == 2

    out = tmp_path / "sub" / "out.json"
    pipe.save_json(out, st)
    assert out.exists()
