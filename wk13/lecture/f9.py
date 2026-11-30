import threading

def action():
    print(threading.current_thread().name)

threads = []
for _ in range(5):
    threads.append(
        threading.Thread(name="MyCustomThread", target=action)
    )

# how many threads are running in this example
