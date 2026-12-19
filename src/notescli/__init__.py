from .analyzers import NoteBook
from .decorators import count_calls, log_calls, measure_time
from .factories import (
    create_date_filter,
    create_keyword_search,
    create_pipeline,
    create_tag_filter,
)
from .logger import setup_logging
from .pipeline import NotePipeline

__version__ = "1.0.0"

__all__ = [
    "NoteBook",
    "NotePipeline",
    "__version__",
    "count_calls",
    "create_date_filter",
    "create_keyword_search",
    "create_pipeline",
    "create_tag_filter",
    "log_calls",
    "measure_time",
    "setup_logging",
]
