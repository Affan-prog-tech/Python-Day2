
print("Enter Length and Height for Right Angle Triangle")

length=int(input("Enter Length:"))
if(length<0):
    length=int(input("Enter Length Again (Length cant be Negative) :"))

height=int(input("Enter Height:"))
if(height<0):
    height=int(input("Enter Height Again (Height cant be Negative) :"))

area=(length*height)/2
print("Area: ",area)
