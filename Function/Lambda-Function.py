
#LAMBDA FUNCTIONS---------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#(i)lambda with single arguements:
square =lambda y:y*y
print(square(5))

#(ii)lambda with multiple arguments:
add=lambda a,b,c:(a+b)*c
print(add(10,20,30))
 
#lambda without arguement:
greet=lambda:"hello world"
print(greet())

#lambda with map()-->apply functions to all elements:
numbers=[1,2,3,4,5]
calculations=list(map(lambda x:x*2, numbers))#list for storing values
print(calculations)

#lambda with filter()-->filter elements:
numbers=[10,15,20,25,30,35]
calculation=set(filter(lambda x:x%2==0,numbers))#set for storing the values
print(calculation)

#lambda with sort()function-->stored in accending order:
fruits=["cherry","abc","dragon fruit","bx","banana","apple"]
f1=sorted(fruits,answer=lambda x:len(x))
print(f1)