# notes-cli

Консольная утилита на Python для управления заметками в формате JSON: фильтрации, анализа и получения статистики.

- **Предметная область:** система управления заметками (`list[dict]`, итоговый проект ИКМ, 1 семестр)
- **Формат входных данных:** JSON (список словарей с полями `title`, `content`, `tags`, `created_at`) — выбран из-за структурированных полей у каждой заметки
- **Репозиторий:** https://github.com/wubabobunga/notes-cli
- **Автор / группа:** Тунёв Виктор (`wubabobunga`), группа `ИТ-2-26`, ИКНТ ПГНИУ

## Структура проекта

```text
notes-cli/
├── data/
│   └── notes.json
├── src/
│   └── notescli/
│       ├── analyzers/
│       ├── decorators/
│       ├── factories/
│       ├── pipeline/
│       ├── __init__.py
│       └── logger.py
├── tests/
│   ├── conftest.py
│   ├── test_analyzers.py
│   ├── test_factories.py
│   └── test_pipeline.py
├── main.py
├── README.md
├── REPORT.md
└── requirements.txt
```

## Формат входного файла

```json
[
  {
    "title": "Идеи для проекта",
    "content": "Сделать CLI-утилиту для анализа данных",
    "tags": ["работа", "python"],
    "created_at": "2026-10-15"
  }
]
```

## Аргументы CLI

| Флаг | Обязательный | Описание |
| --- | --- | --- |
| `-i`, `--input` | Да | Путь к входному JSON-файлу |
| `-o`, `--output` | Да | Путь к выходному JSON-файлу |
| `-m`, `--mode` | Да | Режим работы: `process`, `analyze`, `stats` |
| `-v`, `--verbose` | Нет | Подробное логирование (`DEBUG`) |
| `--tag` | Нет | Фильтр по тегу |
| `--keyword` | Нет | Поиск по ключевому слову |
| `--after-date` | Нет | Фильтр по дате (`YYYY-MM-DD`) |
| `-h`, `--help` | Нет | Справка по аргументам |

## Запуск

```bash
python3 main.py --help
python3 main.py -i data/notes.json -o data/output.json --mode process --tag python -v
python3 main.py -i data/notes.json -o data/output.json --mode analyze --keyword "проект"
python3 main.py -i data/notes.json -o data/output.json --mode stats --after-date 2026-11-01
```

## Тесты и профилирование

```bash
python3 -m coverage run -m pytest tests/ -v
python3 -m coverage report
python3 -m cProfile -s tottime main.py -i data/notes.json -o data/output.json --mode process | head -n 25
```
