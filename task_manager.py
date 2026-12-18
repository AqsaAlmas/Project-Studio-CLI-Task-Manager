"""
Program 1: CLI Task Manager
A menu-based application to add, view, search, update, delete,
filter and count daily tasks.
"""

# Tuples for fixed categories and statuses
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# Global data: list of task dictionaries and the next unique ID
tasks = []
next_task_id = 1


def get_non_empty_input(prompt):
    """Keep asking until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("Error: Input cannot be empty. Please try again.")


def choose_from_options(title, options):
    """Show numbered options and return the valid option chosen by the user."""
    print(f"\n{title}")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")
    while True:
        choice = input(f"Enter your choice (1-{len(options)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        if choice.title() in options:
            return choice.title()
        print(f"Invalid choice. Please select a number from 1 to {len(options)}.")


def find_task_by_id(task_id):
    """Return the task with the given ID, or None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def read_task_id(prompt):
    """Read a task ID from the user. Return an int, or None if invalid."""
    value = input(prompt).strip()
    if not value.isdigit():
        print("Error: Task ID must be a positive whole number.")
        return None
    return int(value)


def print_task(task):
    """Print the details of a single task."""
    print("-" * 40)
    print(f"ID          : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")


def add_task():
    """Add a new task with a unique ID and Pending status."""
    global next_task_id
    print("\n--- Add New Task ---")
    title = get_non_empty_input("Enter task title: ")
    description = get_non_empty_input("Enter task description: ")
    category = choose_from_options("Select a category:", CATEGORIES)

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    next_task_id += 1
    print(f"Task added successfully with ID {task['id']}.")


def display_all_tasks():
    """Display every task, or a message if there are none."""
    print("\n--- All Tasks ---")
    if len(tasks) == 0:
        print("No tasks available.")
        return
    for task in tasks:
        print_task(task)
    print("-" * 40)


def search_task():
    """Search tasks by ID or by (part of) the title."""
    print("\n--- Search Task ---")
    query = get_non_empty_input("Enter task ID or title to search: ")
    matches = []
    for task in tasks:
        if query.isdigit() and task["id"] == int(query):
            matches.append(task)
        elif query.lower() in task["title"].lower():
            matches.append(task)

    if len(matches) == 0:
        print("Task not found.")
        return
    print(f"{len(matches)} task(s) found:")
    for task in matches:
        print_task(task)
    print("-" * 40)


def update_task_status():
    """Change the status of an existing task."""
    print("\n--- Update Task Status ---")
    task_id = read_task_id("Enter task ID: ")
    if task_id is None:
        return
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return
    print(f"Current status of '{task['title']}': {task['status']}")
    new_status = choose_from_options("Select new status:", STATUSES)
    task["status"] = new_status
    print(f"Task {task_id} status updated to {new_status}.")


def delete_task():
    """Delete a task using its ID."""
    print("\n--- Delete Task ---")
    task_id = read_task_id("Enter task ID to delete: ")
    if task_id is None:
        return
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return
    tasks.remove(task)
    print(f"Task {task_id} ('{task['title']}') deleted successfully.")


def display_tasks_by_category():
    """Display only the tasks of the chosen category."""
    print("\n--- Tasks by Category ---")
    category = choose_from_options("Select a category:", CATEGORIES)
    found = False
    for task in tasks:
        if task["category"] == category:
            print_task(task)
            found = True
    if found:
        print("-" * 40)
    else:
        print(f"No tasks found in the {category} category.")


def count_tasks():
    """Display total, pending and completed task counts."""
    pending = 0
    completed = 0
    for task in tasks:
        if task["status"] == "Pending":
            pending += 1
        else:
            completed += 1
    print("\n--- Task Count ---")
    print(f"Total tasks     : {len(tasks)}")
    print(f"Pending tasks   : {pending}")
    print(f"Completed tasks : {completed}")


def show_menu():
    """Print the main menu."""
    print("\n===== CLI TASK MANAGER =====")
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")


def main():
    """Run the menu loop until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Thank you for using CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram ended. Goodbye!")
