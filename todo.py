tasks = []

while True:
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added")
    elif choice == "2":
        print("Your tasks:")
        for t in tasks:
            print("-",t)
    elif choice == "3":
        print("Your tasks:")
        for i in range(len(tasks)):
            print(i, "-", tasks[i])
        
        delete = int(input("Enter task number to delete: "))
        if delete < len(tasks):
            task.pop(delete)
            print("Task deleted!")
        else:
            print("Invalid number!")
    elif choice == "4":
        print("Exiting...")
        break
    
    else:
        print("Invalid choice")