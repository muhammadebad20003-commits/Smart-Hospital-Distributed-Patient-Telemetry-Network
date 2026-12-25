# Smart Hospital Scenario: Dispatching task from the alternate queue
from addTask_2 import add

if __name__ == '__main__':
    add.delay(5, 5)
    print("Alternate hospital task dispatched.")