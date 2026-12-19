# Отчёт по итоговому проекту: notes-cli

## 1. Титульная часть

- **Название проекта:** `notes-cli` — консольная утилита управления заметками
- **Предметная область:** Система управления заметками (`list[dict]`, формат входного файла `.json`)
- **Репозиторий:** https://github.com/wubabobunga/notes-cli
- **Автор / группа:** `wubabobunga`, ИКНТ ПГНИУ
- **Курс / семестр:** Python, 1 семестр (итоговый проект)

## 2. Описание предметной области

Утилита `notes-cli` предназначена для обработки, фильтрации, анализа и получения статистики по пользовательским заметкам в формате JSON. Каждая запись представляет собой объект с полями `title`, `content`, `tags` и `created_at`.

Основные сценарии использования:
- фильтрация заметок по тегу (`--tag`), ключевому слову (`--keyword`) и дате (`--after-date`);
- пакетная обработка и сортировка заметок (`process`);
- аналитика с поиском дубликатов и историей преобразований (`analyze`);
- расчёт сводной статистики по датам и тегам (`stats`).

Формат `.json` выбран, так как заметки содержат несколько структурированных полей и вложенный список тегов.

## 3. Архитектура проекта

- `main.py` — точка входа CLI (`argparse`, валидация путей через `pathlib`, коды выхода, делегирование логики в пакет)
- `README.md` — инструкция по установке, запуску и формату данных
- `REPORT.md` — отчёт по проекту
- `LICENSE` — лицензия репозитория
- `requirements.txt` — зависимости проекта
- `.gitignore` — исключения (`__pycache__/`, `.venv/`, `data/output.*`, `data/app.log`)
- `data/notes.json` — пример входных данных
- `src/notescli/__init__.py` — реэкспорт публичного API пакета через `__all__`
- `src/notescli/logger.py` — настройка логирования (`setup_logging`) в консоль и файл `data/app.log` (режим `a`, поддержка `--verbose`)
- `src/notescli/factories/filters.py` — фабрики-замыкания для фильтрации по тегу, дате, ключевому слову и сборки конвейера
- `src/notescli/decorators/tools.py` — декораторы `log_calls`, `count_calls` и `measure_time` с сохранением метаданных и счётчика вызовов
- `src/notescli/analyzers/notebook.py` — класс `NoteBook` с магическими методами (`__call__`, `__len__`, `__iter__`, `__str__`), `@classmethod` и аналитикой
- `src/notescli/pipeline/processor.py` — класс `NotePipeline` для режимов `process`, `analyze`, `stats` и сохранения в JSON
- `tests/` — модульные тесты (`conftest.py`, `test_factories.py`, `test_analyzers.py`, `test_pipeline.py`)

## 4. Результаты тестирования

Команды запуска: `python3 -m coverage run -m pytest tests/ -v` и `python3 -m coverage report`.

- Пройдено тестов: **12 passed** (0 failed)
- Общее покрытие кода: **94%** (`TOTAL`: 305 stmts, 19 miss)

| Модуль / файл | Stmts | Miss | Cover |
|---|---:|---:|---:|
| `src/notescli/__init__.py` | 7 | 0 | 100% |
| `src/notescli/analyzers/__init__.py` | 2 | 0 | 100% |
| `src/notescli/analyzers/notebook.py` | 58 | 0 | 100% |
| `src/notescli/decorators/__init__.py` | 2 | 0 | 100% |
| `src/notescli/decorators/tools.py` | 39 | 1 | 97% |
| `src/notescli/factories/__init__.py` | 2 | 0 | 100% |
| `src/notescli/factories/filters.py` | 56 | 3 | 95% |
| `src/notescli/logger.py` | 19 | 15 | 21% |
| `src/notescli/pipeline/__init__.py` | 2 | 0 | 100% |
| `src/notescli/pipeline/processor.py` | 37 | 0 | 100% |
| `tests/__init__.py` | 0 | 0 | 100% |
| `tests/conftest.py` | 5 | 0 | 100% |
| `tests/test_analyzers.py` | 36 | 0 | 100% |
| `tests/test_factories.py` | 22 | 0 | 100% |
| `tests/test_pipeline.py` | 18 | 0 | 100% |
| **TOTAL** | **305** | **19** | **94%** |

## 5. Результаты профилирования

Команда замера: `python3 -m cProfile -s cumulative main.py -i data/notes.json -o data/output.json --mode process | head -n 25`.

- Всего вызовов функций: **36152** (35162 примитивных)
- Суммарное время выполнения: **0.037 s**
- Основные затраты по `cumtime`: старт интерпретатора и импорты (`__init__.py` — `0.061s`, `builtins.exec` — `0.037s`, `main.py` — `0.037s`, `tools.py` — `0.014s`, `main` — `0.008s`)
- Рекомендация по оптимизации: сократить объём тяжёлых реэкспортов при импорте `notescli` и добавить замер `timeit` для сравнения фильтров и режимов `process`, `analyze`, `stats`


### Замеры timeit (1000 итераций)

- `tag_filter`: `0.001530 s`
- `keyword_search`: `0.001544 s`
- `date_filter`: `0.001004 s`
- `pipeline.process`: `0.004028 s`

## 6. Выводы

- **Что удалось:** реализовать модульный пакет `notescli`, фабрики-замыкания, декораторы, `NoteBook` и `NotePipeline`, настроить CLI и логирование, получить 12/12 тестов и 94% покрытия, оформить ветвление Git и залить репозиторий на GitHub.
- **Что не удалось / требует доработки:** низкое покрытие `src/notescli/logger.py` (21%) из-за отсутствия отдельного теста на хендлеры и уровни логов; в отчёте пока не зафиксирован отдельный замер `timeit`.
- **Что можно улучшить:** добавить тесты на `setup_logging` и негативные коды выхода CLI, добавить замер `timeit` и при необходимости подключить GitHub Actions.
