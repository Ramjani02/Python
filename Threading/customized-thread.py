#customized MultiThreads------------------------------------------>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>


import threading
import time
class MyThread(threading.Thread):
    def __init__(self,name):
        super().__init__()
        self.name=name
    def run (self):
        for i in range(3):
            print(f"{self.name}running{i}")
            time.sleep(1)
            
t1=MyThread("Threading 1")
t2=MyThread("Threading 2")

t1.start()
t2.start()

t1.join()
t2.join()
print("It's the End...")