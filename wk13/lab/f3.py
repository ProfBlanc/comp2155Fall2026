import threading, time

def employee(name, task, duration):
    print(name, "started task of", task)
    time.sleep(duration)
    print(name, "has finished the task of", task)


tasks = [
threading.Thread(target=employee, args=("John", "Write report", 3)),
threading.Thread(target=employee, args=("Mary", "Submit assignment", 2)),
threading.Thread(target=employee, args=("Bob", "Finalize Deal", 5))
]

for task in tasks:
    task.start()

print("All tasks processed")