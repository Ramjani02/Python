#set & get method
class student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark
    def set_mark(self,marks):
        self.mark=marks

    def get_mark(self):
        return self.name,self.mark
st=student("raju",95)
print(st.get_mark())
st.set_mark(99)
print(st.get_mark())

#Difference between normal functions and get,set function
#normal function
class student:
    def details(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(f"name:{self.name},age:{self.age}")
s=student()
s.details("ramjnai",21)
s.show()
print(s.name)


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show_message(self):#  Normal Function → used for doing any task
        print(f"Hi {self.name}, keep studying well!")

    def set_marks(self, new_marks):# Setter → used to set or change the value
        self.marks = new_marks

    def get_marks(self):#  Getter → used to get (show) the value
        return self.name,self.marks

s = Student("Raji", 85)
s.show_message()       
print("Marks before:", s.get_marks())
s.set_marks(95)  
print("Marks after:", s.get_marks())
print(s.name)


#set and get public
class publicEx:
    def __init__(self):
        self.name=None
    def set_Name(self,Name):
        self.name=Name
    def get_Name(self):
         return self.name# can use print also
pu=publicEx()
pu.set_Name("ramjuu")
print(pu.get_Name())# if we use print here-->pu.takeName()
print(pu.name)

#set and get protected
class protectedExample:
    def __init__(self):
        self._place=None
    def set_Name(self,placee):
        self._place=placee
    def get_Name(self):
         return self._place# can use print also
pu=protectedExample()
pu.set_Name("Trichy")
print(pu.get_Name())# if we use print here-->pu.takeName()
print(pu._place)#direct access no problem

#set and get private
class privateExample:
    def __init__(self):
        self.__revenue=None
    def set_Name(self,revenues):
        self.__revenue=revenues
    def get_Name(self):
         return self.__revenue# can use print also
pu=privateExample()
pu.set_Name("500000")
print(pu.get_Name())# if we use print here-->pu.takeName()
print(pu.__revenue)#direct access not allowed
print(pu._privateExample__revenue)# now direct access possible-->(obj_class name__private name)
