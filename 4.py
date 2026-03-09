def cube(x):
    return x*x*x

List=[1,2,3,4,5,6,7,8,9,10]
NewList=[]

for n in List:
    NewList.append(cube(n))

print(NewList)


