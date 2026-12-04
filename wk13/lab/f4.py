import threading
import time

current = threading.current_thread()

"""
start vs run

I don't get it?
    start = create a new thread
    run = run a task on the current thread

imagine you are a small business owner
and you have a bunch of tasks to accomplish
    bunch of tasks = to-do list
    

start()     get an employee to execute these tasks
run()       YOU, yourself complete these tasks

run()       executes the thread on the current (most likely main) thread

"""

print(current.name)
print(current.is_alive())

def worker():
    print("Start")
    time.sleep(5)
    print("Finish")

t1 = threading.Thread(target=worker)
print("Before start() call",t1.is_alive())
t1.start()
print("After start() call", t1.is_alive())
t1.join()
print("After join() call", t1.is_alive())