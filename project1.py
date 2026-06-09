num=int(input("Enter a number: "))
if num==0:
    count=1
else:
    count=0
    num=abs(num)

    while num>0:
        num=num//10
        count=count+1
    print("total number of digits= ",count)