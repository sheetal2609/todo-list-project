import json
import os
from datetime import datetime

DATA_FILE = "todos.json"

def load_todos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(DATA_FILE, "w") as f:
        json.dump(todos, f, indent=4)

def add_task(todos):
    print("\n--- ADD NEW TASK ---")
    title = input("Task title: ").strip()
    priority = input("Priority (High/Medium/Low): ").strip().capitalize()
    due_date = input("Due date (DD-MM-YYYY) or press Enter to skip: ").strip()

    task = {
        "id": len(todos) + 1,
        "title": title,
        "priority": priority,
        "due_date": due_date if due_date else "No deadline",
        "status": "Pending",
        "created_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    todos.append(task)
    save_todos(todos)
    print(f"✅ Task '{title}' added successfully!")

def view_tasks(todos):
    print("\n--- ALL TASKS ---")
    if not todos:
        print("❌ No tasks found!")
        return

    for task in todos:
        status_icon = "✅" if task["status"] == "Completed" else "⏳"
        print(f"\n  [{task['id']}] {status_icon} {task['title']}")
        print(f"       Priority : {task['priority']}")
        print(f"       Due Date : {task['due_date']}")
        print(f"       Status   : {task['status']}")

    total = len(todos)
    done = sum(1 for t in todos if t["status"] == "Completed")
    print(f"\n  Total: {total} | Done: {done} | Pending: {total - done}")

def complete_task(todos):
    print("\n--- MARK TASK COMPLETE ---")
    view_tasks(todos)
    if not todos:
        return

    try:
        task_id = int(input("\nEnter Task ID to mark complete: "))
        for task in todos:
            if task["id"] == task_id:
                task["status"] = "Completed"
                save_todos(todos)
                print(f"✅ Task '{task['title']}' marked as completed!")
                return
        print("❌ Task not found!")
    except ValueError:
        print("❌ Invalid ID!")

def delete_task(todos):
    print("\n--- DELETE TASK ---")
    view_tasks(todos)
    if not todos:
        return

    try:
        task_id = int(input("\nEnter Task ID to delete: "))
        for i, task in enumerate(todos):
            if task["id"] == task_id:
                confirm = input(f"Delete '{task['title']}'? (yes/no): ").strip().lower()
                if confirm == "yes":
                    todos.pop(i)
                    # Re-number IDs
                    for j, t in enumerate(todos):
                        t["id"] = j + 1
                    save_todos(todos)
                    print("✅ Task deleted successfully!")
                else:
                    print("❌ Deletion cancelled.")
                return
        print("❌ Task not found!")
    except ValueError:
        print("❌ Invalid ID!")

def view_by_priority(todos):
    print("\n--- TASKS BY PRIORITY ---")
    if not todos:
        print("❌ No tasks found!")
        return

    for priority in ["High", "Medium", "Low"]:
        tasks = [t for t in todos if t["priority"] == priority]
        if tasks:
            print(f"\n  🔴 {priority} Priority:" if priority == "High" else
                  f"\n  🟡 {priority} Priority:" if priority == "Medium" else
                  f"\n  🟢 {priority} Priority:")
            for t in tasks:
                icon = "✅" if t["status"] == "Completed" else "⏳"
                print(f"    [{t['id']}] {icon} {t['title']} — Due: {t['due_date']}")

def main():
    print("=" * 45)
    print("        TO-DO LIST APPLICATION")
    print("        Created by: sheetal2609")
    print("=" * 45)

    todos = load_todos()

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. View by Priority")
        print("6. Exit")

        choice = input("\nEnter choice (1-6): ").strip()

        if choice == "1":
            add_task(todos)
        elif choice == "2":
            view_tasks(todos)
        elif choice == "3":
            complete_task(todos)
        elif choice == "4":
            delete_task(todos)
        elif choice == "5":
            view_by_priority(todos)
        elif choice == "6":
            print("\n✅ Goodbye!")
            break
        else:
            print("❌ Invalid choice! Enter 1-6.")

if __name__ == "__main__":
    main()
