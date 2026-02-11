#MULTI THREADS do many tasks at same time
#Multi threads by for loop:
'''
import threading   #to create and managing threads
import time  #for delays (optional,not used here but can be used for sleep).

def worker():   #each threads will run same functions but different ID number
    print("worker ID:",threading.current_thread().ident)# Another or Single thread ID 
print("Main thread ID:",threading.current_thread().ident)#Main thread ID, This will run first.
threads=[]
for i in range(4): # creats 4 so,multi threads
    t=threading.Thread(target=worker) #creating new thread
    t.start()
    time.sleep(3)#local variables is gone->loop ends #start running functions
    threads.append(t)
for t in threads:
    t.join() # makes the main thread wait for the threads to finish
'''
#Multithreading without for loop------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
import threading #Module
import time  #Module
def numbers():
    for i in range(1,6):
        print(f"number:{i} ")
        time.sleep(1)#given or not that's not a problem 
def letters():
    for ch in "abcde":
        print(f"letters:{ch} ")
        time.sleep(1)#given or not that's not a problem
        
#creat threads
t1=threading.Thread(target=numbers)
t2=threading.Thread(target=letters)

#start threads
t1.start()
t2.start()


#wait until threads complete
#t1.join()-->waits untill  threads 1 ececuting brfore moving on.
#t2.join()-->waits untill  threads 2 finish ececuting sa well as join() ensure that both threads complete before printing "End"
t1.join()
t2.join()
print("It's End...")