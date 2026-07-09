#  Develop a program to read the student details like Name, USN, and Marks in three 
# subjects. Display the student details, total marks and percentage with suitable 
# messages. 


name=input("enter student name:")
usn=input("enter student USN:")
mark1=int(input("enter marks of subjects 1:"))
mark2=int(input("enter marks of subjects 2:"))
mark3=int(input("enter marks of subjects 3:"))
print("================================")
total=(mark1+mark2+mark3)
per=total/3
print("name of the student:",name)
print("USN of the student:",usn)
print("marks of subject 1:",mark1)
print("marks of subject 2:",mark2)
print("marks of subject 3:",mark3)
print("total marks of the student:",total)
print("percentage of the student:",per)