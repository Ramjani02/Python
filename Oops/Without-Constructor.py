#without constructor type(1)
class student:
    def display(self,name,age):
        print(name)
        print(age)
st=student()
st.display("shinchan",5)

#without constructor type(2)
class student:
    def display(self,name,age):
        self.name=name
        self.age=age
        print("name:",name)
        print("age:",age)
st=student()
st.display(5,"shinchan")#place name:5 age:shinchan--->>to solveths priblem use keyword arguemants
#st.display(age=5,name="shinchan")
