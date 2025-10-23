import queue

# Simulated cloud queue
task_queue = queue.Queue()

def push_task(task_name):
    print(f"Pushed {task_name} to queue")
    task_queue.put(task_name)

def pop_task():
    if not task_queue.empty():
        return task_queue.get()
    return None
