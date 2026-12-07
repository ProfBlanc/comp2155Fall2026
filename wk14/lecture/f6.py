from concurrent.futures import ThreadPoolExecutor, as_completed

def calculate(n1, n2):
    return n1 + n2

with ThreadPoolExecutor(max_workers=3) as executor:
    workers = []
    workers.append(executor.submit(calculate, 10, 20))
    workers.append(executor.submit(calculate, 5, 15))
    workers.append(executor.submit(calculate, -10, 5))
    workers.append(executor.submit(calculate, 100, 200))

    for future_value in as_completed(workers):
        print("Result=", future_value.result())
