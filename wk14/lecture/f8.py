import threading, time
# fixed amount of repeated tasks
def task(name, interval, max_repetitions):
    for i in range(max_repetitions):
        print("Task", name, "Execution", i + 1, "of", max_repetitions)
        time.sleep(interval)

t = threading.Thread(target=task, args=("Task 1", 1, 5))
t.start()
print("All done here")
