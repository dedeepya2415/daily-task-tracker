tasks = []

def add_task(task):
    tasks.append({
        "name": task,
        "completed": False
    })
    print(f"Task added: {task}")

def view_tasks():
    print("\nYour Tasks:")

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['name']} - {status}")

def complete_task(task_number):
    if 1 <= task_number <= len(tasks):
        tasks[task_number - 1]["completed"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task number.")

add_task("Learn Git")
add_task("Learn GitHub")
add_task("Build a Python project")

view_tasks()

complete_task(1)

view_tasks()