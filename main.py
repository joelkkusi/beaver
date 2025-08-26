import os


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


clear()

tasks = []
task_id = 1

while True:
    print("To Do List")
    print("\n1. Add Task"
          "\n2. Remove Task"
          "\n3. Display Task"
          "\n4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        task_name = input("Enter Task Name: ")
        task_desc = input("Enter Task Description: ")
        tasks.append({"id": task_id, "name": task_name, "description": task_desc})
        task_id += 1
        clear()
    elif choice == "2":
        if not tasks:
            print("No tasks to remove.")
        else:
            for task in tasks:
                print(f"id: {task['id']}"
                      f"\nName: {task['name']}"
                      f"\nDescription: {task['description']}\n")
            try:
                task_to_delete = int(input("Enter task id: "))
                found = False
                for task in tasks:
                    if task['id'] == task_to_delete:
                        tasks.remove(task)
                        print(f"Task {task_to_delete} removed.")
                        found = True
                        break
                if not found:
                    print("Task ID not found.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    elif choice == "3":
        if not tasks:
            print("No tasks to display.")
        else:
            for task in tasks:
                print(f"\nid: {task['id']}"
                      f"\nName: {task['name']}"
                      f"\nDescription: {task['description']}\n")
    elif choice == "4":
        break
