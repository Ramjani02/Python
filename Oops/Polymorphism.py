#POLYMORPHISM------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

#EXAMPLE 1:
class demo:
    def show(self,a):
        print(a)
    def show(self,a,b):
        print(a,b)
d=demo()
d.show(10,20)
d.show(10)#it will be error

#EXMPLE 2:
class demo:
    def show(self,a=None,b=None):
        if a is not None and b is not None:
            print(a,b)
        elif a is not None:
            print(a)
        else:
            print("no arguements")
d=demo()
d.show(10)
d.show(10,20)
d.show()

#Example 3:
class demo:
    def show(self,*args):
        print("sum:",sum(args))
d=demo()
d.show(10,20)
d.show(2,3,5)
d.show(16,92)
d.show(27,89)

#method overriding
#example 1:
class parent:
    def greet(self,name):
        print("hello this is parent class",name)
class child(parent):
    def greet(self,name):
        print("hello this is child class",name)
ch=child()
ch.greet("abc")

#Example 2:
class calculator:
    def cal(self,a,b):
        return a+b
class sub1(calculator):
    def cal(self,a,b):
        return a-b
class sub2(calculator):
    def cal(self,a,b):
        return a*b
c=calculator()
s1=sub1()
s2=sub2()
print(c.cal(10,10))
print(s1.cal(10,10))
print(s2.cal(10,10))

