tasks = []


def welcome():
    print("Welcome to DevTrack!")
    print("Your personal developer productivity tracker.")


def show_features():
    print("\nAvailable Features:")
    print("1. Task Management")
    print("2. Project Tracking")
    print("3. Learning Progress")


def add_task(task_name):
    task = {
        "name": task_name,
        "completed": False
    }

    tasks.append(task)
    print(f"Task added: {task_name}")


def view_tasks():
    print("\nYour Tasks:")

    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['name']} - {status}")


if __name__ == "__main__":
    welcome()
    show_features()

    add_task("Learn Git branching")
    add_task("Practise Python")

    view_tasks()