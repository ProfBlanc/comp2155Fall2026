import threading

# a thread needs a method to execute
def worker():
    current = threading.current_thread()
    print("Name=", current.name)
    print("Identifier=", current.ident)
    print("Native ID=", current.native_id)
# a thread needs to be created
thread = threading.Thread(
    target=worker,
    args=(),
    name="Worker"
)
# thread needs to be executed (asked to run)
thread.start()

# explicitly wait for thread to finish (optional)
thread.join()