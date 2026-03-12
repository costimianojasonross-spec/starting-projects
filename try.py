import json
import os

FILENAME = "tasks.json"

# Load tasks from file


def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

# Save tasks to file


def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Display tasks


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "✔" if task["completed"] else "✘"
        print(f"{i}. [{status}] {task['title']}")

# Add a new task


def add_task(tasks):
    title = input("Enter task title: ")
    tasks.append({"title": title, "completed": False})
    save_tasks(tasks)
    print("Task added successfully!")

# Mark task as complete


def complete_task(tasks):
    view_tasks(tasks)
    try:
        task_num = int(input("Enter task number to mark complete: "))
        tasks[task_num - 1]["completed"] = True
        save_tasks(tasks)
        print("Task marked as complete!")
    except (ValueError, IndexError):
        print("Invalid task number.")

# Delete a task


def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_num = int(input("Enter task number to delete: "))
        removed = tasks.pop(task_num - 1)
        save_tasks(tasks)
        print(f"Deleted task: {removed['title']}")
    except (ValueError, IndexError):
        print("Invalid task number.")

# Main app loop


def main():
    tasks = load_tasks()

    while True:
        print("\n==== TO-DO CLI APP ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
