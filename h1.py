tasks = []

while True:
    print("1. add task")
    print("2. show tasks")
    print("3. remove task")
    print("4. exit")

    choice = input("chose any of theose")

    if choice.lower() == "exit":
        print("goodbye")
        break

    elif choice == "1":
       task = input("type task")
       task.append_tasks
       print("task added")

    elif choice == "2":
        if len(tasks) == 0:
            print("no task to show")
        else:
            for task in tasks:
                print(task)

    elif choice == "3":
        if len(tasks) == 0:
            print("no tasks to delete")
        else:
            remove = int(input("type task number to delete"))
            if remove >= 1 and remove <= len(tasks):
                task.pop(remove -1)
                print("task deleted")
            else:
                print("invalid task number")

    else:
        print("unknown input")
