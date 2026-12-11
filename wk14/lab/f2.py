# repeatedly run commands
import threading
from netmiko import ConnectHandler
from devices import routers
from time import sleep

commands = [
    "show version",
    "show running-config",
    # add more commands here
]

def monitoring(router):
    host = router['host']
    connection = None
    try:
        connection = ConnectHandler(**router)
        while True:
            for command in commands:
                print("Host:", host, ",command:", command,
                      "Output:", connection.send_command(command))
            sleep(10)  # 15, 20. run every X seconds
    except Exception as error:
        print("Error on host", host, ":", error)
    finally:
        if connection is not None:
            connection.disconnect()

threads = []

for router in routers:
    threads.append(
        threading.Thread(target=monitoring, args=(router,), daemon=True)
    )

for thread in threads:
    thread.start()

input("Press enter key to exit...")

try:
    for thread in threads:
        thread.join()
except KeyboardInterrupt:
    print("Exiting...")