#programm with class and object1
class human:#-->can put ()
    name=None   #-->The reason we give None,if we not mentioned the values it will consider None  
    age=None    #-->if we not give None and values ,otherwise it will be error
    weight=None
    height=None
    blood=None
    
hu1=human()#-->if we didn't put ()also no problem
hu1.name="shy"
hu1.age="7months"
hu1.weight=7
hu1.height=1.5

hu2=human #-->same variable name also use 
hu2.name="ramjani"
hu2.age=21
hu2.weight=55
hu2.height=5.5
hu2.blood="b+ve"

print(hu1.name)
print(hu1.age)
print(hu1.weight)
print(hu1.height)
print(hu1.blood)

print(hu2.name)
print(hu2.age)
print(hu2.weight)
print(hu2.height)
print(hu2.blood)


#accessing inside the functions()-->local
'''class human1:
    def sample(self):
        print("my name is:",self.name)
        print("my age is:",self.age)
        print("my height is:",self.height)
        print("my blood group is:",self.blood)
        
hum=human1()
hum.name="ramjani"
hum.age=21
hum.height=5.5
hum.blood="b+ve"

hum1=human1()
hum1.name="ram"
hum1.age=22
hum1.height=5.6
hum1.blood="b-ve"

print(hum.name)
print(hum.age)
print(hum.height)
print(hum.blood)

print(hum1.name)
print(hum1.age)
print(hum1.height)
print(hum1.blood)

hum.sample()
hum1.sample()'''


#access from outside-->global

'''class human1:
    def sample(self):
       return self.name,self.age,self.height,self.blood 
        
hum=human1()
hum.name="ramjani"
hum.age=21
hum.height=5.5
hum.blood="b+ve"

hum1=human1()
hum1.name="ram"
hum1.age=22
hum1.height=5.6
hum1.blood="b-ve"

print(hum.name)
print(hum.age)
print(hum.height)
print(hum.blood)

print(hum1.name)
print(hum1.age)
print(hum1.height)
print(hum1.blood)

name1=hum.sample()
name2=hum1.sample()
print(name1)
print(name2)'''

