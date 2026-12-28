tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Task added: {task}")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def delete_task(task_number):
    if 1 <= task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        print(f"Deleted task: {removed}")
    else:
        print("Invalid task number.")

add_task("Learn Git")
add_task("Learn GitHub")
add_task("Build a Python project")

view_tasks()

delete_task(2)

view_tasks()