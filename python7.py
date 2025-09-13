#7.Reverse a string
x=input("Enter a string")
reversed_string=""
for i in range(len(x)-1,-1,-1):
    reversed_string+=x[i]
print(reversed_string)

