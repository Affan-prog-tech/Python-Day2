def even(x):
    return x%2==0

List=[1,2,3,4,5,6,7,8,9,10]    

NewList=list(filter(even,List))

print(NewList)
