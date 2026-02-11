#4-->finally
#finally block all time running

try:
    f=open("sample.txt","r")
    print(f.read())
except FileNotFoundError:
    print("No file found!")
finally:
    print("end program")