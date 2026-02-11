
#3-->Multiple except

try:
    num=int("abc") #-->ValueError
    result=10/0    #-->ZeroDivisionError
    assert 2+2==5  #-->AssertError
    
except ValueError:
    print("Caught ValueError: Cannot convert to a number")
    
except ZeroDivisionError:
    print("Caught ZeroDivisionError: Cannot divide by zero")
except AssertionError:
    print("AssertionError: Assertion failed")
except Exception as e:
    print("Caught some other exception:",e)
else: #runs if no exception occurs
    print("All operations successed!")
finally: #Always runs
    print("Clean up action or final statement here...")


#Another Programm

try:
    num=int("abc")
except ValueError:
    print("ValueError :" ,ValueError)
    
try:
    result=10/0
except ZeroDivisionError:
    print("ZeroDivisionError:",ZeroDivisionError)

try:
    assert 2+2==5
except AssertionError:
    print("AssertionError: ",AssertionError)