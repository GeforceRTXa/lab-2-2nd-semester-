import uuid
from datetime import datetime

from src.constants import allowed_statuses
from src.task.task import Task

def main() -> None:
    print("Create your own task")
    description = input("Description: ")
    print("allowed priorities: 1 to 10")
    priority = input("Priority: ")
    try:
        priority = int(priority)
    except ValueError:
        print("Priority must be an integer.")
        return
    print(f"allowed statuses: {', '.join(allowed_statuses)}")
    status = input("Status: ")
    try:
        task = Task(task_id=uuid.uuid4().int, description=description, priority=priority, status=status, created_at=datetime.now())
    except Exception as error:
        print(error)
        return
    print("Write 'help' for help")
    while True:
        command = input("Command: ")
        try:
            if command == "help":
                print('ISO format: "YYYY-MM-DD" or "YYYY-MM-DD HH:MM:SS"')
                print("Available commands:")
                print("print -> to print your task")
                print(f"edit [{list(map(lambda x: x.lstrip("_"), task.__dict__.keys()))} [value] -> to edit your task value")
            elif command == "print":
                print("TASK:")
                print(f"task_id: {task.task_id}")
                print(f"description: {task.description}")
                print(f"priority: {task.priority}")
                print(f"status: {task.status}")
                print(f"created_at: {task.created_at}")

            elif command.startswith("edit "):
                edit, field, value = command.split(" ", maxsplit=3)
                if field == "task_id":
                    try:
                        value = int(value)
                        task.task_id = value
                    except ValueError:
                        print("Value must be an integer.")
                        continue
                elif field == "description":
                    task.description = value
                elif field == "priority":
                    try:
                        value = int(value)
                        task.priority = value
                    except ValueError:
                        print("Value must be an integer.")
                        continue
                elif field == "status":
                    task.status = value
                elif field == "created_at":
                    try:
                        task.created_at = datetime.fromisoformat(value)
                    except ValueError:
                        print("Value must be an ISO 8601.")
                else:
                    print("Unknown command.")
        except Exception as error:
            print(error)

if __name__ == "__main__":
    main()
