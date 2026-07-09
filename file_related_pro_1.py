fname=input("enter file name:")
d={}
with open(fname)as f:
    content=f.read()
    word=content.split()
for i in word:
    d[i]=word.count(i)
sortd=sorted(d.items(),key=lambda x: x[1],reverse=True)
print(sortd[0:10])