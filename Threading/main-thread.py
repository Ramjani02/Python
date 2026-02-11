#showing a main thread

import threading
current=threading.current_thread()#currently working thread
print("Thread name:",current.name) #currently  working thread name
print("Thread ID:",current.ident) #currently working thread unique ID number
print("IS main thread?",threading.main_thread()==current)#check weather the main thread and current thread both equal
