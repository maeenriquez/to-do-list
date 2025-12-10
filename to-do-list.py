import csv
from datetime import datetime
import os


script_path = os.path.dirname(os.path.abspath(__file__))  # directory of the script
tdl_file = os.path.join(script_path, "to-do-list.csv")  # path to to-do-list.csv

# Function containing the main logic of the program
def main():
    print("------- TO-DO-LIST PROJECT -------")
    create_file()
    print("\nEnter 'add' if you want to add a task,")
    print("'complete' if you completed the task,")
    print("'remove' if you want to remove a task,")
    print("'show' if you want to see your active or completed tasks,")
    print("'exit' if you want to exit this program.")

    while True:
        action = input("\nWhat would you like to do? ")
        print
        if action not in ["add", "complete", "remove", "show", "exit"]:
            print("Invalid input. Please try again.")
        else:
            if action.lower() == "add":
                task = input("Enter task: ")
                end_date = input("Enter estimated end date (MM/DD/YY): ")
                add_task(end_date, task)
            elif action.lower() == "complete":
                task_num = input("Enter the task number of the task that you have completed: ")
                complete_task(task_num)
            elif action.lower() == "remove":
                task_num = input("Enter the task number of the task that you want to remove: ")
                remove_task(task_num)
            elif action.lower() == "show":
                task_type = input("What would you like to see? Active/Completed: ")
                show_tasks(task_type.lower())
            elif action.lower() == "exit":
                break
            

# Function that creates the csv file if file does not exist
def create_file():
    try:
        open(tdl_file).close()
    except FileNotFoundError:
        with open(tdl_file, "w", newline="") as file:
            file.write("task_num,start_date,end_date,task,task_type\n")


# Function that shows the list of tasks added to the file
def show_tasks(task_type="active"):
    tasks = []
    with open(tdl_file, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tasks.append({"task_num": row["task_num"], "start_date": row["start_date"], "end_date": row["end_date"], "task": row["task"], "task_type": row["task_type"]})
    if tasks:
        task_title = "Active Tasks" if task_type == "active" else "Completed Tasks" if task_type == "completed" else ""
        print("{:<10} {:<15} {:<15} {:<50}".format("Task No.", "Start Date", "End Date", task_title))
        for task in tasks:
            if task["task_type"] == task_type.strip().lower():
                print("{:<10} {:<15} {:<15} {:<50}".format(task["task_num"], task["start_date"], task["end_date"], task["task"]))
    else:
        print("No tasks to view yet.")


# Function that adds a task and its estimated end date to the file
def add_task(end_date, task):
    if tdl_file:
        with open(tdl_file, newline="") as file:
            reader = csv.DictReader(file)
            last_task_num = 0
            for row in reader:
                if int(row["task_num"]) > last_task_num:
                    last_task_num = int(row["task_num"])                
    with open(tdl_file, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["task_num", "start_date", "end_date", "task", "task_type"])
        task_num = int(last_task_num) + 1
        start_date = datetime.now().strftime("%m/%d/%y")
        end_date_input = datetime.strptime(end_date, "%m/%d/%y")
        end_date = end_date_input.strftime("%m/%d/%y")
        task_type = "active"
        writer.writerow({"task_num": task_num, "start_date": start_date, "end_date": end_date, "task": task, "task_type": task_type})


# Function that updates a completed task
def complete_task(task_num):
    tasks = []
    with open(tdl_file, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if int(row["task_num"]) == int(task_num):
                row["task_type"] = "completed"
            tasks.append(row)
    with open(tdl_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["task_num", "start_date", "end_date", "task", "task_type"])
        writer.writeheader()
        writer.writerows(tasks)


# Function that removes a row of task from the file
def remove_task(task_num):
    tasks = []
    with open(tdl_file, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["task_num"] != task_num:
                tasks.append(row)
    with open(tdl_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["task_num", "start_date", "end_date", "task", "task_type"])
        writer.writeheader()
        writer.writerows(tasks)


# Calls the main function
if __name__ == "__main__":
    main()
