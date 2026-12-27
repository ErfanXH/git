tasks = []


def show_tasks():
    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{index}. {task['title']} - {status}")


def add_task(title):
    tasks.append({
        "title": title,
        "done": False
    })
    print("Task added successfully!")


def complete_task(index):
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        print("Task completed!")
    else:
        print("Invalid task number.")


def delete_task(index):
    if 1 <= index <= len(tasks):
        removed = tasks.pop(index - 1)
        print(f"Deleted: {removed['title']}")
    else:
        print("Invalid task number.")


if __name__ == "__main__":
    add_task("Learn Python")
    add_task("Learn Git")
    show_tasks()
