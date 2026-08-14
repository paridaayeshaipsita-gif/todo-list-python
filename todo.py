import json
import os

FILE_NAME = "tasks.json"


# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Display all tasks
def view_tasks(tasks):
    if not tasks:
        print("\n📋 No tasks found!")
        return

    print("\n========== YOUR TO-DO LIST ==========")

    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else " "
        print(f"{i}. [{status}] {task['title']}")

    print("=====================================")


# Add a new task
def add_task(tasks):
    title = input("\nEnter your task: ").strip()

    if title == "":
        print("❌ Task cannot be empty.")
        return

    task = {
        "title": title,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("✅ Task added successfully!")


# Mark a task as completed
def complete_task(tasks):
    if not tasks:
        print("\n❌ No tasks available.")
        return

    view_tasks(tasks)

    try:
        number = int(input("\nEnter task number to complete: "))

        if 1 <= number <= len(tasks):
            if tasks[number - 1]["completed"]:
                print("ℹ️ Task is already completed.")
            else:
                tasks[number - 1]["completed"] = True
                save_tasks(tasks)
                print("✅ Task marked as completed!")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a valid number.")


# Delete a task
def delete_task(tasks):
    if not tasks:
        print("\n❌ No tasks available.")
        return

    view_tasks(tasks)

    try:
        number = int(input("\nEnter task number to delete: "))

        if 1 <= number <= len(tasks):
            deleted_task = tasks.pop(number - 1)
            save_tasks(tasks)

            print(f"🗑️ Deleted: {deleted_task['title']}")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a valid number.")


# Main program
def main():
    tasks = load_tasks()

    while True:
        print("\n")
        print("╔══════════════════════════════════╗")
        print("║          📝 TO-DO LIST           ║")
        print("╠══════════════════════════════════╣")
        print("║ 1. Add Task                      ║")
        print("║ 2. View Tasks                    ║")
        print("║ 3. Complete Task                 ║")
        print("║ 4. Delete Task                   ║")
        print("║ 5. Exit                          ║")
        print("╚══════════════════════════════════╝")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("\n👋 Thanks for using the To-Do List!")
            break

        else:
            print("\n❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()