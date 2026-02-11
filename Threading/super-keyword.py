#Deapth about "Super()" keyword 
#Example 1:
'''class parent:
    def __init__(self):
        print("Parent class")
class child(parent):
    def __init__(self):
        super().__init__() #call parent constructor
        #parent()
        print("Child class")
c=child()
'''
#Example 2: -->only single inheritance & multilevel inheritance  possible
class a:
    def __init__(self):
        print("This is class a")
class b(a):
    def __init__(self):
        super().__init__()
        print("This is class b")
class c(b):
    def __init__(self):
        print("This is class c")
        super().__init__()
C=c()