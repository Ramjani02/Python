
#GENARATOR--------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#TYPE-1

def greet():
    yield 1
    yield 2
    yield 3
    yield 3
g=greet()
print(next(g))
print(next(g)) 
print(next(g))
print(next(g))

#TYPE-2-->Expression based-1
def square(n):
    for i in range(1,n+1):
        yield i*i
for val in square(10):
    print(val)

#TYPE-3-->Expression based-2
gen=(x*x for x in range(5))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))