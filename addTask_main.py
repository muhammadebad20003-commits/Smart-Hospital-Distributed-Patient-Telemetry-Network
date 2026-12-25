# Smart Hospital Scenario: Dispatching an async billing/dosage calculation task
import addTask

if __name__ == '__main__':
    result = addTask.add.delay(5, 5)
    print("Hospital billing task dispatched to Celery worker.")