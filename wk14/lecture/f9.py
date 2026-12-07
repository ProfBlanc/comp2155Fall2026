import threading, time

def task(name, stop_event):
    while not stop_event.is_set():
        print("Task", name, "running...")
        stop_event.wait(1)  #
    print("Task", name, "finished.")


stop_event = threading.Event()
name = "Checker"
t = threading.Thread(target=task, args=(name, stop_event))
t.start()
time.sleep(5)
# triggers the repetitive to stop
stop_event.set()
t.join()
print("Finished")