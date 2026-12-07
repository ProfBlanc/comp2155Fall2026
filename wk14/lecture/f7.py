# repetitive background tasks (unlimited)
import threading, time


def task():
    while True:
        print("Task running...")
        time.sleep(1)

t = threading.Thread(target=task, daemon=True)
t.start()

# thread t is daemon and  continually runs as long as caller (main thread) is active (has not terminated)
time.sleep(5)
print("End of program, the daemon stops now")