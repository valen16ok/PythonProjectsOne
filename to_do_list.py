import json

def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
            return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)

def add_task(tasks):
    task_input = input("Add task: ")
    tasks.append({"task" : task_input, "done" : False})
    save_tasks(tasks)

def view_tasks(tasks):
    for index,task in enumerate(tasks):
        status = "x" if task['done'] else " "
        print(f"{index + 1}. [{status}]{task['task']}")

def mark_done(tasks):
    while True:
        try:
           user_input = int(input("Enter a task's corresponding number to mark it as done (Press 0 to quit): "))
           if  user_input > len(tasks):
                print("Task not available")
                continue
           elif user_input == 0:
               save_tasks(tasks)
               view_tasks(tasks)
               break
           elif user_input < 0:
                print("Invalid input")
                continue
           elif tasks[user_input -1]['done']:
               print("Task is already completed")
               continue
           elif user_input <= len(tasks):
                tasks[user_input - 1]['done'] = True
                save_tasks(tasks)
                print(f"(Task {user_input}) - '{tasks[user_input - 1]['task']}' marked as done.")
           else:
               print("Unexpected Error")
        except ValueError:
            print("Invalid input type")


def update_task(tasks):
    while True:
        try:
            user_input = int(input("Enter the number of the task you want to update (Press 0 to quit): "))
            if user_input > len(tasks):
                print("Task not available")
                continue
            elif user_input == 0:
                save_tasks(tasks)
                view_tasks(tasks)
                break
            elif user_input < 0:
                print("Invalid input")
                continue
            elif user_input <= len(tasks):
                new_task = input(f"Update task: ")
                tasks[user_input - 1]['task'] =  new_task
                print(f"(Task {user_input}) - updated to '{tasks[user_input - 1]['task']}' .")
                continue
            else:
                print("Unexpected error")
        except ValueError:
            print("Invalid input type")

def delete_tasks(tasks):
    while True:
        try:
            user_input = int(input("Enter the corresponding task's number to delete (Press 0 to quit): "))
            if user_input > len(tasks):
                print("Task not available")
                continue
            elif user_input == 0:
                save_tasks(tasks)
                view_tasks(tasks)
                break
            elif user_input < 0:
                print("Invalid input")
                continue
            elif user_input <= len(tasks):
                print(f"(Task {user_input}) - '{tasks[user_input - 1]['task']}' deleted.")
                tasks.pop(user_input - 1)
                continue
            else:
                print("Unexpected error")
        except ValueError:
            print("Invalid input type")


while True:
    tasks = load_tasks()
    try:
        user_input = int(input("""Enter the corresponding number to perform task:
              1. Add task
              2. View tasks
              3. Mark done
              4. Update task
              5. Delete task
              : """))

        if user_input == 0:
            save_tasks(tasks)
            view_tasks(tasks)
            break

        elif user_input < 0:
            print("Invalid input")

        elif user_input == 1:
            add_task(tasks)
        elif user_input == 2:
            view_tasks(tasks)
        elif user_input == 3:
            mark_done(tasks)
        elif user_input == 4:
            view_tasks(tasks)
            update_task(tasks)
        elif user_input == 5:
            delete_tasks(tasks)
        else:
            print("Unexpected error")
    except ValueError:
        print("Invalid Input")

