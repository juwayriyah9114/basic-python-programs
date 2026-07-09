def fact(n):
    if n<=1:
        return 1
    else:
        return n*fact(n-1)
n=int(input("enter the v alue of n:"))
factorial=fact(n)
print("the factorial of",n,"is",factorial)
    