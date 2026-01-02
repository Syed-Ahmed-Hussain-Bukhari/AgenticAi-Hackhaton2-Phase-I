class Task:
    def __init__(self, id, title, completed=False):
        self.id = id
        self.title = title
        self.completed = completed

    def __str__(self):
        status = "✓" if self.completed else " "
        return f"[{status}] {self.id}: {self.title}"

tasks = {}
next_id = 1

def add_task(title):
    global next_id
    task = Task(next_id, title)
    tasks[next_id] = task
    next_id += 1
    print(f"Added task: {task}")

def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for task_id in sorted(tasks.keys()):
        print(tasks[task_id])

def update_task(task_id, new_title):
    if task_id not in tasks:
        print("Task not found.")
        return
    tasks[task_id].title = new_title
    print(f"Updated task {task_id}: {tasks[task_id].title}")

def delete_task(task_id):
    if task_id not in tasks:
        print("Task not found.")
        return
    del tasks[task_id]
    print(f"Deleted task {task_id}.")

def mark_task_complete(task_id):
    if task_id not in tasks:
        print("Task not found.")
        return
    tasks[task_id].completed = True
    print(f"Marked task {task_id} as complete.")

def main():
    while True:
        print("\n--- Todo App Menu ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task as complete")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter task title: ")
            add_task(title)
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to update: "))
                new_title = input("Enter new title: ")
                update_task(task_id, new_title)
            except ValueError:
                print("Invalid task ID.")
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(task_id)
            except ValueError:
                print("Invalid task ID.")
        elif choice == '5':
            try:
                task_id = int(input("Enter task ID to mark as complete: "))
                mark_task_complete(task_id)
            except ValueError:
                print("Invalid task ID.")
        elif choice == '6':
            print("Exiting Todo App.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
