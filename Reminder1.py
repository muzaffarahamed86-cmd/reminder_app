import json
from datetime import datetime
import os

FILE_NAME = "tasks.json"
reminders = []

# ---------------- File Handling ----------------
def load_tasks():
    """Load tasks from JSON file if it exists."""
    global reminders
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            try:
                reminders = json.load(f)
            except json.JSONDecodeError:
                reminders = []
    else:
        reminders = []

def save_tasks():
    """Save tasks to JSON file."""
    with open(FILE_NAME, "w") as f:
        json.dump(reminders, f, indent=4)

# ---------------- Task Management ----------------
def add_new_task():
    """Add a new reminder task with date, priority, and status."""
    task = input("Enter the task description: ").strip()
    
    # Date input and validation
    while True:
        date_input = input("Enter the due date (DDMMYYYY): ").strip()
        try:
            date_obj = datetime.strptime(date_input, "%d%m%Y")
            date_formatted = date_obj.strftime("%d-%m-%Y")
            break
        except ValueError:
            print("❌ Invalid date format. Please enter as DDMMYYYY.")
    
    # Priority input
    priority_map = {"h": "High", "high": "High",
                    "m": "Medium", "medium": "Medium",
                    "l": "Low", "low": "Low"}
    
    while True:
        priority_input = input("Enter priority (H/h for High, M/m for Medium, L/l for Low): ").strip().lower()
        if priority_input in priority_map:
            priority = priority_map[priority_input]
            break
        else:
            print("❌ Invalid priority. Only H/h, M/m, L/l or High/Medium/Low are allowed.")
    
    reminders.append({
        "task": task,
        "date": date_formatted,
        "priority": priority,
        "status": "Pending"
    })
    save_tasks()
    print("✅ Task added successfully.")

def color_priority(priority, text):
    """Return colored text based on priority."""
    if priority == "High":
        return f"\033[91m{text}\033[0m"   # Red
    elif priority == "Medium":
        return f"\033[93m{text}\033[0m"   # Yellow
    elif priority == "Low":
        return f"\033[92m{text}\033[0m"   # Green
    else:
        return text

def view_tasks():
    """View all reminder tasks with status and overdue highlighting."""
    if not reminders:
        print("No tasks available.")
        return
    
    print("\n📋 Reminder Tasks:")
    today = datetime.today().date()
    for idx, reminder in enumerate(reminders, start=1):
        due_date = datetime.strptime(reminder['date'], "%d-%m-%Y").date()
        overdue = "⚠️ Overdue" if due_date < today and reminder['status'] == "Pending" else ""
        priority_text = color_priority(reminder['priority'], reminder['priority'])
        print(f"{idx}. {reminder['task']} - Due: {reminder['date']} - Priority: {priority_text} - Status: {reminder['status']} {overdue}")

def delete_task():
    """Delete a reminder task by its number."""
    view_tasks()
    if not reminders:
        return
    try:
        task_num = int(input("Enter the task number to delete: "))
        if 1 <= task_num <= len(reminders):
            removed = reminders.pop(task_num - 1)
            save_tasks()
            print(f"✅ Removed task: {removed['task']}")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def mark_task_completed():
    """Mark a reminder task as completed."""
    view_tasks()
    if not reminders:
        return
    try:
        task_num = int(input("Enter the task number to mark as completed: "))
        if 1 <= task_num <= len(reminders):
            reminders[task_num - 1]['status'] = "Completed"
            save_tasks()
            print(f"✅ Task marked as completed: {reminders[task_num - 1]['task']}")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def check_due_tasks():
    """Check and display pending tasks due today."""
    today = datetime.today().date()
    # Only include tasks that are pending and due today
    today_tasks = [task for task in reminders 
                   if datetime.strptime(task['date'], "%d-%m-%Y").date() == today 
                   and task['status'] == "Pending"]
    
    if not today_tasks:
        print("🎉 No pending tasks due today!")
        return
    
    print("\n📌 Pending Tasks Due Today:")
    for idx, reminder in enumerate(today_tasks, start=1):
        priority_text = color_priority(reminder['priority'], reminder['priority'])
        print(f"{idx}. {reminder['task']} - Priority: {priority_text} - Status: {reminder['status']}")


# ---------------- Main Program ----------------
def main():
    load_tasks()  # Load tasks at startup
    while True:
        print("\n--- Reminder App ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task Completed")
        print("5. Check Today's Tasks")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_new_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            mark_task_completed()
        elif choice == "5":
            check_due_tasks()
        elif choice == "6":
            print("Exiting Reminder App. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter a number from 1 to 6.")

if __name__ == "__main__":
    main()
