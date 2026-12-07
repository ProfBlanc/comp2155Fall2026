import threading, time

time.perf_counter()
# execute tasks for {duration} seconds
def monitor(duration):
    # set the start time
    start = time.monotonic()
    while time.monotonic() - start < duration:
        print("Checking the systems")
        time.sleep(1)

t = threading.Thread(target=monitor, args=(5,))
t.start()
t.join()
print("Monitoring completed")