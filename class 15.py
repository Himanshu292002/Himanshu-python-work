## recursion
# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# num=int(input("emter no.:"))
# print(factorial(num))

## lambda
# f=(lambda x,y:x*y)(5,7)
# print(f)
 
# def fun(n):
#     return lambda a:a*n
# result=fun(50)
# print(result(4))

### filter function
# def fun(variable):
#     letter=["a","o","u","i","e"]
#     if variable in letter:
#         return True
#     else:
#         return False
# a=["a","c","o","u","g","i","e"]
# result=filter(fun,a)
# for i in result:
#     print(i)
    
## map function
# def main(n):
#     return n**2
# a=[1,2,3,4,5,6,7,8]
# result=map(main,a)
# print(list(result))

## reduce

# from functools import reduce

# def fun(a,b):
#     return a+b
# sq=[1,2,3,4,5]
# print(reduce(fun,sq))

# def fun(a,b):
#     if a>b:
#         return a
#     else:
#         return b
# sq=[1,2,3,4,5,6,7,8,9]
# print(reduce(fun,sq))
