#static method------------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>.
#no need to creat a object to call
#for return no need to creat a variable
#example-1
class static:
    @staticmethod #without mention @staticmethod also it will run
    def add(x,y):
        return x+y
    @staticmethod
    def mul(x,y):
        return x*y
print(static.add(10,10))
print(static.mul(10,10))

#example-2
class calculator:
    @staticmethod
    def add(x,y):
        return x+y
    @staticmethod
    def sub(x,y):
        return x-y
print(calculator.add(10,10))
print(calculator.sub(10,10))