import queue
import threading
from netmiko import ConnectHandler
from devices import routers

commands = [
    "show version",
    "show running-config",
    # add more commands here
]

results = queue.Queue()
def connect_and_run_commands(router):
    host = router['host']
    connection = None
    try:
        connection = ConnectHandler(**router)
        for command in commands:
            results.put({
                "host": host,
                "command": command,
                "output": connection.send_command(command),
                "error": None
            })

    except Exception as error:
        results.put({
            "host": host,
            "command": None,
            "output": None,
            error: str(error)
        })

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

while not results.empty():
    data = results.get()
    for key in data:
        print(key, "=", data[key])
    print("#" * 20)
