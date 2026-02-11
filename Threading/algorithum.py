#algorithum and normal threading both are same
#multi thread and algorithum not same
#Algorithum programm

import time
def print_numbers():
    for i in range(1,6):
        print(f"number:{i}")
        time.sleep(1)
print_numbers()
print("finished")

#normal thread==single thread
#single thread,algorithum under the control of main thread