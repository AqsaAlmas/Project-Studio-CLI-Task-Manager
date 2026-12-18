"""
Program 2: Task Summary and Progress Analyzer
Collects task information from the user and generates a summary report.
This program works independently of Program 1.
"""

# Tuples for fixed categories and statuses
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Ask how many tasks to analyze. Must be a whole number >= 0."""
    while True:
        value = input("How many tasks do you want to analyze? ").strip()
        try:
            count = int(value)
        except ValueError:
            print("Error: Please enter a valid whole number.")
            continue
        if count < 0:
            print("Error: Number of tasks cannot be negative.")
            continue
        return count


def get_title(number):
    """Ask for a non-empty task title."""
    while True:
        title = input(f"  Task {number} title: ").strip()
        if title != "":
            return title
        print("  Error: Task title cannot be empty.")


def get_valid_choice(prompt, options):
    """Ask until the input matches one of the allowed options (case-insensitive)."""
    while True:
        value = input(prompt).strip().title()
        if value in options:
            return value
        print(f"  Error: Invalid input. Allowed values: {', '.join(options)}.")


def collect_tasks(count):
    """Collect title, category and status for each task. Return a list of dicts."""
    task_list = []
    for number in range(1, count + 1):
        print(f"\nEnter details for task {number}:")
        title = get_title(number)
        category = get_valid_choice(f"  Category ({'/'.join(CATEGORIES)}): ", CATEGORIES)
        status = get_valid_choice(f"  Status ({'/'.join(STATUSES)}): ", STATUSES)
        task_list.append({"title": title, "category": category, "status": status})
    return task_list


def count_by_category(task_list):
    """Return a dictionary with the number of tasks in each category."""
    counts = {}
    for category in CATEGORIES:
        counts[category] = 0
    for task in task_list:
        counts[task["category"]] += 1
    return counts


def calculate_completion_percentage(completed, total):
    """Return completion percentage; 0.0 when there are no tasks."""
    if total == 0:
        return 0.0
    elif completed == total:
        return 100.0
    else:
        return (completed / total) * 100


def print_task_list(heading, task_list):
    """Print a numbered list of tasks, or 'None' if empty."""
    print(f"\n{heading}")
    if len(task_list) == 0:
        print("  None")
        return
    for number, task in enumerate(task_list, start=1):
        print(f"  {number}. {task['title']} ({task['category']})")


def generate_report(task_list):
    """Print the full summary report."""
    total = len(task_list)
    if total == 0:
        print("\nNo tasks to analyze. Summary report cannot be generated.")
        return

    pending_tasks = [t for t in task_list if t["status"] == "Pending"]
    completed_tasks = [t for t in task_list if t["status"] == "Completed"]
    percentage = calculate_completion_percentage(len(completed_tasks), total)

    print("\n===== TASK SUMMARY REPORT =====")
    print(f"Total tasks          : {total}")
    print(f"Completed tasks      : {len(completed_tasks)}")
    print(f"Pending tasks        : {len(pending_tasks)}")
    print(f"Completion percentage: {percentage:.2f}%")

    print("\nTasks in each category:")
    for category, number in count_by_category(task_list).items():
        print(f"  {category:<9}: {number}")

    print_task_list("Pending tasks:", pending_tasks)
    print_task_list("Completed tasks:", completed_tasks)
    print("===============================")


def main():
    """Collect tasks and display the report."""
    print("===== TASK SUMMARY AND PROGRESS ANALYZER =====")
    count = get_task_count()
    task_list = collect_tasks(count)
    generate_report(task_list)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram ended.")
