#2->try and except
      #try-->risky code:try block run
      #except-->problem handle it

try:
    x=10/0  #risk code
    print("this will not run")
except ZeroDivisionError:
    print("Division by   zero occur")


try:
    num=int(input("Enter a number"))
    result=10/num
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:" ,result)