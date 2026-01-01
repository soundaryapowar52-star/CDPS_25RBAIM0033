# ==============================
# TO-DO LIST APPLICATION
# ==============================

# File to store tasks
FILE_NAME = "tasks.txt"

# Load tasks from file
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.read().splitlines()
        return tasks
    except FileNotFoundError:
        return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Add a new task
def add_task(tasks):
    task = input("Enter new task: ")
    tasks.append(task)
    print("✅ Task added successfully!")

# View all tasks
def view_tasks(tasks):
    if not tasks:
        print("⚠️ No tasks available.")
    else:
        print("\n📋 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

# Update a task
def update_task(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            choice = int(input("Enter task number to update: "))
            if 1 <= choice <= len(tasks):
                new_task = input("Enter updated task: ")
                tasks[choice - 1] = new_task
                print("✏️ Task updated successfully!")
            else:
                print("❌ Invalid task number.")
        except ValueError:
            print("❌ Please enter a valid number.")

# Delete a task
def delete_task(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            choice = int(input("Enter task number to delete: "))
            if 1 <= choice <= len(tasks):
                removed = tasks.pop(choice - 1)
                print(f"🗑️ Task '{removed}' deleted.")
            else:
                print("❌ Invalid task number.")
        except ValueError:
            print("❌ Please enter a valid number.")

# Main menu
def main():
    tasks = load_tasks()
    
    while True:
        print("\n============================")
        print("     📝 TO-DO LIST MENU     ")
        print("============================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Save Tasks")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("💾 Tasks saved successfully!")
        elif choice == "6":
            save_tasks(tasks)
            print("👋 Exiting... Tasks saved.")
            break
        else:
            print("❌ Invalid choice. Please try again.")

# Run the program
main()
