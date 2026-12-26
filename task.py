"""Модель задачи планировщика."""

STATUSES = ("Создана", "В работе", "Проверка", "Завершена")


class Task:
    """Задача: id, описание, приоритет, оценка, спринт, статус."""

    def __init__(self, tid, title, priority=2, points=1, sprint="", status=STATUSES[0]):
        self.id = tid
        self.title = title
        self.priority = priority          # 1 - высокий, 2 - средний, 3 - низкий
        self.points = points              # story points
        self.sprint = sprint
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "points": self.points,
            "sprint": self.sprint,
            "status": self.status,
        }

    @staticmethod
    def from_dict(d):
        return Task(d["id"], d["title"], d.get("priority", 2),
                    d.get("points", 1), d.get("sprint", ""), d.get("status", STATUSES[0]))
