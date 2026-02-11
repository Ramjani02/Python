#(1)-->INHERITANCE-------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#(i)-->single inheritance

class parent:
    def display(self):
        print("This is parent calss")
class child(parent):
    def display1(self):
        print("This is child class")
ch=child()
ch.display()
ch.display1()

#(ii)-->multiple inheritance

class father:
    def display2(self):
        print("This is a father class")
class mother:
    def display3(self):
        print("This is a mother class")
class child1(father,mother):
    def display4(self):
        print("This is a child class")
ch1=child1()
ch1.display2()
ch1.display3()
ch1.display4()


#(iii)-->multievel inheritance

class gm:
    def grandmother(self):
        print("This si grand mother class")
class mo(gm):
    def mother1(self):
        print("This is mother class")
class da(mo):
    def daughter(self):
        print("This is daughter class")
da1=da()
da1.grandmother()
da1.mother1()
da1.daughter()

#(iv)-->hierachical inheritance

class parent2:
    def parent3(self):
        print("This is parent class")
class child2(parent2):
    def child3(self):
        print("This is child1 class")
class child4(parent2):
    def child5(self):
        print("This is child2 class")
ch=child4()
ch.child5()
ch.parent3()
ch1=child2()
ch1.child3()
ch1.parent3()

#(v)-->hybrid -->2 or more inheritance together are called "HYBRID"

class a:
    def a1(Self):
        print("This is a1")
class b(a):
    def b1(self):
        print("This is b1")
class c(b):
    def c1(self):
        print("This is c1")
class d(c,b):
    def d1(self):
        print("This is d1")
dd=d()
dd.d1()
dd.c1()
dd.b1()
dd.a1()
