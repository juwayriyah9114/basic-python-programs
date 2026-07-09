def bintodec(b):
    return int(b, 2)    
bnum=input("enter a binary ")
dnum=bintodec(bnum)
print("equivalent decimal number is:", dnum)
def octtohex(o):
    return hex(int(o,8))    
onum=input("enter an octal number ")
hnum=octtohex(onum)
print("equivalent hexadecimal number is:", hnum)