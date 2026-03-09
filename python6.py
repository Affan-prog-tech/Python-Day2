
string="Python 3.2"

letter=0
digit=0

for n in string:
    if(n.isalpha()):
        letter=letter+1
    elif(n.isdigit()):
        digit=digit+1

print("Total Letter: ",letter,"\nTotal Digit: ",digit)        
