"""Agile Planner — консольный планировщик задач (личное пользование)."""

from task import Task, STATUSES
from storage import load_tasks, save_tasks


def next_id(tasks):
    return max((t.id for t in tasks), default=0) + 1


def print_tasks(tasks):
    if not tasks:
        print("Задач нет.")
        return
    tasks.sort(key=lambda t: (t.priority, t.sprint))
    print(f"{'ID':>3}  {'Приоритет':<9}{'Спринт':<12}{'Баллы':>6}  {'Статус':<10}Название")
    for t in tasks:
        print(f"{t.id:>3}  {t.priority:<9}{t.sprint or '-':<12}{t.points:>6}  {t.status:<10}{t.title}")


def sprint_report(tasks):
    sprint = input("Название спринта: ").strip()
    in_sprint = [t for t in tasks if t.sprint == sprint]
    if not in_sprint:
        print("В этом спринте задач нет.")
        return
    total = len(in_sprint)
    points = sum(t.points for t in in_sprint)
    done = sum(1 for t in in_sprint if t.status == "Завершена")
    done_points = sum(t.points for t in in_sprint if t.status == "Завершена")
    percent = round(done_points / points * 100) if points else 0
    print(f"Задач: {total}, трудоёмкость: {points} баллов, "
          f"завершено: {done} ({percent}%)")


def main():
    tasks = load_tasks()
    menu = ("\n1 - список задач; 2 - добавить задачу; 3 - изменить статус; "
            "4 - удалить задачу; 5 - отчёт по спринту; 0 - выход")
    while True:
        print(menu)
        choice = input("> ").strip()
        if choice == "1":
            print_tasks(tasks)
        elif choice == "2":
            title = input("Название задачи: ").strip()
            priority = int(input("Приоритет (1-3): ") or 2)
            points = int(input("Оценка в баллах: ") or 1)
            sprint = input("Спринт: ").strip()
            tasks.append(Task(next_id(tasks), title, priority, points, sprint))
            save_tasks(tasks)
            print("Задача добавлена.")
        elif choice == "3":
            print_tasks(tasks)
            tid = int(input("ID задачи: "))
            for i, st in enumerate(STATUSES, start=1):
                print(f"{i} - {st}")
            idx = int(input("Новый статус: ")) - 1
            for t in tasks:
                if t.id == tid:
                    t.status = STATUSES[idx]
                    save_tasks(tasks)
                    print("Статус обновлён.")
                    break
        elif choice == "4":
            tid = int(input("ID задачи: "))
            tasks = [t for t in tasks if t.id != tid]
            save_tasks(tasks)
            print("Задача удалена.")
        elif choice == "5":
            sprint_report(tasks)
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
