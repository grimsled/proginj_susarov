import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "src" / "task_manager.py"


class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.tasks = Path(self.tmp.name) / "data" / "tasks.json"

    def run_cli(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--file", str(self.tasks), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        return result

    def read_tasks(self):
        return json.loads(self.tasks.read_text(encoding="utf-8"))

    def test_empty_list(self):
        self.assertIn("Список задач пуст", self.run_cli("list").stdout)
        self.assertFalse(self.tasks.exists())

    def test_add_persists_title_and_id(self):
        self.assertIn("Создана задача 1", self.run_cli("add", "Подготовить сборку").stdout)
        self.assertEqual(self.read_tasks(), [
            {"id": 1, "title": "Подготовить сборку", "done": False}
        ])

    def test_sequential_ids(self):
        self.run_cli("add", "Первая")
        self.run_cli("add", "Вторая")
        self.assertEqual([task["id"] for task in self.read_tasks()], [1, 2])

    def test_list_shows_state(self):
        self.run_cli("add", "Проверить")
        self.assertIn("1. Проверить — в работе", self.run_cli("list").stdout)
        self.run_cli("done", "1")
        self.assertIn("1. Проверить — выполнена", self.run_cli("list").stdout)

    def test_done_persists(self):
        self.run_cli("add", "Проверить")
        self.assertIn("Задача 1 выполнена", self.run_cli("done", "1").stdout)
        self.assertTrue(self.read_tasks()[0]["done"])

    def test_unknown_id_does_not_change_file(self):
        self.run_cli("add", "Проверить")
        before = self.tasks.read_bytes()
        result = self.run_cli("done", "99", expected=2)
        self.assertIn("Задача не найдена", result.stderr)
        self.assertEqual(self.tasks.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
