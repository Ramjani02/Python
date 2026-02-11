#with constructor(__init__)example 1
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
st=student("ramjani",21)
st.display()

#with constructor(__init__)example 2

class student:
    def __init__(self,name="ramjani",age=21):
        self.name=name
        self.age=age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
st=student()
st.display()