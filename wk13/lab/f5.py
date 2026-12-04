import threading

class ThreadManager:
    def __init__(self):
        self.threads = []
    def add_thread(self, target, args=(), name=None):
        t = threading.Thread(
                target=target,
                args=args,
                name=name
            )
        self.threads.append(t)
        return t

    def start_thread(self, t):
        # ISSUE to fix: thread could already be running
        if t in self.threads:
            t.start()
            return
        raise ValueError("Thread not found")

    def start_all_threads(self):
        for t in self.threads:
            t.start()
    def join_all_threads(self):
        for t in self.threads:
            t.join()
    def get_thread_statuses(self):
        for t in self.threads:
            if t.is_alive():
                return "Running"
            return "NOT running"
        return None


# TODO: use the thread manager class and create 3 threads
# use 2+ methods on threads to work with class method declarations
# start_all(), add_thread(), or other method calls