from concurrent.futures import ThreadPoolExecutor, TimeoutError
import time
def calculate(n1, n2):
    time.sleep(3)
    return n1 + n2


with ThreadPoolExecutor() as executor:
    future_result = executor.submit(
        calculate,
        10, 20)
    try:
        result = future_result.result(timeout=2)
        print("Result=", result )
    except TimeoutError:
        print("The task took too long to complete")
print("End of program")