# To-Do List Application (Python)

## Description
A console-based To-Do List application written in Python. The program allows users to add tasks with estimated end dates, mark tasks as completed, remove tasks, and view active or completed tasks. All tasks are stored persistently using a CSV file.

---

## Features
- Add tasks with start date and estimated end date
- Automatically assigns task numbers
- Mark tasks as completed
- Remove tasks from the list
- View active or completed tasks separately
- Persistent storage using a CSV file
- Input validation for user actions

---

## Tech Stack
- **Language:** Python
- **Libraries:** csv, datetime, os
- **Concepts:** File handling, CSV data persistence, lists, dictionaries, functions, loops, conditional logic

---

## Project Structure
- to-do-list.py – main program logic and user interaction
- to-do-list.csv – stores task data (auto-created if not present)

---

## How to Run
1. Run the program in Python 3:
```bash
python to-do-list.py
```
2. Follow the on-screen commands:
- add – add a new task
- complete – mark a task as completed
- remove – remove a task
- show – view active or completed tasks
- exit – exit the program

---

## Notes
- Tasks are saved in to-do-list.csv in the same directory as the script.
- Task numbers are generated automatically and remain consistent.
- Dates follow the MM/DD/YY format.
