even=lambda x:x%2==0

List=[1,2,3,4,5,6,7,8,9,10]    

NewList=[]

for n in List:
    if even(n):
        NewList.append(n)
print(NewList)
