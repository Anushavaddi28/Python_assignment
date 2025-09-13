#9.Simple calculator
x=float(input("Enter a value"))
y=float(input("Enter a value"))
operator=input("Enter operator (+,-,*,/):")
if operator== '+' :
    print(x+y)
elif operator== '-':
    print(x-y)
elif operator== '*':
    print(x*y)
elif operator== '/':
    if y!= 0:
        print(x/y)
    else:
        print("Error:Division by zero is not allowed")
else:
    print("invalid operator")
    
