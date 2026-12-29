def task(taskCount):
    if taskCount == 0 :
        print("Task is Done")
        return

    print(f"Processing task {taskCount}.....")
    task(taskCount-1)

task(51)
