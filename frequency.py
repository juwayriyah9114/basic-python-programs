n=input("enter the string of charecters:")
list=["1","2","3","4","5","6","7","8","9","0"]
for dig in list:
    count=0
    for char in n:
        if dig==char:
         count=count+1
    print(dig,"occurs",count,"times")