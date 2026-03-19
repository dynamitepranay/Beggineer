import json
import os

# Constants
TASKS_FILE = "tasks.json"

def load_tasks():
    """
    Loads tasks from the JSON file.
    Returns a list of tasks. If file doesn't exist or is corrupted, returns an empty list.
    """
    if not os.path.exists(TASKS_FILE):
        return []
    
    try:
        with open(TASKS_FILE, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Error loading tasks: {e}")
        return []

def save_tasks(tasks):
    """
    Saves the list of tasks to the JSON file.
    """
    try:
        with open(TASKS_FILE, 'w') as file:
            json.dump(tasks, file, indent=4)
    except IOError as e:
        print(f"Error saving tasks: {e}")

def add_task(tasks):
    """
    Prompts user for task details and adds it to the list.
    """
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return

    # Generate a unique ID
    if tasks:
        new_id = max(task['id'] for task in tasks) + 1
    else:
        new_id = 1
    
    new_task = {
        "id": new_id,
        "title": title,
        "completed": False
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added successfully.")

def view_tasks(tasks):
    """
    Displays all tasks in a readable format.
    """
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n--- To-Do List ---")
    print(f"{'ID':<5} {'Status':<10} {'Title'}")
    print("-" * 30)
    for task in tasks:
        status = "Done" if task['completed'] else "Pending"
        print(f"{task['id']:<5} {status:<10} {task['title']}")
    print("-" * 30)

def complete_task(tasks):
    """
    Marks a task as completed based on its ID.
    """
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("\nEnter task ID to mark as done: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    found = False
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            found = True
            break
    
    if found:
        save_tasks(tasks)
        print("Task marked as completed.")
    else:
        print("Task ID not found.")

def delete_task(tasks):
    """
    Deletes a task based on its ID.
    """
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("\nEnter task ID to delete: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    initial_count = len(tasks)
    # Filter out the task with the matching ID
    tasks[:] = [task for task in tasks if task['id'] != task_id]
    
    if len(tasks) < initial_count:
        save_tasks(tasks)
        print("Task deleted successfully.")
    else:
        print("Task ID not found.")

def main_menu():
    """
    Displays the main menu options.
    """
    print("\n=== To-Do List Manager ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

def main():
    """
    Main loop for the application.
    """
    tasks = load_tasks()
    
    while True:
        main_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
