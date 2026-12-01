def main(name="abc"):
    print(f"hii {name}")
main()

def main(name="abc"):
    print(f"hii {name}")
main("simran")

def fun(a,b):
    print(a+b)
fun(10,20)

def fun(a,*b):
    print(a,b)
fun(10,20,30,40,50)

def add(*args):
    count=0
    for i in args:
        count+=i
    print(count)
add(10,220,30,40,50)

def fun(*arge):
    for i in arge:
        print(i)
fun("welcome","to","dharmshala")

# kwarge
def fun(**kwarge):
    for i in kwarge.keys():
        print(i)
fun(day="wednesday",city="dharmshala")

def fun(**kwarge):
    for i in kwarge.values():
        print(i)
fun(day="wednesday",city="dharmshala")

def fun(**kwarge):
    for i in kwarge.items():
        print(i)
fun(day="wednesday",city="dharmshala")

## positional arguments
def fun(c,a,b,d,e,):
    print(a,b,c,d,e)
fun(10,20,30,40,50)

##required arguments
def hii(name):
    return f"hii{name}"
name=input("enter name")
print(hii(name))