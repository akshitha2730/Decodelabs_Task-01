# Decodelabs_Task-01
# 📝 To-Do List Application

## 📌 Project Overview

The To-Do List Application is a simple command-line task management system developed using Python. It allows users to create, track, update, and delete tasks through an interactive menu-driven interface.

This project is designed for beginners to practice Python fundamentals such as data structures, functions, loops, conditionals, exception handling, and user input processing.

---

## 🎯 Objective

The main objective of this project is to help users organize their daily activities by maintaining a list of tasks and tracking their completion status.

---

## 🚀 Features

### ✅ Add Tasks
Users can add new tasks to the to-do list.

### ✅ View Tasks
Displays all existing tasks along with their completion status.

### ✅ Mark Tasks as Completed
Allows users to mark a selected task as completed.

### ✅ Remove Tasks
Deletes a selected task from the list.

### ✅ User-Friendly Interface
Simple menu-driven interaction through the command line.

### ✅ Error Handling
Handles invalid inputs and prevents application crashes.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python 3 | Programming Language |
| Lists | Store tasks |
| Dictionaries | Store task details and status |
| Functions | Code reusability |
| Loops | Continuous menu execution |
| Exception Handling | Error management |

---

## 📂 Project Structure

```
ToDoList/
│
├── todo.py
├── README.md
│
└── screenshots/
    └── sample-output.png
```

---

## ⚙️ How the Application Works

### Step 1: Start the Application

When the program runs, a menu is displayed:

```text
===== TO-DO LIST =====

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Remove Task
5. Exit
```

---

### Step 2: Add a Task

The user selects option **1** and enters a task.

Example:

```text
Enter task: Complete Python Assignment

Task added successfully!
```

The task is stored in the list as:

```python
{
    "task": "Complete Python Assignment",
    "completed": False
}
```

---

### Step 3: View Tasks

Selecting option **2** displays all tasks.

Example:

```text
Your Tasks:

1. [✗] Complete Python Assignment
2. [✓] Submit Report
```

Where:

- ✗ = Not Completed
- ✓ = Completed

---

### Step 4: Mark a Task as Completed

Selecting option **3** allows users to mark a task as completed.

Example:

```text
Enter task number to mark as completed: 1

Task marked as completed!
```

Output:

```text
1. [✓] Complete Python Assignment
```

---

### Step 5: Remove a Task

Selecting option **4** removes a task.

Example:

```text
Enter task number to remove: 1

Removed task: Complete Python Assignment
```

---

### Step 6: Exit Application

Selecting option **5** closes the application.

Example:

```text
Exiting To-Do List. Goodbye!
```

---

## 🧩 Code Explanation

### Task Storage

Tasks are stored in a Python list.

```python
tasks = []
```

Each task is represented as a dictionary.

```python
{
    "task": "Learn Python",
    "completed": False
}
```

---

### Display Function

```python
def show_tasks():
```

This function displays all tasks and their completion status.

---

### Main Loop

```python
while True:
```

Runs continuously until the user selects Exit.

---

### Exception Handling

```python
try:
    task_num = int(input())
except:
    print("Invalid task number!")
```

Prevents crashes when users enter invalid input.

---

## 💻 Sample Execution

```text
===== TO-DO LIST =====

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Remove Task
5. Exit

Enter your choice (1-5): 1

Enter task: Learn Python

Task added successfully!

===== TO-DO LIST =====

Enter your choice (1-5): 2

Your Tasks:

1. [✗] Learn Python

Enter your choice (1-5): 3

Enter task number to mark as completed: 1

Task marked as completed!

Your Tasks:

1. [✓] Learn Python
```

---

## 📚 Concepts Learned

This project demonstrates:

- Python Lists
- Python Dictionaries
- Functions
- Loops
- Conditional Statements
- User Input Handling
- Exception Handling
- Data Management
- Command-Line Application Development

---

## 🔮 Future Enhancements

The project can be improved by adding:

### 📁 File Storage
Save tasks permanently using JSON or text files.

### 🗄️ Database Integration
Store tasks using SQLite.

### 🎨 GUI Version
Build a graphical interface using Tkinter.

### 🌐 Web Application
Convert the project into a web app using Flask or Django.

### ⏰ Task Reminders
Add deadlines and reminder notifications.

### ⭐ Priority Levels
Assign priorities such as High, Medium, and Low.

---

## 📈 Skills Demonstrated

- Python Programming
- Problem Solving
- Data Structures
- Application Design
- Error Handling
- Software Development Fundamentals

---

## 📜 License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project for educational and personal purposes.

---

## ⭐ Support

If you found this project useful:

- Star the repository ⭐
- Fork the project 🍴
- Share with others 🚀

Happy Coding! 🎉
