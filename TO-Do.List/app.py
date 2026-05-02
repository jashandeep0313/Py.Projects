def task():
    tasks = []
    print("Welcome to the To-Do List App!")

    total_tasks = int(input("How many tasks do you want to add? "))
    for i in range(1, total_tasks + 1):
        task_name = input(f"Enter the name of task {i}: ")
        tasks.append(task_name)
    print(f"Today's tasks are\n: {tasks}")

    while True:
        operation = int(
            input("Enter 1-ADD\n2-UPDATE\n3-DELETE\n4-VIEW\n5-EXIT\nStop\n"))

        # Add Task Start from here.

        if operation == 1:
            add = input("Enter the task you want to add: ")
            tasks.append(add)
            print(f"Task '{add}' added successfully!")

        # Update Task Start from here.

        elif operation == 2:
            updated = int(input("Enter the task number you want to update: "))

            if 1 <= updated <= len(tasks):
                up = input("Enter the new task: ")
                tasks[updated - 1] = up
                print(f"Updated task {updated} to '{up}' successfully!")

        # Delete Task Start from here.

        elif operation == 3:
            deleted = int(input("Enter the task number you want to delete: "))
            if 1 <= deleted <= len(tasks):
                removed = tasks.pop(deleted - 1)
                print(f"Deleted task '{removed}' successfully!")

        # View Task Start from here.
         
        elif operation == 4:
            print (f"Today's tasks are: {tasks}")

        # Exit Task Start from here.
        
        elif operation == 5:
            print("Exiting the To-Do List App. Goodbye!")
            break

        else:
            print("Invalid operation. Please try again.")
task()