#15.Find smallest in List
list=[1,3,2,0,-10]
smallest=list[3]
for i in list[1:]:
    if i<smallest:
        smallest=i
        print("The smallest number among list is :",smallest)
