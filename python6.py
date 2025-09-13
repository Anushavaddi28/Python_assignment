#6.Maximum of three numbers
x=int(input("Enter a Value"))
y=int(input("Enter a Value"))
z=int(input("Enter a Value"))
if x>y>z:
    print(x,"is the highest value")
elif y>x>z:
    print(y,"is the highest value")
else:
    print(z,"is the highest value")
    
