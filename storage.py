"""Хранение данных планировщика в файле tasks.json."""

import json
import os
from task import Task

DATA_FILE = "tasks.json"


def load_tasks():
    """Возвращает список задач из файла данных."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return [Task.from_dict(d) for d in json.load(f)]


def save_tasks(tasks):
    """Сохраняет список задач в файл данных."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in tasks], f, ensure_ascii=False, indent=2)
