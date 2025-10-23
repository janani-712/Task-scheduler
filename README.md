                                     ## 🚀 Distributed Task Scheduler using Cloud Services
## 🌟 Overview

This project demonstrates a distributed task scheduler using AWS SQS and Python.
Tasks are scheduled and pushed to a cloud queue, and multiple workers fetch and execute them independently, simulating cloud-based distributed execution. ☁️💻

## 🔹 Features

  ⏱ Schedule tasks at regular intervals

  📤 Push tasks to AWS SQS queue for distributed execution

  🏃‍♂️ Multiple Python workers simulate AWS Lambda functions

  ➕ Easy to add new tasks or workers

  🐍 Fully Python-based with minimal setup

## 📁 Project Structure
Distributed-Task-Scheduler/
│
├── README.md          # This file
├── scheduler.py       # Push tasks to AWS SQS
├── worker.py          # Distributed workers fetching tasks
├── tasks.py           # Define tasks here
├── config.py          # AWS credentials & SQS URL
├── requirements.txt   # Python dependencies

## ⚙️ Setup
  1️⃣ Clone the repository
    git clone https://github.com/yourusername/Distributed-Task-Scheduler.git
    cd Distributed-Task-Scheduler

  2️⃣ Install dependencies
  pip install -r requirements.txt

  3️⃣ Configure AWS

   Create an SQS queue in AWS → copy the Queue URL

   Update config.py with your AWS credentials and SQS Queue URL:

 

## ▶️ Usage
 1️⃣ Start the Scheduler
python scheduler.py


Pushes tasks (task1, task2, task3) to the SQS queue every 10 seconds. ⏳

 2️⃣ Start Worker(s)
python worker.py


Multiple workers fetch tasks from the queue and execute them independently. 🏃‍♀️🏃‍♂️

 3️⃣ Sample Output
  Scheduler running...
  📤 Pushed task1 to SQS. MessageId: abc123
  📤 Pushed task2 to SQS. MessageId: def456
  📤 Pushed task3 to SQS. MessageId: ghi789

Worker executing task1...
✅ Task 1 executed successfully!
Worker executing task2...
✅ Task 2 executed successfully!
Worker executing task3...
✅ Task 3 executed successfully!

## ➕ Adding New Tasks

Add function in tasks.py:

def task4():
    print("Task 4 executed successfully! 🎉")


Update TASK_MAP in worker.py:

TASK_MAP = {
    'task1': tasks.task1,
    'task2': tasks.task2,
    'task3': tasks.task3,
    'task4': tasks.task4
}


Add task4 to scheduler’s task list in scheduler.py.

## 🔍 Project Analysis and future hope
1️⃣ Purpose

The main goal of this project is to schedule and execute tasks in a distributed manner using cloud services.

Instead of running tasks sequentially on one machine, tasks are pushed to a cloud queue (AWS SQS) and executed by multiple workers independently.

This mimics real-world distributed task processing, like what happens in cloud platforms with Lambda functions or microservice
## 🧠How it Works

Scheduler (scheduler.py):

Pushes tasks (task1, task2, etc.) to the AWS SQS queue every 10 seconds.

Acts like a central task dispatcher.

Worker (worker.py):

Simulates cloud-based workers or Lambda functions.

Continuously fetches tasks from the SQS queue and executes them.

Supports multiple workers running in parallel, simulating true distributed execution.

Queue (AWS SQS):

Stores tasks temporarily until workers pick them up.

Ensures reliability: tasks are not lost if a worker is busy or offline.

Tasks (tasks.py):

Contains the actual functions to execute.

Easily extendable—new tasks can be added without changing the scheduler or workers much.
## 📚 References

 -AWS SQS Documentation – Official guide on using Amazon Simple Queue Service:
   https://docs.aws.amazon.com/sqs

 -Boto3 Documentation – Official AWS SDK for Python:
   https://boto3.amazonaws.com

 -Python threading Module – Python official documentation for multi-threading:
   https://docs.python.org/3/library/threading.html

-Python time Module – Official documentation for time handling in Python:
https://docs.python.org/3/library/time.html

## 👨‍💻 Author
   Janani.S,Janani.S,Jayapriya.T

## 📝 License
         This project is licensed under the MIT License — feel free to modify and use for educational purposes.
