TO-DO-LIST PROJECT

Project Description:
This project is a Python implementation of a task list application. It allows users to add, view, update, and delete tasks, and stores all task data in a local csv file. Each task includes an automatically assigned task number, a description, a start date, an estimated end date, and a status (active or completed).

Features:
a. add 
The add feature lets the user add a task to the list of tasks, including the estimated end date and automatically tagging it as an active task in the csv file. The program records the start date at the exact moment the task is created. The task will also automatically be assigned a task number which the user can later use to complete and remove their desired tasks. 
b. complete 
The complete feature lets the user mark a chosen task as completed. By entering the specific task number, the program updates the corresponding entry in the CSV file and changes its status from active to completed.
c. remove 
The remove feature allows users to permanently delete a task from the CSV file. After providing the task number, the program locates the corresponding entry and removes it entirely from the data.
d. show
The show feature displays the user's tasks in a clear, table-like format. Users can choose whether they want to view all active tasks or all completed tasks.
e. exit
The exit feature allows the user to close the program. Since the application operates in a loop, repeatedly prompting the user for commands, selecting exit cleanly ends the program whenever the user is ready to stop working with the task list.