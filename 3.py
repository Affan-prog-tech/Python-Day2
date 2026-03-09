avg=lambda x,y:(x+y)/2

def Average(avg,val1,val2):
    return 2+avg(val1,val2)

a=int(input("Enter 1st Number: "))
b=int(input("Enter 2nd Number: "))
print("Average of These Numbers is:",Average(avg,a,b))
