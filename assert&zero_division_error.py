import sys
def divexp(a,b):
    assert a>0 ,"a should be greater than 0"
    try:
        c=a/b
    except ZeroDivisionError:
        print("b should not be zero")
        sys.exit()
    else:
        return c    
a=int(input("Enter value for a: "))
b=int(input("Enter value for b: "))
c=divexp(a,b)
print("a/b is:",c)