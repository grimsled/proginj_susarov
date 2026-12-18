import argparse
import json
from pathlib import Path


def load_tasks(path):
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(path, tasks):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(description="Менеджер задач")
    parser.add_argument("--file", type=Path, default=Path("tasks.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("title")
    commands.add_parser("list")
    done = commands.add_parser("done")
    done.add_argument("id", type=int)
    args = parser.parse_args()
    tasks = load_tasks(args.file)

    if args.command == "add":
        task_id = max((task["id"] for task in tasks), default=0) + 1
        tasks.append({"id": task_id, "title": args.title, "done": False})
        save_tasks(args.file, tasks)
        print(f"Создана задача {task_id}")
    elif args.command == "list":
        if not tasks:
            print("Список задач пуст")
        for task in tasks:
            status = "выполнена" if task["done"] else "в работе"
            print(f'{task["id"]}. {task["title"]} — {status}')
    else:
        task = next((task for task in tasks if task["id"] == args.id), None)
        if task is None:
            parser.error("Задача не найдена")
        task["done"] = True
        save_tasks(args.file, tasks)
        print(f"Задача {args.id} выполнена")


if __name__ == "__main__":
    main()
