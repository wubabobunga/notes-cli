from __future__ import annotations

import json
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import argparse  # noqa: E402

from notescli import (  # noqa: E402
    NoteBook,
    NotePipeline,
    __version__,
    create_date_filter,
    create_keyword_search,
    create_tag_filter,
    setup_logging,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLI для управления заметками")
    parser.add_argument("-i", "--input", required=True, help="Путь к входному JSON")
    parser.add_argument("-o", "--output", required=True, help="Путь к выходному JSON")
    parser.add_argument(
        "-m",
        "--mode",
        required=True,
        choices=["process", "analyze", "stats"],
        help="Режим работы",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный лог (DEBUG)")
    parser.add_argument("--tag", default=None, help="Фильтр по тегу")
    parser.add_argument("--keyword", default=None, help="Поиск по ключевому слову")
    parser.add_argument("--after-date", default=None, help="Дата YYYY-MM-DD")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    log_path = Path("data/app.log")
    logger = setup_logging(log_path, verbose=args.verbose)
    logger.info("Запуск notes-cli v%s, режим=%s", __version__, args.mode)
    logger.debug("Аргументы: %s", vars(args))

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        logger.error("Файл не найден: %s", input_path)
        return 1

    try:
        raw_text = input_path.read_text(encoding="utf-8")
    except OSError as exc:
        logger.error("Ошибка чтения файла %s: %s", input_path, exc)
        return 1

    if not raw_text.strip():
        logger.warning("Файл пуст: %s", input_path)
        notebook = NoteBook([])
    else:
        try:
            data = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            logger.error("Некорректный JSON в %s: %s", input_path, exc)
            return 3
        if not isinstance(data, list):
            logger.error("Ожидался JSON-список заметок")
            return 3
        notebook = NoteBook.from_notes_list(data)

    logger.info("Загружено заметок: %d", len(notebook))

    steps = []
    if args.tag:
        steps.append(create_tag_filter(args.tag))
    if args.keyword:
        steps.append(create_keyword_search(args.keyword))
    if args.after_date:
        try:
            steps.append(create_date_filter(args.after_date))
        except ValueError as exc:
            logger.error("Неверная дата: %s", exc)
            return 3

    pipeline = NotePipeline(steps=steps)

    if args.mode == "process":
        result = pipeline.process(notebook).notes
    elif args.mode == "analyze":
        result = pipeline.analyze(notebook)
    else:
        result = pipeline.stats(notebook)

    try:
        pipeline.save_json(output_path, result)
    except OSError as exc:
        logger.error("Нет прав или ошибка записи в %s: %s", output_path, exc)
        return 2

    logger.info("Результат сохранён в %s", output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
