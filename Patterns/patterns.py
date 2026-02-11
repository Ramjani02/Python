#Patterns

#1-Right-angle Triangle
n=5
for i in range(1,n):
    print("*"*i)
#n=0,1,2,3,4,(n-1)=(5-1)=4
#1,n=1,2,3,4
#1,n+1=1,2,3,4,5

#2-Rectangle Pettern
rows=4
cols=8
for i in range(rows):
        print("*"*cols)
        
#3-Square
n=3
for i in range(n):
    print("*"*n)

#4-Pyramid pattern
n=5
for i in range(n):
    print(" "*(n-i-1)+"* "*(i+1))

#5-Character ppattern
n=5
for i in range(65,65+n):
    for j in range(65,i+1):
        print(chr(j),end=" ")
    print()

#6-Number spattern
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

#7-Inverted Pramid
n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"* "*i)

#8-Hollow square
n=5
for i in range(n):
    if i==0 or i==n-1:
        print("*"*n)
    else:
        print("*"+" "*(n-2)+"*")

#9-Diamond pattern
n=5
for i in range(n):
    print(" "*(n-i-1)+"* "*(i+1))
for i in range(n-2,-1,-1):
    print(" "*(n-i-1)+"* "*(i+1))
