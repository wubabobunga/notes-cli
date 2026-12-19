# notes-cli

CLI для управления заметками, фильтрации, анализа и статистики.

- Предметная область: Система управления заметками (итоговый проект ИКМ, 1 семестр).
- Формат входных данных: JSON (список словарей с полями title, content, tags, created_at).
- Репозиторий: https://github.com/wubabobunga/notes-cli
- Автор / группа: wubabobunga, ИКНТ ПГНИУ.

## Запуск

python main.py -i data/notes.json -o data/output.json --mode process --tag python
python main.py -i data/notes.json -o data/output.json --mode analyze --keyword "проект"
python main.py -i data/notes.json -o data/output.json --mode stats --after-date 2026-11-01
coverage run -m pytest tests/ -v && coverage report
