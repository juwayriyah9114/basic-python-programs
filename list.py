import statistics
numblist=[]
n=int(input("enter the number of elements:"))
for i in range(n):
    ele =int(input("enter number"+str(i+1)+":"))
    numblist.append(ele)
print("the list of numbers is:",numblist)   
print("mean=",statistics.mean(numblist))
print("variance=",statistics.variance(numblist))
print("standard deviation=",statistics.stdev(numblist))
