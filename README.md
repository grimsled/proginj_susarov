# <img src="assets/logo.svg" width="40" height="40" alt="Логотип"> Менеджер задач

Учебный проект по дисциплине «Программная инженерия». Приложение позволяет создавать задачи, просматривать их список и отмечать выполненные задачи. В проекте используются Git и Markdown для совместной разработки и ведения документации.

## Структура проекта

- `src/` — исходный код приложения.
- `wiki/` — страницы проектной документации.
- `Docs/` — документация, хранящаяся вместе с кодом.

## Запуск

Требуется Python 3.9 или новее. Дополнительные библиотеки не нужны.

```bash
python src/task_manager.py add "Подготовить документацию"
python src/task_manager.py list
python src/task_manager.py done 1
```

## Документация

[Открыть Wiki проекта](https://github.com/grimsled/proginj_susarov/wiki)

Страницы документации в репозитории:

- [Домашняя страница](wiki/Home.md)

## Лабораторные работы 4.0–4.2

[![CI/CD](https://github.com/grimsled/proginj_susarov/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/grimsled/proginj_susarov/actions/workflows/ci-cd.yml)

- [Веб-версия менеджера задач](https://grimsled.github.io/proginj_susarov/) — развёртывание GitHub Pages.
- [Конвейер GitHub Actions](.github/workflows/ci-cd.yml) — сборка, тесты, артефакт и доставка.
- [Тесты](tests/test_task_manager.py) и [скрипт сборки](scripts/build.py).
- [Результаты лабораторных работ](Docs/CI-CD-4.md) — настройки обработчика, подтверждённые запуски и проверка сайта.

Локальная проверка: `python -m unittest discover -s tests -v`; сборка: `python scripts/build.py`.
