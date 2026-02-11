#LOCAL & GLOBAL------------------------------------------>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>...
#programm(1)--> for better understading about local and global
name="shincan" #gobal-->>can access from anywere
age=5
def sample(): #local-->>only can access inside the function
    name="hemavari"
    age=1
    print(name,age)
sample()
print(name,age)


#programm(2) with return-->access a local in global by using "return"
name="shincan" 
age=5
def sample(): 
    name="hemavari"
    age=1
    return name,age
    print(name,age)
sample()
su=sample()
print(su)
print(name,age)