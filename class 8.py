for i in range(1,10,1):
    print(i)

for i in range(1,10,2):
    print(i)

for i in range(10):
    print(i)

a=int(input("enter no."))
for i in range(1,11):
    c=a*i
    print(c)

a=int(input("enter no,"))
for i in range(1,11):
    c=a*i
    print(f"{a}x{i}={c}")
               
a=["red","green","yellow","pink"]
for i in a:
    print(i)

a="phyon class"
for i in a:
    print(i)

a="phyon class"
reverse=""
for i in a:
    reverse=i+reverse
    print(reverse)

for i in range(1,21):
 if i%2==0:
    print("even no.",i)
else:
    print("odd no.",i)
