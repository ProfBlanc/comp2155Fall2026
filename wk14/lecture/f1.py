import threading

def calculate(n1, n2, results):
    results['answer'] = n1 + n2


results = {}  # one key = answer

t = threading.Thread(target=calculate,
                     args=(10, 20, results))
t.start()
t.join()
print("Results=", results)