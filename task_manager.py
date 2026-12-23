
class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description

    def display(self):
        print("Task ID:", self.task_id)
        print("Title:", self.title)
        print("Description:", self.description)
        print("----------------------------")


tasks = []
task_id = 1


def create_task():
    global task_id

    title = input("Enter task title: ")
    description = input("Enter task description: ")

    new_task = Task(task_id, title, description)
    tasks.append(new_task)

    print("Task created successfully!")
    task_id += 1


def read_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\n======= YOUR TASKS =======")
        for task in tasks:
            task.display()


def update_task():
    if len(tasks) == 0:
        print("No tasks available to update.")
        return

    read_tasks()
    search_id = int(input("Enter Task ID to update: "))

    for task in tasks:
        if task.task_id == search_id:
            task.title = input("Enter new title: ")
            task.description = input("Enter new description: ")
            print("Task updated successfully!")
            return

    print("Task ID not found.")


def delete_task():
    if len(tasks) == 0:
        print("No tasks available to delete.")
        return

    read_tasks()
    search_id = int(input("Enter Task ID to delete: "))

    for task in tasks:
        if task.task_id == search_id:
            tasks.remove(task)
            print("Task deleted successfully!")
            return

    print("Task ID not found.")


while True:
    
    print("       COGNIFYZ TASK MANAGER")
    
    print("1. Create Task")
    print("2. Read Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_task()

    elif choice == "2":
        read_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Thank you for using Task Manager!")
        break

    else:
        print("Invalid choice! Please try again.")
