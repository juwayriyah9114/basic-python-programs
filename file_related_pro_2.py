fname=input("enter the file name:")
with open (fname,'r') as f:
    read=f.read()
    word=read.split()
l=[]
for i in word:
     l.append(i)
l.sort()
wname=input("enter file name to be created:")
with open(wname,"w") as f:
     for j in l:
            f.write(j)
            f.write("\n")