# Accept the student's name and marks in five subjects (each out of 100) from the user.
# Calculate and display the total marks, average marks, percentage and whether the percentage is at least 75%.
name=input("enter name: ")
s1=int(input("enter marks in sub1: "))
s2=int(input("enter marks in sub2: "))
s3=int(input("enter marks in sub3: "))
s4=int(input("enter marks in sub4: "))
s5=int(input("enter marks in sub5: "))
total=s1+s2+s3+s4+s5
print("total marks: ",total)
avg=total/5
print("average:",avg)
percentage=(total/500)*100
print("percentage:",percentage)
result=percentage>=75
print("Percentage at least 75%:",result)