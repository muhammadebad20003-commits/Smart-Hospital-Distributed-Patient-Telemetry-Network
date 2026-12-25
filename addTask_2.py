# Smart Hospital Scenario: Alternate async task queue using pyamqp broker
from celery import Celery

app = Celery('tasks', broker='pyamqp://guest@localhost//')

@app.task
def add(x, y):
    return x + y