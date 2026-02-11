#Meta Class--------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#Metaclasses:
#•  Object → created by → Class
#Example 1:
'''
x = 10
print(type(x))   # int → class of x


#•  Class → created by → Metaclass
class MyClass:
    pass
print(type(MyClass))  # <class 'type'> → MyClass is created by a metaclass


#Example 1:   Default Metaclass…
class Test:
    pass
obj = Test()     
print(type(Test))   # <class 'type'>
print(type(obj))


#Baker (metaclass) → makes cakes (classes)
#Cake (class) → makes slices (objects)
#type  → creates  →  MyMeta  → creates  →  MyClass  → creates  → objects
#Any class that inherits from type becomes a metaclass.


#Example 2: 
class MyMeta(type):#baker#Because it inherits from type, this makes MyMeta a metaclass
    def __new__(cls, name, bases, dct)#ingrediens:
        print("Creating:", name)
        print("Creating:", cls)
        print("Creating:", bases)
        print("Creating:", dct)
class MyClass(metaclass=MyMeta):#cake #MyMeta.__new__(...)when we inherete it'll automatically call mymeta
#calls the metaclass (MyMeta) automatically, without creating any object.
#Because MetaClass Create classes, not objects
    a=10
#So yes, this line:
#class MyClass(metaclass=MyMeta):
#directly triggers and calls:
#def __new__(cls, name, bases, dct)



#Example: 2
class MyMeta(type):
    def __new__(cls, name, bases, dct):
        print("Creating:", type(name))
        print("Creating:", type(cls))
        print("Creating:", type(bases))
        print("Creating:", type(dct))
        
class MyClass(metaclass=MyMeta):
    pass

    

    
#qualname
#Example: 1   -  (Normal class)
class MyClass:
    pass
print(MyClass.__qualname__)

#Example 2  –  (Nested class)
class Outer:
    class Inner:
        pass
print(Outer.__qualname__)     # Outer
print(Outer.Inner.__qualname__)  # Outer.Inner


#Example 3 – (Function with inner function)
def outer():
    def inner():
        pass
    print(inner.__qualname__)
outer()


#Example: Base and Dictionary
class MyMeta(type):
    def __new__(cls, name, bases, dct):
        print("Creating:", name)
        print("Creating:", cls)
        print("Creating base:", bases)
        print("Creating:", dct)

class Base:
    pass

class MyClass(Base, metaclass=MyMeta):
    x = 10
    def hello(self):
        return "hi"


#Example: Custom Metaclass
# Step 1: Define a metaclass
class MyMeta(type):
    def __new__(cls, name, bases, dct):
        print("Creating class:", name)   # Class creation message
        print("Metaclass:", cls)         # cls is the metaclass
        print("Base classes:", bases)    # tuple of base classes
        print("Class dictionary:", dct)  # attributes/methods in class
        return super()._new_(cls, name, bases, dct)  # actually create the class
# Step 2: Define a class using the metaclass
class MyClass(metaclass=MyMeta):
    x = 5
    def hello(self):
        print("Hello from MyClass")

# Step 3: Create an instance of MyClass
obj = MyClass()
print("Object x value:", obj.x)
obj.hello()

# Step 4: Check class and metaclass
print("Type of obj:", type(obj))        # <class '_main_.MyClass'>
print("Type of MyClass:", type(MyClass))  # <class '_main_.MyMeta'>
'''
