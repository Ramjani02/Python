#Decorator-------------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''
def dec(fun):#A decorator in Python is a function that takes another function as an argument
    def nestedfun():
        print("Before function call")
        fun()
        print("after function call")
    return nestedfun
@dec
def greet():
    print("out side fun")
greet()
'''
'''
def decorator(function):
    def wrapper():
        print("Before function call")
        function()
        function()
        function()
        print("After function call")
    return wrapper
@decorator
def greet():
    print("Hello.python")
greet()
def greet():
    print("Hello.python")
greet()

def greet():
    print("Hello.python")
greet()
'''
#?
'''
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper
def say_hello():
    print("Hello")
#manual decorator
say_hello=my_decorator(say_hello)
say_hello()'''
#?
'''
class mydecorator:
    def __init__(self,func):
        self.func=func
    def __call__(self):
        print("Before function")
        self.func()
        print("After functon")

@mydecorator
def say_hello():
    print("Hello")
say_hello()
'''
#?
'''
def smart_divide(func):
    def wrapper(a,b):
        if b==0:
            print("Error:Division by zero!")
            return
        return func(a,b)
    return wrapper
@smart_divide
def divide(a,b):
    print(a/b)
divide(10,2)
divide(10,0)'''