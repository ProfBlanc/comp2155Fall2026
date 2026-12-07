"""
Alternative for shared resources is using a Queue
Queue = data structure
FIFO    first in, first out
"""

import threading
import queue

def calculate(n1, n2):
    result = n1 + n2
    # add result to a queue
    # to add value to the queue, you PUT the value in the queue
    results_queue.put(result)

results_queue = queue.Queue()

t = threading.Thread(target=calculate,
                     args=(10,20))
t.start()
t.join()
# to retrieve the value of a queue, you GET the value
if not results_queue.empty():
    print("Result=", results_queue.get())
else:
    print("No result")

# len(results_queue)  => determines how many values are on queue