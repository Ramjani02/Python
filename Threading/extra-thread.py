#Example with extra thread:
'''import threading

def task():
    print("Thread is running")

t = threading.Thread(target=task)
t.start()
  # Wait for thread to finish'''

import threading
import time

def worker():
    print("worker ID:",threading.current_thread().ident)# Another or Single thread ID 
print("Main thread ID:",threading.current_thread().ident)#Main thread ID
t1=threading.Thread(target=worker)
t1.start()