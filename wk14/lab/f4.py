import threading
from netmiko import ConnectHandler
from devices import routers

count_successful_connections = 0

lock = threading.Lock()

#lock.acquire()  # exclusively reserve access to a resource
# lock.release()  # remove lock

def connect_and_run_commands(router):
    host = router['host']
    connection = None

    global count_successful_connections

    try:
        connection = ConnectHandler(**router)
        with lock:
            count_successful_connections += 1

    except Exception as error:
        print("Error on host", host, ":", error)
    finally:
        if connection is not None:
            connection.disconnect()

threads = []

for router in routers:
    threads.append(
        threading.Thread(target=connect_and_run_commands, args=(router,))
    )
    threads[-1].start()

for thread in threads:
    thread.join()

print(count_successful_connections, "Successful Connections")
