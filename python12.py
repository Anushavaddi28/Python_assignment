#12.Sum of Even Numbers in Range
n=int(input("Enter a number"))
sum=0
for i in range(0,n+1):
    if i%2==0:
        sum+=i
print(sum)
