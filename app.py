import os 

def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    if not os.path.exists("tasks.txt"):
        return[]
    with open("tasks.txt", "r") as file:
        return[line.strip() for line in file.readlines()]

tasks = load_tasks()

while True:
    print("\n--- To-Do List Menu ---\n")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Delete a task")
    print("4. Quit")

    user_input = input("Enter the #: ")

    if user_input == "1":
        if not tasks:
            print("The tasks list is empty, add a task first! ")
        else:
            print("\nTasks:")
            for index, task in enumerate(tasks):
               print(f"{index + 1}. {task}") 
    
    elif user_input == "2":
        new_task = input("Enter the task: ")
        tasks.append(new_task)
        save_tasks(tasks)

    elif user_input == "3":
        if not tasks:
            print("The tasks list is empty, add a task first! ")
        else:
            for index, task in enumerate(tasks):
               print(f"{index + 1}. {task}") 
            task_num = int(input("Which task number to delete? "))
            tasks.pop(task_num - 1)
        save_tasks(tasks)

    elif user_input == "4":
        print("Better complete those tasks!!! \n")
        break
    
    else:
        print("Invalid option, try again! \n")