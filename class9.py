for i in range(6):
    print(i)
    
for i in range(6):
    for j in range(i):
        print(i,end="")
        print()

for i in range(6):
    for j in range(i):
        print(i,end="")
    print()

for i in range(6):
    for j in range(i):
        print("*",end="")
        print()

for i  in range(10):
    for j in range(i):
        print("*",end="")
    print()

for i in range(10,0,-1):
    for j in range(i):
        print("*",end="")
    print()

a= int(input("enter no."))
factorial=1
if a==0:
    print("factorial of 0 is 1")
elif a<0:
    print("factorial no was -ve no. doesn't exist")
else:
    for i in range(1,a+1):
        factorial=factorial*i
        print(factorial)
a=0
b=1
for i in range(10):
    print(a,end="")
    c=a+b
    a=b
    b=c