


# Python CLI Task Manager

## Table of Contents
1. [Project Title and Overview](#1-project-title-and-overview)
2. [Description of Both Programs](#2-description-of-both-programs)
3. [Python Concepts Used](#3-python-concepts-used)
4. [How to Run Both Programs](#4-how-to-run-both-programs)
5. [Sample Input and Output](#5-sample-input-and-output)
6. [Unit Cases & Test Cases with Test Results](#6-unit-cases--test-cases-with-test-results)
7. [Author Details](#7-author-details)

## 1. Project Title and Overview

**Project Studio: CLI Task Manager** is a command-line application written in Python that helps users organize their daily tasks. The project contains two separate, independent programs:

- `task_manager.py` – an interactive, menu-based task manager.
- `task_summary_analyzer.py` – a program that collects task data and generates a progress summary report.

**Repository structure:**
```
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
└── svg-assets/      (SVG images linked in this README)
```

## 2. Description of Both Programs

### Program 1: `task_manager.py`
A menu-driven program that keeps running until the user selects **Exit**. Features:

1. **Add a new task** – asks for title, description and category (`Study`, `Work`, `Personal`, `Health`). Each task gets a unique ID and starts as `Pending`. Empty titles/descriptions are rejected.
2. **Display all tasks** – shows ID, title, description, category and status (or a message if there are no tasks).
3. **Search for a task** – search by task ID or by (part of the) title.
4. **Update task status** – change a task to `Pending` or `Completed` (task ID and status are validated).
5. **Delete a task** – remove a task by ID with a confirmation message.
6. **Display tasks by category** – shows only tasks of the chosen category.
7. **Count tasks** – total, pending and completed counts.
8. **Exit** – ends the program. Invalid menu choices are handled without crashing.

### Program 2: `task_summary_analyzer.py`
Works completely independently of Program 1. It asks how many tasks to analyze, collects title, category and status for each task (with validation), and prints a report containing: total tasks, completed tasks, pending tasks, tasks per category, completion percentage, a list of pending tasks and a list of completed tasks. Zero tasks and invalid inputs are handled.

## 3. Python Concepts Used

| Concept | Where / How it is used |
|---|---|
| Variables and data types | Strings, integers, floats, booleans, lists, dictionaries, tuples |
| `input()` and `print()` | Reading user input and displaying menus, tasks and reports |
| Conditional statements | `if / elif / else` for menu choices and validation |
| Loops | `while` loops for menu and re-asking invalid input; `for` loops to display, search, filter and count tasks |
| Functions and parameters | Each feature is a separate function (e.g. `add_task()`, `find_task_by_id(task_id)`, `generate_report(task_list)`) |
| Return values | `find_task_by_id()`, `get_non_empty_input()`, `calculate_completion_percentage()` |
| Local and global scope | Global `tasks` list and `next_task_id` (modified with `global`); all other variables are local |
| String handling | `.strip()` to clean input, `.title()` to normalize categories/statuses, `.lower()` for search |
| Lists and list operations | `.append()` to add tasks, `.remove()` to delete tasks, `len()` for counts |
| Tuples | `CATEGORIES` and `STATUSES` are fixed tuples |
| Searching and filtering | Search by ID/title; filter by category and status |
| Validation and error handling | Empty-input checks, `isdigit()`, `try/except ValueError`, handling `EOFError`/`KeyboardInterrupt` |
| f-strings | Formatted output of tasks and reports |

## 4. How to Run Both Programs

Requirements: Python 3.8 or newer.

```bash
# Clone the repository
git clone https://github.com/<your-github-username>/python-cli-task-manager.git
cd python-cli-task-manager

# Run Program 1
python task_manager.py

# Run Program 2 (separately)
python task_summary_analyzer.py
```
(On some systems use `python3` instead of `python`.)

## 5. Sample Input and Output

### Program 1 – `task_manager.py`

**Sample input (typed by the user):** `1` → `Study Python` → `Read chapter 5` → `1` → `2` → `3` → `python` → `4` → `1` → `2` → `7` → `8`

**Output (menus shortened):**
```
===== CLI TASK MANAGER =====
Enter your choice (1-8): 1
--- Add New Task ---
Enter task title: Study Python
Enter task description: Read chapter 5
Select a category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter your choice (1-4): 1
Task added successfully with ID 1.

Enter your choice (1-8): 2
--- All Tasks ---
----------------------------------------
ID          : 1
Title       : Study Python
Description : Read chapter 5
Category    : Study
Status      : Pending
----------------------------------------

Enter your choice (1-8): 3
--- Search Task ---
Enter task ID or title to search: python
1 task(s) found:
(task details shown)

Enter your choice (1-8): 4
--- Update Task Status ---
Enter task ID: 1
Current status of 'Study Python': Pending
Select new status:
  1. Pending
  2. Completed
Enter your choice (1-2): 2
Task 1 status updated to Completed.

Enter your choice (1-8): 7
--- Task Count ---
Total tasks     : 1
Pending tasks   : 0
Completed tasks : 1

Enter your choice (1-8): 8
Thank you for using CLI Task Manager. Goodbye!
```

### Program 2 – `task_summary_analyzer.py`

**Sample input:** `3` → (`Python Lab`, `study`, `pending`) → (`Team Report`, `Work`, `completed`) → (`Gym`, `Health`, `Pending`)

**Output:**
```
===== TASK SUMMARY REPORT =====
Total tasks          : 3
Completed tasks      : 1
Pending tasks        : 2
Completion percentage: 33.33%

Tasks in each category:
  Study    : 1
  Work     : 1
  Personal : 0
  Health   : 1

Pending tasks:
  1. Python Lab (Study)
  2. Gym (Health)

Completed tasks:
  1. Team Report (Work)
===============================
```

### Output Images (SVG)

These SVG images were generated from the real output of the programs. They are stored in the `svg-assets/` folder and linked here.

**Program 1 – normal run (add, display, search, update, count, exit)**

![task_manager.py - sample run](svg-assets/program1_sample_sample_run.svg)

**Program 1 – validation (empty input, invalid category, invalid ID)**

![task_manager.py - validation](svg-assets/program1_sample_validation.svg)

**Program 2 – summary report**

![task_summary_analyzer.py - sample run](svg-assets/program2_sample_sample_run.svg)

**Program 2 – validation (invalid count, empty title, invalid category/status)**

![task_summary_analyzer.py - validation](svg-assets/program2_sample_validation.svg)

**Program 2 – zero tasks**

![task_summary_analyzer.py - zero tasks](svg-assets/program2_sample_zero_tasks.svg)

## 6. Unit Cases & Test Cases with Test Results

All tests below were executed by running the programs with the listed inputs. Result: all passed.

### Program 1 – `task_manager.py`

| ID | Test Scenario | Type | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| T1 | Add a valid task | Valid | Title `Study Python`, desc `Read chapter 5`, category 1 | Task added with ID 1, status Pending | "Task added successfully with ID 1"; task shown as Pending | Pass |
| T2 | Empty title and empty description | Invalid | Empty title, then `Title`; empty description, then `Desc` | Error shown, input re-asked, task then added | "Input cannot be empty" shown; task added after valid input | Pass |
| T3 | Invalid category | Invalid | Category `9`, then `abc`, then `2` | "Invalid choice" shown; re-asked until valid | Error shown twice; task added in Work | Pass |
| T4 | View tasks when list is empty | Boundary | Menu `2` on fresh start | "No tasks available." | "No tasks available." | Pass |
| T5 | Search existing task (by ID) | Valid | ID `1` | Task details displayed | "1 task(s) found" with details | Pass |
| T5b | Search existing task (by title) | Valid | `python` | Task details displayed | "1 task(s) found" | Pass |
| T6 | Search non-existing task | Invalid | ID `99`, title `xyz` | "Task not found." | "Task not found." (both) | Pass |
| T7 | Update task status | Valid | ID `1`, status `2` | Status becomes Completed | "updated to Completed"; list shows Completed | Pass |
| T8 | Update with invalid ID / status | Invalid | ID `99`; ID `abc`; ID `1` with status `7` then `2` | Errors shown; invalid status re-asked | All errors shown; final update succeeded | Pass |
| T9 | Delete a task | Valid | ID `1` | Confirmation message; task removed | "deleted successfully"; list then empty | Pass |
| T10 | Delete with invalid / missing ID | Invalid | ID `99`; ID `abc` | Error messages, no crash | "No task found with ID 99"; "must be a positive whole number" | Pass |
| T11 | Invalid menu option | Invalid | `xyz`, `0`, empty | "Invalid menu choice" and menu shown again | Error shown, program continued | Pass |
| T12 | Exit the application | Valid | `8` | Goodbye message, program ends | "Thank you ... Goodbye!" | Pass |
| T13 | Display tasks by category | Valid | Health, then Study | Only tasks of chosen category shown | Only matching tasks displayed | Pass |
| T14 | Count tasks | Valid | 2 tasks, 1 completed | Total 2, Pending 1, Completed 1 | Total 2, Pending 1, Completed 1 | Pass |
| T15 | Unique ID after deletion | Boundary | Add, delete ID 1, add again | New task gets ID 2 (IDs are not reused) | "added successfully with ID 2" | Pass |

#### Program 1 – Test Output Images (SVG)

**T1 – Add a valid task**

![T1 output - add valid](svg-assets/program1_T1_add_valid.svg)

**T2 – Empty title and empty description**

![T2 output - empty title/desc](svg-assets/program1_T2_empty_title_desc.svg)

**T3 – Invalid category**

![T3 output - invalid category](svg-assets/program1_T3_invalid_category.svg)

**T4 – View tasks when list is empty**

![T4 output - empty list](svg-assets/program1_T4_empty_list.svg)

**T5 – Search existing task (by ID)**

![T5 output - search by ID](svg-assets/program1_T5_search_by_id.svg)

**T5b – Search existing task (by title)**

![T5b output - search by title](svg-assets/program1_T5b_search_by_title.svg)

**T6 – Search non-existing task**

![T6 output - search missing](svg-assets/program1_T6_search_missing.svg)

**T7 – Update task status**

![T7 output - update](svg-assets/program1_T7_update.svg)

**T8 – Update with invalid ID / status**

![T8 output - update bad id/status](svg-assets/program1_T8_update_bad_id_status.svg)

**T9 – Delete a task**

![T9 output - delete](svg-assets/program1_T9_delete.svg)

**T10 – Delete with invalid / missing ID**

![T10 output - delete bad id](svg-assets/program1_T10_delete_bad_id.svg)

**T11 – Invalid menu option**

![T11 output - invalid menu](svg-assets/program1_T11_invalid_menu.svg)

**T12 – Exit the application**

![T12 output - exit](svg-assets/program1_T12_exit.svg)

**T13 – Display tasks by category**

![T13 output - by category](svg-assets/program1_T13_by_category.svg)

**T14 – Count tasks**

![T14 output - count](svg-assets/program1_T14_count.svg)

**T15 – Unique ID after deletion**

![T15 output - ids unique after delete](svg-assets/program1_T15_ids_unique_after_delete.svg)

### Program 2 – `task_summary_analyzer.py`

| ID | Test Scenario | Type | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| P1 | Multiple valid tasks | Valid | 3 tasks (1 completed, 2 pending) | Total 3, Completed 1, Pending 2, 33.33% | Matches expected | Pass |
| P2 | Zero tasks | Boundary | `0` | "No tasks to analyze" message | Message shown, no crash | Pass |
| P3 | Empty task title | Invalid | Empty and spaces-only title, then `Task` | Error shown, title re-asked | "Task title cannot be empty"; 1 task recorded | Pass |
| P4 | Invalid category / status | Invalid | Category `Sports`, `Fun`, `Study`; status `done`, `Completed` | Errors shown, values re-asked | "Invalid input" shown; task recorded, 100.00% | Pass |
| P5 | All tasks completed | Boundary | 2 completed tasks | 100% completion, pending list `None` | 100.00%; Pending: None | Pass |
| P6 | All tasks pending | Boundary | 2 pending tasks | 0% completion, completed list `None` | 0.00%; Completed: None | Pass |
| P7 | Mixture of completed and pending | Valid | 4 tasks (2 completed, 2 pending) | 50.00% | 50.00% | Pass |
| P8 | Multiple tasks in same category | Valid | 3 tasks in Study | Study: 3, Work: 0 | Study: 3, Work: 0 | Pass |
| P9 | Invalid number of tasks | Invalid | `abc`, `-2`, `1` | Error for non-number and negative, then accepts 1 | Both errors shown; 1 task analyzed | Pass |

#### Program 2 – Test Output Images (SVG)

**P1 – Multiple valid tasks**

![P1 output - multi valid](svg-assets/program2_P1_multi_valid.svg)

**P2 – Zero tasks**

![P2 output - zero tasks](svg-assets/program2_P2_zero_tasks.svg)

**P3 – Empty task title**

![P3 output - empty title](svg-assets/program2_P3_empty_title.svg)

**P4 – Invalid category / status**

![P4 output - invalid cat/status](svg-assets/program2_P4_invalid_cat_status.svg)

**P5 – All tasks completed**

![P5 output - all completed](svg-assets/program2_P5_all_completed.svg)

**P6 – All tasks pending**

![P6 output - all pending](svg-assets/program2_P6_all_pending.svg)

**P7 – Mixture of completed and pending**

![P7 output - mixed](svg-assets/program2_P7_mixed.svg)

**P8 – Multiple tasks in same category**

![P8 output - same category](svg-assets/program2_P8_same_category.svg)

**P9 – Invalid number of tasks**

![P9 output - invalid count](svg-assets/program2_P9_invalid_count.svg)

## 7. Author Details

- **Name:** Aqsa Almas
- **GitHub Username:** `<AqsaAlmas>`
- **GitHub Repository URL:** `https://github.com/<your-github-username>/python-cli-task-manager`
- **Email Address:** `<aqsaalmas24@gmail.com>`
