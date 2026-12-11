import threading
from netmiko import ConnectHandler
from devices import routers

commands = [
    "show version",
    "show running-config",
    # add more commands here
]

results = {} # keys of hosts, with values of {output, command, error}

def connect_and_run_commands(router):
    host = router['host']
    connection = None
    try:
        connection = ConnectHandler(**router)
        for command in commands:
            results[host] = {
               "command": command,
                "output": connection.send_command(command),
                "error": None
            }

    except Exception as error:
        results[host] = {
            "command": None,
            "output": None,
            error: str(error)
        }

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

for host, data in results.items():
    print(host)
    if data['error'] is not None:
        print(data['command'], ":", data['output'])
    else:
        print("Error:", data['error'])
