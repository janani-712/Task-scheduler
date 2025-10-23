import time
from queue_simulator import push_task
import tasks

# List of tasks to schedule
TASKS = ['task1', 'task2', 'task3']

def scheduler():
    while True:
        print("\nScheduler running...")
        for task_name in TASKS:
            push_task(task_name)
        print("All tasks scheduled. Waiting 10 seconds...\n")
        time.sleep(10)

if __name__ == "__main__":
    scheduler()
