# Start with an empty dictionary.
# • Accept three subject names and their marks from the user.
# • Store them as key-value pairs.
# • Accept another subject name to search.
# • Display its marks if available; otherwise, display "Subject not found".
# • Allow the user to update an existing subject's marks.
# • Display the final dictionary.
student={}
s1=input("enter sub1:")
m1=int(input("enter marks"))
s2=input("enter sub2:")
m2=int(input("enter marks"))
s3=input("enter sub3:")
m3=int(input("enter marks"))
student[s1]=m1
student[s2]=m2
student[s3]=m3
print(student)
search=input("enter sub name:")
marks=student.get(search)
if marks is not None:
    print("marks available")
else:
    print("search not found")
sub = input("Enter subject to update:")
new_marks = int(input("Enter new marks:"))
student.update({sub: new_marks})
print(student)