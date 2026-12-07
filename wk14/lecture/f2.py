import threading

# reference data type.
# virtual memory location is reserved to store values of the dictionary below
results = {}  # one key = answer

def calculate(n1, n2, operation):
    result = n1 + n2
    if operation == "add":
        pass
    elif operation == "sub":
        result = n1 - n2
    elif operation == "mul":
        result = n1 * n2
    elif operation == "div":
        result = n1 / n2

    results[operation] = result

threads = []
threads.append(threading.Thread(target=calculate, args=(10, 20, "add")))
threads.append(threading.Thread(target=calculate, args=(10, 20, "sub")))
threads.append(threading.Thread(target=calculate, args=(10, 20, "mul")))
threads.append(threading.Thread(target=calculate, args=(10, 20, "div")))

for t in threads:
    t.start()
    t.join()

print("Results=", results)