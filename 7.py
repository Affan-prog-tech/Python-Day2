def even(x):
        return x

List=[1,2,3,4,5,6,7,8,9,10]
NewList=[]

for n in List:
    if n%2==0:
        NewList.append(even(n))

print(NewList)
