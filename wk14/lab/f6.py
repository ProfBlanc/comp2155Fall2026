"""
ThreadPoolExecutor
    max_workers = maximum number of threads to use

Semaphore
    max number of concurrent processes

"""
from devices import *
import threading
from netmiko import ConnectHandler

semaphore = threading.Semaphore(2)  # limit to max 2 concurrent processes

#semaphore.acquire()
#semaphore.release()

def connect(router):
    host = router['host']
    with semaphore:
        try:
            print("Connecting to host", host)
            connection = ConnectHandler(**router)
            print("#" * 20)
            connection.disconnect()
        except Exception as error:
            print("host", host, "error", error)

threads = []
for router in routers:
    threads.append(
        threading.Thread(
            target=connect,
            args=(router,),
        )
    )
    threads[-1].start()

for thread in threads:
    thread.join()
