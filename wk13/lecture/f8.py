import threading
import time

def task(name):
    print("Running task", name)
    time.sleep(2)


names = "Task1,Task2,Task3".split(",")


threads = []

for name in names:
    threads.append(
        threading.Thread(
            target=task,
            args=(name,)
        )
    )

start = time.perf_counter()

for thread in threads:
    thread.start()
    thread.join()  # force process to wait for the thread to execute

end = time.perf_counter()

print("Execution time", end - start)
