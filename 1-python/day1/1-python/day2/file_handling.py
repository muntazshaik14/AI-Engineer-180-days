#Create a file named student.txt and write your name into it.

f=open("student.txt","w")
f.write("muntaz")
f.close()
#Read the contents of student.txt and display them.
f=open("student.txt","r")
print(f.read())
