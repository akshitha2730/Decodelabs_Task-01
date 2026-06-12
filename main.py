# To-Do List Application

tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✓" if task["completed"] else "✗"
            print(f"{i}. [{status}] {task['task']}")

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        task_name = input("Enter task: ")
        tasks.append({"task": task_name, "completed": False})
        print("Task added successfully!")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        try:
            task_num = int(input("Enter task number to mark as completed: "))
            tasks[task_num - 1]["completed"] = True
            print("Task marked as completed!")
        except:
            print("Invalid task number!")

    elif choice == "4":
        show_tasks()
        try:
            task_num = int(input("Enter task number to remove: "))
            removed_task = tasks.pop(task_num - 1)
            print(f"Removed task: {removed_task['task']}")
        except:
            print("Invalid task number!")

    elif choice == "5":
        print("Exiting To-Do List. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")