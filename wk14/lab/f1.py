import threading
from netmiko import ConnectHandler
from devices import routers

commands = [
    "show version",
    "show running-config",
    # add more commands here
]

def connect_and_run_commands(router):
    host = router['host']
    connection = None
    try:
        connection = ConnectHandler(**router)
        for command in commands:
            print("Host:", host, ",command:", command,
                  "Output:", connection.send_command(command))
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
