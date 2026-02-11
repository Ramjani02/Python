#(3)functions arguement in python
#(3.1)default arguement
def welcome2(name="lulu"):
    print("hello",name)
welcome2("alice")
welcome2()
welcome2("kuttu")

#(3.2)keyword arguement
def welcome3(age,name):
    print("name: ",name)
    print("age: ",age)
welcome3(name="xyz",age=21)
welcome3("abc",21)

#(3.3)arbitary value* arguements 
def welcome4(*numbers):
    total=0
    for i in numbers:
        total+=i
    print("sum:",total)
welcome4(10,20,30)
welcome4(30,30,30,30,30)

#(3.3)string concept
def welcome5(*string):
    for i in string:
     print(i)   
welcome5("ramjuu","juune","ramjnai")

#(3.4)arbitary keys:values** arguements
def welcome6(**data):
    for key,value in data.items():#.items()-->to print keys and values
        print(key,":",value)
welcome6(name="ramjnai",age="21")
