i=6
while i<10:
    print(i)
    i+1

a=int(input("enter no."))
i=1
while i<=10:
    c=a*i
    print(f"{a}x{i}={c}")
    i+=1

i=1
while i<=10:
    if i%2==0:
        print("even no.")
    else:
        print("odd no.")
    i+=1

## break statement
a=[1,2,3,4,5,6,7,8,9]
for i in a:
    if i>5:
        break
    print(i)
i=7
while i<10:
    if i%2==0:
        print("even no.")
        break
    else:
        print("odd no.")
        break

a=[1,2,3,4,5,6,7,8,9]
for i in a:
    if i==5:
        continue
    print(i)

text="phyton class"
count=0
for i in text:
    if i!="o":
        continue
    count+=1
print(count)

a=[10,3,4,3,55,45,4,6,7,8]
for i in a:
    print("current no.is",i)
    if i>10:
        continue
    s=i*i
    print("square of",i,"is",s)

a=[1,2,3,4,5,6,7,8]
for i in a:
    if i>5:
        pass
    print(i)