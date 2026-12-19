from __future__ import annotations

import functools
import logging
import time
from typing import Any, Callable, TypeVar

F = TypeVar("F", bound=Callable[..., Any])
_logger = logging.getLogger("notescli")


def log_calls(func: F) -> F:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        _logger.debug("[%s] called", func.__name__)
        result = func(*args, **kwargs)
        if hasattr(func, "calls"):
            wrapper.calls = func.calls  # type: ignore[attr-defined]
        return result

    wrapper.calls = 0  # type: ignore[attr-defined]
    return wrapper  # type: ignore[return-value]


def count_calls(func: F) -> F:
    calls = 0

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal calls
        calls += 1
        wrapper.calls = calls  # type: ignore[attr-defined]
        return func(*args, **kwargs)

    wrapper.calls = 0  # type: ignore[attr-defined]
    return wrapper  # type: ignore[return-value]


def measure_time(func: F) -> F:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        try:
            result = func(*args, **kwargs)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            _logger.debug("[%s] elapsed: %.3f ms", func.__name__, elapsed_ms)
        if hasattr(func, "calls"):
            wrapper.calls = func.calls  # type: ignore[attr-defined]
        return result

    wrapper.calls = 0  # type: ignore[attr-defined]
    return wrapper  # type: ignore[return-value]
