'''def factorial(x):
    num=1
    for i in range(x,0,-1):
        num=num*i
    return num
print(factorial(5))

def func(y):
    if y<=1:
        return 1
    else:
        return y*func(y-1)
print(func(5))

def sum(x):
    num=0
    for i in range(x+1):
        num=num+i
    return num
print(sum(10))

def summer(y):
    if y==0:
        return 0
    return y+summer(y-1)
print(summer(10))

add=lambda x,y,z:x+y+z
print(add(1,2,3))
'''

def fib(x):
    num=0
    num2=1
    for i in range(x-2):
        num3=num+num2
        num=num2
        num2=num3
    return num3
print(fib(10))

def fibb(x):
    if x==1:
        return 1
    elif x==0:
        return 0
    else:
        return fibb(x-1)+fibb(x-2)
print(fibb(10))