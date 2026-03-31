tasks = []

def load_tasks():
    file = open("tasks.txt", "r")
    for line in file:
        tasks.append(line.strip())
    file.close()

def save_tasks():
    file = open("tasks.txt", "w")
    for task in tasks:
        file.write(task + "\n")
    file.close()

def add_task():
    task_name = input("Enter task name: ")
    tasks.append(task_name)
    print("Task added!")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks added!")
    else:
        print("Tasks:")
        for task in tasks:
            print(task + "\n")

def main():
    load_tasks()

    while True:
        print("\n--- To-Do List ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Save & Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            save_tasks()
            break
        else:
            print("Invalid choice!")

main()