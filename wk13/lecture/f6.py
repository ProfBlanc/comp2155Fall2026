import time

def task(name):
    print("Running task", name)
    time.sleep(2)


names = "Task1,Task2,Task3".split(",")

start = time.perf_counter()

for name in names:
    task(name)

end = time.perf_counter()

print("Execution time", end - start)
