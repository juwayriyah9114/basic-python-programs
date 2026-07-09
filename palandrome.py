n=int(input("ente the number:"))
temp=n
rev=0
while(n>0):
    rem=n%10
    rev=rev*10+rem
    n=n//10
if(temp==rev):
    print("the number is palindrome")
else:
    print("the number is not palindrome")
n=temp
for i in range(10):
    temp=n
    count=0
    while(temp>0):
        if(temp%10==i):
            count+=1
        temp=temp//10
    print(i ,"occurs",count,"times")