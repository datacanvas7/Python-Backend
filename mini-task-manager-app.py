# Simple Task Manager App (CLI)

# -------------------------------
# Variables & Data Structures
# -------------------------------
tasks = []   # List to store tasks


# -------------------------------
# Functions
# -------------------------------
def add_task():
    name = input("Enter task name: ")
    priority = input("Enter priority (High/Low): ")

    # Dictionary for each task
    task = {
        "name": name,
        "priority": priority
    }

    tasks.append(task)
    print("Task added successfully!\n")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.\n")
        return

    print("\nYour Tasks:")
    
    # Loop
    for i, task in enumerate(tasks):
        print(f"{i+1}. {task['name']} - Priority: {task['priority']}")
    
    print()


def save_tasks():
    # File handling (write)
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(f"{task['name']},{task['priority']}\n")
    
    print("Tasks saved to file!\n")


def load_tasks():
    # File handling (read)
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                name, priority = line.strip().split(",")

                task = {
                    "name": name,
                    "priority": priority
                }

                tasks.append(task)

        print("Tasks loaded from file!\n")

    except FileNotFoundError:
        print("No saved file found.\n")


# -------------------------------
# Main Program (Loop + Conditions)
# -------------------------------
while True:
    print("===== Task Manager =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Save Tasks")
    print("4. Load Tasks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Conditions
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        save_tasks()
    elif choice == "4":
        load_tasks()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.\n")