#4.Count vowels in a string
string=input("Enter a string:")
count=0
vowels="a,e,i,o,u"
for i in string:
    if i in vowels:
        count+=1
print("Number of vowels:", count)

