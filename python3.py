
leapYr=int(input("Enter any Year:"))
if((leapYr%4==0 and leapYr%100!=0) or (leapYr%400==0)):
    print(leapYr," is Leap Year")
else:
    print(leapYr," is not Leap Year")
