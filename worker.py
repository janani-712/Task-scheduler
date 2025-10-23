import time
import threading
from queue_simulator import pop_task
import tasks

# Map task names to functions
TASK_MAP = {
    'task1': tasks.task1,
    'task2': tasks.task2,
    'task3': tasks.task3,
}

def worker():
    while True:
        task_name = pop_task()
        if task_name:
            print(f"Worker executing {task_name}...")
            TASK_MAP[task_name]()
        else:
            time.sleep(1)  # Wait if no tasks

if __name__ == "__main__":
    # Start multiple workers (simulate distributed cloud workers)
    for i in range(3):
        t = threading.Thread(target=worker)
        t.start()
