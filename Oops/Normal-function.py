
#normal function passing parameters-->no need to put "self"
def greet(name,age):
    print(name)
    print(age)
greet("shinchan",5)

#function with class-->have to put"self"
class student:
    def greet(self,name,age):
        print(name)
        print(age)
s=student()
s.greet("shinchan",5)