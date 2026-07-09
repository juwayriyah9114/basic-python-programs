class complex():
    def __init__(self,a,b):
        self.real=a
        self.ima=b
    def add(self,c1):
        temp=complex(0,0)
        temp.real=self.real+c1.real
        temp.ima=self.ima+c1.ima
        return temp
    def displaycomplex(self):
        print(self.real,"+",self.ima,"i",sep=" ")
complexlist=[]
n=int(input("enter the value of n"))
if n>=2:
    for i in range (n):
        a=int(input("enter the real value of"+str(i+1)))
        b=int(input("enter the imaginary value of"+str(i+1)))
        complexobj=complex(a,b)
        complexlist.append(complexobj)
    print("entered numbers:")
    for obj in complexlist:
        obj.displaycomplex()
    sumobj=complex(0,0)
    for obj in complexlist:
        sumobj=sumobj.add(obj)
    print ("sum of n complex no.")
    sumobj.displaycomplex()
else:
    print("invalid input")