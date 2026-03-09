
def add(a,b):
    return a+b

List=[1,2,3,4,5]

from functools import reduce

Sum=reduce(add,List)

print(Sum)
